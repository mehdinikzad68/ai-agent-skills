# Known Issues & JIRA Tracker — Liferay 7.1.3 CE GA4

> **Target Audience:** Server & CLI Administrator (Patch Management, Troubleshooting)
> **Version:** Liferay 7.1.3 CE GA4 (Tag: `7.1.3-ga4`)
> **Critical Note:** CE GA4 does NOT receive official DXP fix packs. Security fixes for CE are only available via new GA releases or manual source patches. All DXP fix pack references below are for enterprise customers only.

---

## 1. Critical Security Issues

### CST-7113: Remote Code Execution via DDM Templates
| Field | Details |
|-------|---------|
| **CVE** | N/A (Liferay internal ticket) |
| **Affects** | Liferay Portal 6.2 CE, 7.0, 7.1.0 and earlier |
| **Description** | Remote Code Execution (RCE) via Web Content / DDM Templates. An attacker with permission to create or edit DDM templates can execute arbitrary code on the server. |
| **Fix** | Patched in Liferay Portal 7.1.1 and later. For 7.1.3 GA4, this should already be addressed. |
| **Workaround** | Review permissions — do not grant untrusted users `ADD_TEMPLATE` or `UPDATE_TEMPLATE` permissions on DDM structures. |
| **Reference** | https://liferay.dev/w/cst-7113-remote-code-execution-using-web-content/ddm-templates |

### CVE-2022-42130: DDM Permission Flaw
| Field | Details |
|-------|---------|
| **CVE** | CVE-2022-42130 |
| **Affects** | Liferay Portal 7.1.0 through 7.4.3.4 |
| **Description** | The Dynamic Data Mapping (DDM) module does not perform proper permission checks before returning form entries. Any authenticated user can access all form entries across all organizations via REST API. |
| **Fix** | Apply security patch from Liferay Support. |
| **API Endpoint** | `/o/headless-form/v1.0/forms/{formId}/form-records` |
| **Reference** | https://www.cve.news/cve-2022-42130/ |

### CVE-2021-33324: Page Permission Bypass
| Field | Details |
|-------|---------|
| **CVE** | CVE-2021-33324 |
| **Affects** | Liferay Portal 7.1.0 through 7.3.1; DXP 7.1 before FP-20 |
| **Description** | The Layout module does not properly check page permissions. Remote authenticated users without `VIEW` permission can view a page via Site Administration → Page Administration. |
| **Fix** | DXP 7.1 Fix Pack 20+; CE users must upgrade to 7.3.2+ |
| **Reference** | https://nvd.nist.gov/vuln/detail/CVE-2021-33324 |

### LPS-88877: License File in lpkg Blocks Deployment
| Field | Details |
|-------|---------|
| **Affects** | Liferay Portal 7.1 CE GA3, GA4 |
| **Symptom** | A license file inside an `.lpkg` file prevents manual application deployment. |
| **Workaround** | Remove the license file from inside the `.lpkg` file, then deploy manually. |
| **Reference** | https://liferay.dev/b/liferay-portal-7-1-ce-ga3-release |

---

## 2. DDM (Dynamic Data Mapping) — Known Bugs

### LPS-155637: Fieldset Import Failure in DDM Structures
| Field | Details |
|-------|---------|
| **Affects** | DXP 7.1 (and higher) |
| **Symptom** | Import of a LAR file fails when a web content structure contains a fieldset, with `ConstraintViolationException` error. |
| **Root Cause** | Bug in the DDM structure import logic when resolving nested fieldsets. |
| **Fix** | Resolved in later DXP fix packs. |
| **Workaround** | Avoid nested fieldsets in structures that need to be exported/imported via LAR. |
| **Reference** | https://learn.liferay.com/kb-article/importing-web-content-structures-with-fieldset-fails |

### LPS-172231: LAR Import — Fieldset Reference Cannot Be Found
| Field | Details |
|-------|---------|
| **Affects** | DXP 7.3, 7.4 — may affect 7.1 with nested structures |
| **Symptom** | Error during LAR import: "There are missing references that could not be found in the current environment. Please import the following elements first: Dynamic Data Mapping Structure: Demo Fieldset" |
| **Fix** | DXP 7.4 Update 60+ or request hotfix with LPS-172231 |
| **Reference** | https://learn.liferay.com/kb-article/unable-to-import-lar-files-if-the-site-has-structures-with-fieldsets-inside-them |

### Repeatable Structure Items Cause Publish Failure
| Field | Details |
|-------|---------|
| **Affects** | DXP 7.1, DXP 7.2 |
| **Symptom** | Creating a repeatable section inside another repeatable section in a web content structure causes `ddm_form.js:4083 Uncaught TypeError: Cannot read property 'get' of undefined`. Publishing is blocked. |
| **Fix** | DXP Fix Pack 17+ (for 7.1), DXP Fix Pack 4+ (for 7.2) |
| **Reference** | https://learn.liferay.com/kb-article/repeatable-web-content-structure-items-causes-error-and-block-publishing |

### Image Apostrophe Bug in Staging Publish
| Field | Details |
|-------|---------|
| **Affects** | DXP 7.1 |
| **Symptom** | When a web content has an Image field with an apostrophe in the description/alt text (e.g., "this image doesn't work"), the staging publish to Live fails with an XPath parsing error: `Invalid XPath expression: //dynamic-element[@type='image']/dynamic-content[contains(text(),'...this image doesn't work...')]`. |
| **Fix** | DXP Fix Pack 6+ |
| **Workaround** | Avoid apostrophes in image description/alt text fields. |
| **Reference** | https://learn.liferay.com/kb-article/problems-with-images-in-webcontent-structures |

### DDM XML / CDATA Import Bug (GA4-Specific)
| Field | Details |
|-------|---------|
| **Affects** | Liferay Portal 7.1.3 CE GA4 |
| **Symptom** | When importing XML files for DDM Structures (e.g., Faculty Profiles), the XML parser fails on `CDATA` tags, especially when combined with `document_library` field types. The structure either imports incorrectly or fails entirely. |
| **Root Cause** | Known XML parsing issue in GA4's DDM import logic related to how `CDATA` sections are handled inside `document_library` dynamic-element definitions. |
| **Workaround** | Before importing DDM structure XML: (1) Remove unnecessary `CDATA` wrappers around field values, (2) Use sanitized XML without embedded HTML inside `document_library` field definitions. |
| **Reference** | Documented in `.opencode/rules/anti-hallucination.md` for this project — applies specifically to GA4. |

### DDM Structure with Documents and Media Field — Not Visible in Template
| Field | Details |
|-------|---------|
| **Affects** | DXP 7.1 FP-8 (may also affect CE GA4) |
| **Symptom** | A DDM Structure created with a "Documents and Media" field type does not appear under the "Fields" section when creating a Web Content Template. The field is defined in the structure but is invisible to the template editor. |
| **Workaround** | Use the field ID manually in the template instead of relying on the drag-and-drop field picker. |
| **Reference** | Documented in Liferay DXP 7.1 FP-8 Known Issues. |

### LPS-89111: Drag-and-Drop Pages Under "Link to URL" — Config Not Saved
| Field | Details |
|-------|---------|
| **Affects** | DXP 7.1 |
| **Symptom** | When dragging pages under "Link to URL" type pages, the structure change appears to work, but after browser refresh the page order is not saved. |
| **Fix** | DXP Fix Pack 7+ |
| **Reference** | https://learn.liferay.com/kb-article/liferay-dxp-7.1-known-issues |

---

## 3. Senna.js (SPA) — Known Issues

### LPS-73892: Internet Explorer 11 Memory Leaks (Senna.js-Related)
| Field | Details |
|-------|---------|
| **Affects** | Liferay Portal 7.1 CE GA4, all versions with SPA enabled |
| **Symptom** | As browser memory usage increases, pages may render with mobile styling unexpectedly; browser may run out of memory and crash. Senna.js SPA engine exacerbates IE11's existing memory leak problem. Also affects Edge. |
| **Root Cause** | Root cause exists within IE11 itself (reproducible on third-party sites), but Senna.js continuous page navigation accelerates memory growth. |
| **Workaround** | Set `javascript.single.page.application.enabled=false` in `portal-ext.properties` to disable SPA globally. |
| **Reference** | https://learn.liferay.com/kb-article/internet-explorer-11-memory-leaks |

### LPS-102605: Selective SPA Disable for IE11
| Field | Details |
|-------|---------|
| **Affects** | DXP 7.1 FP-16+, DXP 7.3+ (not available in CE GA4 natively) |
| **Description** | Enhancement to add GUI configuration to selectively disable SPA on Internet Explorer browsers only. |
| **Fix** | Available in DXP 7.1 FP-16+, DXP 7.2 FP-4+, DXP 7.3 via Control Panel → System Settings → Platform → Infrastructure → Frontend SPA Infrastructure. Not available in CE GA4. |

### General SPA Patterns for GA4

| Issue | Symptom | Mitigation |
|-------|---------|------------|
| **Memory Leak on Navigation** | Page performance degrades as user navigates the portal; JavaScript heap grows unbounded. | Use `Liferay.on('endNavigate', ...)` instead of `DOMContentLoaded` or `window.onload`. |
| **CKEditor fails after SPA navigation** | Rich Text editor toolbar disappears when navigating away and back. | Re-initialize CKEditor instances in the `endNavigate` hook. |
| **jQuery plugins break after page load** | Plugins that rely on `$(document).ready()` stop working after navigation. | Wrap initialization in `Liferay.on('endNavigate', ...)`. |
| **Form submission fails on dynamic pages** | Forms rendered via AJAX lose CSRF tokens or fail to submit. | Ensure `p_auth` token is refreshed on each SPA navigation. |

**Reference:** Liferay anti-hallucination rules for SPA — see `.opencode/rules/anti-hallucination.md`.

---

## 4. OSGi & Deployment Issues

### LPS-86824: CDI Portlets Do Not Deploy on 7.1
| Field | Details |
|-------|---------|
| **Affects** | DXP 7.1 FP3+ |
| **Symptom** | CDI (Contexts and Dependency Injection) portlets fail to deploy after Fix Pack 3. |
| **Workaround** | Avoid using CDI portlets or downgrade Fix Pack. |
| **Fix** | Resolved in a subsequent fix pack. |

### Bundle Stuck at "Resolved" — Missing Dependencies
| Field | Details |
|-------|---------|
| **Symptom** | Custom portlet bundle remains in `RESOLVED` state; `diag <bundleId>` shows `Unresolved requirement: Import-Package`. |
| **Common Causes** | Mismatched `Import-Package` version ranges in `bnd.bnd`; missing transitive dependencies; deployment order. |
| **Diagnosis** | Use `inspect requirement package <bundleId>` and `inspect capability package` to match imports against available exports. |
| **Fix** | Adjust version range in `bnd.bnd` to `[1.0.0,2.0.0)`; deploy the bundle exporting the missing package first. |

### LPS-91042: Forms on IE11 Get Stuck
| Field | Details |
|-------|---------|
| **Affects** | DXP 7.1, CE GA4 |
| **Symptom** | Adding a form on IE11 causes the form page to get stuck at loading. |
| **Fix** | Resolved in later fix packs (DXP only). Listed as the primary known issue in the GA4 release announcement. |
| **Reference** | https://liferay.dev/b/liferay-portal-7-1-ce-ga4-release |

### LPS-86955: IE11 Compatibility Issue
| Field | Details |
|-------|---------|
| **Affects** | Liferay Portal 7.1 CE GA3, GA4 |
| **Symptom** | IE11 does not work properly with the release. Known from GA3 and carried forward to GA4. |
| **Workaround** | Use Chrome or Firefox instead of Internet Explorer 11. |
| **Reference** | https://liferay.dev/b/liferay-portal-7-1-ce-ga3-release |

### LPS-88239: Asset Publisher — Static Instance Fails with Custom Layout Template
| Field | Details |
|-------|---------|
| **Affects** | DXP 7.1 |
| **Symptom** | A static Asset Publisher portlet placed on a page with a custom Layout Template throws `NoSuchPortletPreferencesException` with message "Asset Publisher is temporarily unavailable." |
| **Fix** | Create OSGi config file `com.liferay.asset.publisher.web.configuration.AssetPublisherPortletInstanceConfiguration.config` with `emailAssetEntryAddedEnabled="false"` in `osgi/configs/` and restart the bundle. |
| **Reference** | LPS-88239 (no public KB link available) |

---

## 5. Clustering Issues

### LPS-86712: JDBC_PING Cluster Discovery Failure
| Field | Details |
|-------|---------|
| **Affects** | DXP 7.0, 7.1 |
| **Symptom** | JGroups clustering fails to discover nodes when using `JDBC_PING` for peer discovery. |
| **Workaround** | Switch to `TCPPING` unicast with explicit `initial_hosts` configuration (see `01_Deployment_Architecture.md`). |

### LPS-173945: Cache Serialization Error in Clustered Staging
| Field | Details |
|-------|---------|
| **Affects** | DXP 7.1+ |
| **Symptom** | `RuntimeException: Unable to write ordinary serializable object StringTemplateResource@...` at `ClusterLinkPortalCacheReplicator.notifyEntryUpdated` during staging operations in a cluster. |
| **Fix** | Apply hotfix containing LPS-173945 or upgrade to 7.3+. |

---

## 6. Upgrade & Migration Issues

### DynamicDataMappingUpgradeProcess — NullPointerException During Upgrade
| Field | Details |
|-------|---------|
| **Affects** | DXP 7.4 (may affect upgrades from 7.1 to later versions) |
| **Symptom** | NPE in `DDMFormValuesJSONDeserializer.getDDMFormFieldValues()` during upgrade from 7.1 to 7.4. Caused by empty `data_` field in `DDMContent` table for Forms submissions. |
| **Fix** | Clear or populate empty `data_` values in `DDMContent` table before upgrade. |
| **Reference** | https://learn.liferay.com/kb-article/failed-upgrade-process-com.liferay.dynamic.data.mapping.internal.upgrade.v1_1_2.dynamicdatamappingupgradeprocess |

### LPS-84962: Blog Entries Lost After LAR Import
| Field | Details |
|-------|---------|
| **Affects** | DXP 7.1 FP1 |
| **Symptom** | Users cannot access Blog entries after importing a LAR onto a new Site. |
| **Fix** | Resolved in FP3+. |

### LPS-85215: SearchException on Portal Shutdown
| Field | Details |
|-------|---------|
| **Affects** | DXP 7.1 FP2 |
| **Symptom** | `com.liferay.portal.kernel.search.SearchException: Unable to delete document` error appears in console when the portal server is shut down. |
| **Fix** | Applies to FP2; resolved in later fix packs. |

### LPS-86861: Elasticsearch NPE When Reverting Fix Pack
| Field | Details |
|-------|---------|
| **Affects** | DXP 7.1 FP5/SP1 |
| **Symptom** | `java.lang.NullPointerException` at `BaseElasticsearchConnection.getClusterHealthResponse()` when trying to roll back to a previous fix pack after upgrading to FP-5/SP-1. |
| **Fix** | Resolved in later fix packs. |

### LPS-73485 / LPS-69800 / LPS-69921: Orphaned DDM Templates Cause NPE During Migration (6.2 → 7.1)
| Field | Details |
|-------|---------|
| **Affects** | Liferay Portal migrating from 6.2 to 7.1 |
| **Symptom** | `NullPointerException` during upgrade from 6.2 to 7.1 when orphaned DDM templates exist (templates with no associated structure). |
| **Fix** | Delete orphaned DDM templates in 6.2 before migration. Run DDM verification process in 6.2 first. |
| **Reference** | https://liferay.dev/b/liferay-migration-6-2-to-7-1 |

---

## 7. Search & Elasticsearch Issues

### LPS-106300: Custom Filter Widget Does Not Work with Search Page Named "Search"
| Field | Details |
|-------|---------|
| **Affects** | Liferay Portal 7.1, 7.2 |
| **Symptom** | Custom Filter widget configurations in Search widgets do not work properly when the search results page has the friendly URL `/search`. |
| **Workaround** | Rename the search results page to something other than "Search" (e.g., "Search Results") so the friendly URL differs from the reserved path. |

### LPS-86942: Search Insights Widget Shows Empty Query Data
| Field | Details |
|-------|---------|
| **Affects** | DXP 7.1 FP3 |
| **Symptom** | The Search Insights portlet displays blank/empty query data after performing a search. |
| **Fix** | No fix pack specified for this issue. |

### Embedded Elasticsearch Breakage on WebSphere (DXP 7.1 FP5)
| Field | Details |
|-------|---------|
| **Affects** | DXP 7.1 FP5 on WebSphere |
| **Symptom** | LCS boot delegation property on WebSphere breaks the embedded Elasticsearch 6.5 bundled with DXP 7.1 FP5. |
| **Workaround** | Available at Liferay Help Center. |

---

## 8. Staging & Export-Import Issues

### LPS-87163: ORMException When Enabling Staging with Page Variation
| Field | Details |
|-------|---------|
| **Affects** | DXP 7.1 FP3 |
| **Symptom** | When enabling staging with page variation for a site with content, an `ORMException` is thrown and staging fails to enable. |
| **Fix** | Resolved in DXP Fix Pack 5. |

### LPS-197922: Asset Publisher NPE During Staging Publish
| Field | Details |
|-------|---------|
| **Affects** | DXP 7.1+ |
| **Symptom** | `NullPointerException` at `ContentManager._getLayoutClassedModelPageContentsJSONArray` when publishing pages with an Asset Publisher referencing a Document folder. |
| **Fix** | Apply patch for LPS-197922 or upgrade to 2023.Q4+. |

---

## 9. Known Issue Matrix by DXP Fix Pack

| Issue ID | Description | Affects CE GA4? | Fixed In |
|----------|-------------|-----------------|----------|
| CVE-2021-33324 | Page permission bypass via Site Admin | **Yes** | DXP FP20+ / Portal 7.3.2+ |
| CST-7113 | RCE via DDM Templates | **Yes** (fixed in GA4) | 7.1.1 |
| CVE-2022-42130 | DDM REST API permission flaw | **Yes** | Security patch |
| LPS-73892 | Senna.js + IE11 memory leaks | **Yes** | Disable SPA in portal-ext |
| LPS-88877 | License file in lpkg blocks deployment | **Yes** | Remove license from lpkg |
| LPS-86955 | IE11 compatibility (carried from GA3) | **Yes** | Use Chrome/Firefox |
| LPS-91042 | Forms stuck on IE11 | **Yes** | Later fix pack (DXP) |
| Apostrophe bug | Image field apostrophe breaks staging | Partial (DXP only) | DXP FP6+ |
| DDM XML/CDATA | CDATA + document_library field import failure | **Yes** (GA4-specific) | Sanitize XML before import |
| LPS-88239 | Asset Publisher static instance fails | Partial (DXP) | OSGi config workaround |
| DDM field visibility | Document_Media field not in template editor | Partial (DXP) | Use field ID manually |
| Repeatable structure bug | TypeError in ddm_form.js nested repeatable | Partial (DXP) | DXP FP17+ (7.1) |
| LPS-89111 | Drag-drop pages under URL type not saved | Partial (DXP) | DXP FP7 |
| LPS-89464 | Drop-down in page config closes on Chrome | Partial (DXP) | DXP FP7 |
| LPS-87163 | ORMException with staging + page variation | Partial (DXP) | DXP FP5 |
| LPS-86824 | CDI Portlets fail to deploy | Partial (DXP) | DXP FP3+ |
| LPS-86863 | Console warnings on Wildfly | Partial (DXP) | DXP FP4 |
| LPS-86712 | JDBC_PING cluster discovery failure | **Yes** | Use TCPPING unicast |
| LPS-85215 | Search exception on server shutdown | Partial (DXP) | DXP FP2+ |
| LPS-84962 | Blog entries lost after LAR import | Partial (DXP) | DXP FP3 |
| LPS-85049 | Cannot search organization by tag | Partial (DXP) | DXP FP4 |
| LPS-86861 | Elasticsearch NPE on fix pack rollback | Partial (DXP) | Later fix pack |
| LPS-106300 | Custom Filter widget + /search path conflict | **Yes** | Rename search page |
| LPS-173945 | Cluster cache serialization in staging | Partial (DXP) | Upgrade to 7.3+ |
| LPS-182166 | Workflow OptimisticLockException with timers | **Yes** | Avoid duplicate concurrent timers |
| LPS-197922 | Asset Publisher NPE in staging publish | Partial (DXP) | Patch LPS-197922 |

---

## 10. Patch and Fix Pack Strategy for 7.1 CE GA4

### Important Notes
- **Liferay 7.1 CE GA4** is the Community Edition. Official fix packs are only available for **DXP** (Enterprise) customers.
- For CE, security fixes and major bug fixes are released via **new GA releases** (e.g., 7.1.1, 7.1.2). GA4 is the final CE release in the 7.1 line.
- The `7.1.3-ga4` tag on GitHub represents the **source code for this exact release**.
- CE administrators must manually apply source-level patches or upgrade to a newer Liferay version for most fixes.

### Recommended Actions

| Priority | Action | Rationale |
|----------|--------|-----------|
| **Critical** | Restrict DDM template creation permissions (CST-7113) | Prevent RCE through templates |
| **Critical** | Set `javascript.single.page.application.enabled=false` | Prevent IE11 memory exhaustion from Senna.js (LPS-73892) |
| **High** | Sanitize DDM XML imports — remove unnecessary CDATA wrappers | Prevent XML parsing failures with `document_library` fields (GA4-specific) |
| **High** | Avoid nested fieldsets in DDM structures | Prevent LAR import failures |
| **High** | Avoid apostrophes in image descriptions when using staging | Prevent staging publish failures |
| **High** | Use TCP unicast instead of multicast for JGroups clustering | Avoid network-level multicast issues (LPS-86712) |
| **Medium** | Use `endNavigate` hook instead of `DOMContentLoaded` | Prevent SPA memory leaks |
| **Medium** | Rename search page from "Search" if Custom Filter widget fails | Avoid LPS-106300 |
| **Medium** | Check license files in `.lpkg` before deployment | Prevent LPS-88877 blocking deployment |
| **Low** | Verify DDM Content table before upgrades | Avoid NPE during upgrade processes |
| **Low** | Remove orphaned DDM templates before 6.2 → 7.1 migration | Prevent LPS-73485 / LPS-69800 |

---

## References
- Liferay Learn: Known Issues DXP 7.1 Fix Packs — https://learn.liferay.com/kb-article/known-issues-liferay-dxp-7.1-fix-packs-and-service-packs
- Liferay Dev: CST-7113 (RCE via DDM Templates) — https://liferay.dev/w/cst-7113-remote-code-execution-using-web-content/ddm-templates
- Liferay KB: Importing Web Content Structures with Fieldset Fails — https://learn.liferay.com/kb-article/importing-web-content-structures-with-fieldset-fails
- Liferay KB: Unable to Import LAR with Fieldset Structures — https://learn.liferay.com/kb-article/unable-to-import-lar-files-if-the-site-has-structures-with-fieldsets-inside-them
- Liferay KB: Repeatable Structure Items Error — https://learn.liferay.com/kb-article/repeatable-web-content-structure-items-causes-error-and-block-publishing
- Liferay KB: Image Apostrophe Bug — https://learn.liferay.com/kb-article/problems-with-images-in-webcontent-structures
- Liferay KB: DDMContent NPE During Upgrade — https://learn.liferay.com/kb-article/failed-upgrade-process-com.liferay.dynamic.data.mapping.internal.upgrade.v1_1_2.dynamicdatamappingupgradeprocess
- Liferay KB: IE11 Memory Leaks — https://learn.liferay.com/kb-article/internet-explorer-11-memory-leaks
- Liferay Dev: GA4 Release Notes — https://liferay.dev/b/liferay-portal-7-1-ce-ga4-release
- Liferay Dev: GA3 Release Notes (IE11 issue) — https://liferay.dev/b/liferay-portal-7-1-ce-ga3-release
- Liferay Dev: Migration 6.2 to 7.1 (DDM orphaned templates) — https://liferay.dev/b/liferay-migration-6-2-to-7-1
- CVE-2022-42130: DDM Permission Flaw — https://www.cve.news/cve-2022-42130/
- CVE-2021-33324: Page Permission Bypass — https://nvd.nist.gov/vuln/detail/CVE-2021-33324
- Liferay GitHub: Pull Requests referencing LPS issues — https://github.com/liferay/liferay-portal/pulls?q=is%3Apr+LPS
