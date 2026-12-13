# Web Content, DDM Structures & Asset Publisher — Liferay 7.1.3 CE GA4

> **Target Audience:** UI & Portal Administrator (Control Panel, Site Administration)
> **Version:** Liferay 7.1.3 CE GA4

---

## 1. Web Content Management Overview

In Liferay 7.1, Web Content is managed under **Content & Data → Web Content** in the Site Administration menu. Two types of Web Content exist:

| Type | Description |
|------|-------------|
| **Basic Web Content** | Simple WYSIWYG article with a title and rich-text body. No DDM Structure required. |
| **Structured Web Content** | Built on a DDM Structure (custom fields) and optionally a DDM Template (rendering logic). |

### Navigation Path
```
Site Administration → Content & Data → Web Content
```

---

## 2. DDM Structures (Dynamic Data Mapping)

DDM Structures define the custom fields (schema) for Structured Web Content.

### Creating a Structure
1. Navigate to **Content & Data → Web Content → Structures** tab.
2. Click the **Add** button (+).
3. Drag and drop fields from the left palette into the form builder.
4. Configure each field's properties (Label, Required, Repeatable, etc.).
5. Click **Save**.

### Available Field Types in 7.1.3 CE GA4
- Text (single line / multi-line)
- Rich Text (HTML / WYSIWYG via CKEditor)
- Number (integer / decimal)
- Date
- Boolean (checkbox)
- Image (DDM Image)
- Document and Media (DDM Document Library)
- Select (dropdown / radio / list)
- Grid
- Upload

### Important: Image & Document Library Field Behavior in 7.1
In Liferay 7.1, the internal representation of image and document library fields **changed from a direct URL to a JSON object**. When you access `JournalArticle.getContent()` raw XML, the field value looks like this:

```xml
<dynamic-element name="Image54q7" type="image" index-type="text" instance-id="wscg">
    <dynamic-content language-id="en_US">
        <![CDATA[{
             "groupId":"20124","name":"allatonce.png","alt":"",
             "title":"allatonce.png","type":"journal",
             "uuid":"80269faa-dea9-fd5a-cb78-3c7aa9da51ea",
             "fileEntryId":"36774","resourcePrimKey":"36772"}
        ]]>
    </dynamic-content>
</dynamic-element>
```

> **Previous (7.0):** Direct URL like `/documents/20124/0/allatonce.png`  
> **Current (7.1):** JSON object with `fileEntryId`, `groupId`, `uuid`

**Troubleshooting Tip:** If you rely on raw XML parsing (e.g., in ADTs or custom code), you must extract the URL via the `fileEntryId` from the JSON object.

---

## 3. DDM Templates

DDM Templates control **how** a Structured Web Content is displayed (rendered). Templates use **FreeMarker** (default) or **Velocity** template languages.

### Creating a Template
1. Navigate to **Content & Data → Web Content → Templates** tab.
2. Click the **Add** button (+).
3. Select the **Structure** this template belongs to.
4. Write the template script using FreeMarker.
5. Click **Save**.

### Key Template Variables (FreeMarker)
| Variable | Description |
|----------|-------------|
| `.getSiblings()` | Access repeatable field siblings |
| `.getData()` | Get the field value |
| `locale` | Current locale |
| `templatesPath` | Path to template resources |

### Example: Simple FreeMarker Template
```ftl
<#assign fields = .vars>

<h1>${fields["Title"].getData()}</h1>
<p>${fields["Description"].getData()}</p>

<#if fields["Image"].getData()?has_content>
    <#assign imageData = fields["Image"].getData()>
    <img src="${imageData}" alt="Image" />
</#if>
```

---

## 4. Asset Publisher Configuration

The Asset Publisher is a universal listing portlet that displays any type of asset (Web Content, Documents, Blogs, etc.).

### Adding to a Page
1. Edit the target page.
2. Click **Add** (Plus icon) → **Widgets** → **Content Management**.
3. Drag **Asset Publisher** onto the page.

### Key Configuration Tabs

| Tab | Purpose | Key Settings |
|-----|---------|--------------|
| **Asset Selection** | Choose what content to show | Manual / Dynamic (by tags, categories, structure) |
| **Display Settings** | Layout and template | Abstract / Full Content / Table / Custom ADT |
| **Set as Default** | Make this AP the default for the page | Checkbox |
| **Metadata** | Show/hide metadata fields | Author, Create Date, Tags, etc. |
| **Filter** | Filter by category, tag, or structure | Structure field filtering |

### Using Application Display Templates (ADT) in Asset Publisher
ADTs allow custom rendering of the Asset Publisher's asset list.

1. In Asset Publisher configuration → **Display Settings** → **Display Template**.
2. Click **Manage Display Templates**.
3. Click **Add** to create a new ADT.
4. Use FreeMarker code to iterate over `entries`:

```ftl
<#if entries?has_content>
    <#list entries as curEntry>
        <#assign assetRenderer = curEntry.getAssetRenderer() />
        <#assign journalArticle = assetRenderer.getAssetObject() />

        <div class="entry">
            <h2>${curEntry.getTitle(locale)}</h2>
            <@liferay_journal["journal-article"]
                articleId=journalArticle.getArticleId()
                ddmTemplateKey="TEMPLATE_KEY_HERE"
                groupId=journalArticle.getGroupId()
            />
        </div>
    </#list>
</#if>
```

---

## 5. Rich Text Field Troubleshooting

### Common Issues & Fixes

#### Issue 1: Images not displaying in Rich Text after migration to 7.1
- **Cause:** Liferay 7.1 changed the internal storage for embedded images from the old `JournalArticleImage` table to **Documents and Media**. URLs are now stored as JSON in the raw XML.
- **Fix:** Use `JournalContent.getContent()` (or `JournalArticleDisplay`) instead of parsing raw XML. If you must parse raw XML, extract the `fileEntryId` from the JSON and use `PortletFileRepositoryUtil.getDownloadPortletFileEntryURL()`.

#### Issue 2: Apostrophe / special characters in image description cause staging publish failure
- **Known LPS bug:** An apostrophe in the "image description" field of an Image field causes an XPath parsing error during staging publish.
- **Workaround:** Avoid apostrophes in the image alt/description field, or apply Fix Pack DXP-6+ (see LPS-155637 reference).
- **Error message example:**
  ```
  Invalid XPath expression: //dynamic-element[@type='image']/dynamic-content[contains(text(),'...this image doesn't work...')]
  ```

#### Issue 3: CKEditor toolbar buttons not loading in SPA (Senna.js) mode
- **Cause:** Liferay 7.1 uses Senna.js for SPA navigation. Traditional `window.onload` or `DOMContentLoaded` events only fire once.
- **Fix:** Use the Liferay SPA hook for dynamic CKEditor initialization:
  ```javascript
  Liferay.on('endNavigate', function(event) {
      // Re-initialize CKEditor instances if needed
  });
  ```

#### Issue 4: Empty or missing Rich Text content in Asset Publisher
- **Cause 1:** The Asset Publisher's display template may be accessing raw XML instead of processed content.
- **Cause 2:** The ADT uses `getContent()` which returns raw XML instead of `getContentByLocale()` or processed content.
- **Fix 1:** Use `@liferay_journal["journal-article"]` taglib in your ADT as shown above.
- **Fix 2:** In the ADT, access processed content:
  ```ftl
  <#assign journalArticle = assetRenderer.getAssetObject() />
  <#assign content = journalArticle.getContentByLocale(locale) />
  ```

---

## 6. DDM Structure XML Import — Known Issues & Fixes

### Issue: CDATA Tags and Field Import Failures
When importing DDM structures via XML (LAR or custom export), the following issues are known in 7.1.3 GA4:

1. **CDATA wrapping problems:** Fields of type `html` (Rich Text) must have their content wrapped in `<![CDATA[...]]>`. If missing or malformed, the field fails to import.
2. **`document_library` field type:** The JSON format for document library references (see Section 2 above) is **not** backward-compatible. Old LAR exports from 7.0 that contain direct URLs will fail to import their document/image fields.

### Patched XML Structure for DDM Import
```xml
<dynamic-element name="Content" type="text_area" index-type="text" instance-id="abc123">
    <dynamic-content language-id="en_US">
        <![CDATA[
            <h1>Valid HTML content here</h1>
            <p>Ensure CDATA wrapping for all HTML fields.</p>
        ]]>
    </dynamic-content>
</dynamic-element>

<dynamic-element name="DocumentFile" type="document_library" index-type="text" instance-id="def456">
    <dynamic-content language-id="en_US">
        <![CDATA[
            {"groupId":"20124","fileEntryId":"36774","uuid":"80269faa-dea9-fd5a-cb78-3c7aa9da51ea"}
        ]]>
    </dynamic-content>
</dynamic-element>
```

**Sanitization Checklist for DDM Import:**
- All HTML/Rich Text field content must be wrapped in `<![CDATA[ ... ]]>`.
- Image and Document fields must use **JSON format** (not a plain URL).
- Field names must match exactly between Structure definition and Article data.
- Remove any references to old `/image/journal/article...` URL patterns.

---

## 7. Categories & Tags

### Managing Categories
```
Site Administration → Content & Data → Categories
```
- Use **Vocabularies** to group related categories.
- Categories can be used in Asset Publisher filters to dynamically select content.

### Managing Tags
```
Site Administration → Content & Data → Tags
```
- Tags are flat (non-hierarchical) keywords for content classification.
- Both categories and tags can be used as dynamic selection criteria in Asset Publisher.

---

## 8. Known LPS Issues for 7.1 CE GA4 (Web Content)

| LPS ID | Description | Status |
|--------|-------------|--------|
| LPS-155637 | Fieldset import failure in DDM structures | Resolved in later fix packs |
| LPS-91026 | Custom password policy durations added to System Settings | Introduced in fix pack de-78/dxp-10 |
| CST-7113 | RCE via DDM templates (mitigation: restrict template creation to trusted users) | Patched in 7.1.1 |

---

## References
- Liferay Help: Creating Structured Web Content — https://help.liferay.com/hc/en-us/articles/360017892912-Creating-Structured-Web-Content
- Liferay Help: Adding Templates with Structures — https://help.liferay.com/hc/en-us/articles/360018171891-Adding-Templates-with-Structures
- Liferay Dev Blog: Oh no, my URLs disappeared (Image JSON change in 7.1) — https://liferay.dev/b/oh-no-my-urls-disappeared-and-how-to-get-them-back-
- Liferay Dev Blog: Divide and Conquer — Rendering Structured Web Content with the Asset Publisher — https://liferay.dev/b/divide-and-conquer-rendering-structured-web-content-with-the-asset-publisher
- Liferay Dev Blog: Accessing a Web Content Structure from ADT — https://liferay.dev/b/accessing-a-web-content-structure-from-application-display-template
- Liferay CST-7113: Remote Code Execution using DDM templates — https://liferay.dev/w/cst-7113-remote-code-execution-using-web-content/ddm-templates
- Liferay KB: Problems with Images in WebContent Structures (apostrophe bug) — https://learn.liferay.com/kb-article/problems-with-images-in-webcontent-structures
- Liferay KB: Importing Web Content Structures with Fieldset Fails — https://learn.liferay.com/kb-article/importing-web-content-structures-with-fieldset-fails
- Liferay Dev Blog: Creating custom DDM field types in 7.x — https://liferay.dev/b/creating-custom-ddm-field-types-in-liferay-7-x
