# Source Code & Log Debugging — Liferay 7.1.3 CE GA4

> **Target Audience:** Server & CLI Administrator, Developers tracing stacktraces
> **Version Tag:** `7.1.3-ga4` — https://github.com/liferay/liferay-portal/tree/7.1.3-ga4
> **Version:** Liferay 7.1.3 CE GA4

---

## 1. Logging Configuration

### 1.1 Log4j Configuration for Liferay 7.1

Create `portal-log4j-ext.xml` in `$LIFERAY_HOME/tomcat/webapps/ROOT/WEB-INF/classes/`:

```xml
<?xml version="1.0"?>
<!DOCTYPE log4j:configuration SYSTEM "log4j.dtd">
<log4j:configuration xmlns:log4j="http://jakarta.apache.org/log4j/">

    <!-- Liferay core logging -->
    <category name="com.liferay.portal">
        <priority value="INFO" />
    </category>

    <!-- Service layer debugging (for specific classes) -->
    <category name="com.liferay.portal.service.impl.UserLocalServiceImpl">
        <priority value="DEBUG" />
    </category>
    <category name="com.liferay.portlet.asset.service.impl.AssetEntryServiceImpl">
        <priority value="DEBUG" />
    </category>
    <category name="com.liferay.portlet.journal.service.impl.JournalArticleLocalServiceImpl">
        <priority value="DEBUG" />
    </category>

    <!-- Spring framework -->
    <category name="org.springframework">
        <priority value="ERROR" />
    </category>

    <!-- Hibernate SQL -->
    <category name="org.hibernate.SQL">
        <priority value="DEBUG" />
    </category>
    <category name="org.hibernate.type.descriptor.sql">
        <priority value="TRACE" />
    </category>

    <!-- Ehcache -->
    <category name="net.sf.ehcache">
        <priority value="WARN" />
    </category>

    <!-- JGroups cluster -->
    <category name="org.jgroups">
        <priority value="INFO" />
    </category>

    <!-- OSGi -->
    <category name="com.liferay.portal.osgi">
        <priority value="INFO" />
    </category>

    <!-- Root logger -->
    <root>
        <priority value="INFO" />
        <appender name="CONSOLE" class="org.apache.log4j.ConsoleAppender">
            <layout class="org.apache.log4j.PatternLayout">
                <param name="ConversionPattern" value="%d{yyyy-MM-dd HH:mm:ss.SSS} %-5p [%t] %c{1}:%L - %m%n" />
            </layout>
        </appender>
        <appender name="FILE" class="org.apache.log4j.RollingFileAppender">
            <param name="file" value="${liferay.home}/logs/liferay.debug.log" />
            <param name="maxFileSize" value="100MB" />
            <param name="maxBackupIndex" value="10" />
            <layout class="org.apache.log4j.PatternLayout">
                <param name="ConversionPattern" value="%d{yyyy-MM-dd HH:mm:ss.SSS} %-5p [%t] %c{1}:%L - %m%n" />
            </layout>
        </appender>
    </root>
</log4j:configuration>
```

### 1.2 Log File Locations

| File | Description |
|------|-------------|
| `$LIFERAY_HOME/logs/liferay.*.log` | Main portal log (rotated daily) |
| `$TOMCAT_HOME/logs/catalina.out` | Tomcat stdout (includes Liferay console output) |
| `$LIFERAY_HOME/logs/audit-*.log` | Audit events (if enabled) |
| `$LIFERAY_HOME/osgi/state/` | OSGi container state (for debugging bundle resolution) |

---

## 2. Stacktrace-to-Source Mapping

Below are common exception patterns, their probable causes, and the exact source files in the `7.1.3-ga4` tag.

### 2.1 `NullPointerException` in User-related Operations

**Typical Stacktrace:**
```
java.lang.NullPointerException
    at com.liferay.portal.service.impl.UserLocalServiceImpl.addUser(UserLocalServiceImpl.java:XXX)
    at com.liferay.portal.service.impl.UserLocalServiceUtil.addUser(UserLocalServiceUtil.java:XXX)
```

**Source File:** `portal-impl/src/com/liferay/portal/service/impl/UserLocalServiceImpl.java`
**GitHub:** https://github.com/liferay/liferay-portal/blob/7.1.3-ga4/portal-impl/src/com/liferay/portal/service/impl/UserLocalServiceImpl.java

**Common Causes:**
- Missing required fields (screenName, emailAddress missing)
- `Contact` or `Organization` association fails
- `ServiceContext` has null attributes

**Diagnostic Steps:**
1. Check if `ServiceContext` is properly initialized via `ServiceContextFactory.getInstance()`.
2. Verify `ScreenName` validity in the database (no duplicates).
3. Enable DEBUG logging for `UserLocalServiceImpl` to trace input parameters.

---

### 2.2 `PrincipalException` in Asset/Security Operations

**Typical Stacktrace:**
```
com.liferay.portal.kernel.security.auth.PrincipalException
    at com.liferay.portlet.asset.service.impl.AssetEntryServiceImpl.getEntry(AssetEntryServiceImpl.java:XXX)
```

**Source File:** `portal-impl/src/com/liferay/portlet/asset/service/impl/AssetEntryServiceImpl.java`
**GitHub:** https://github.com/liferay/liferay-portal/blob/7.1.3-ga4/portal-impl/src/com/liferay/portlet/asset/service/impl/AssetEntryServiceImpl.java

**Common Causes:**
- User lacks `VIEW` permission on the asset.
- Guest role attempting to access a protected asset.
- Missing role assignment causing permission denial.

**Diagnostic Steps:**
1. Verify the user's roles are correctly assigned (`Control Panel → Users → Permissions`).
2. Check `ResourcePermission` table for the asset's `companyId`, `groupId`,
   `name`, `primKey`.
3. Enable `DEBUG` on `com.liferay.portal.security.permission.PermissionChecker` to trace access decisions.

---

### 2.3 `SystemException` in Journal Content Operations

**Typical Stacktrace:**
```
com.liferay.portal.kernel.exception.SystemException
    at com.liferay.portlet.journal.service.impl.JournalArticleLocalServiceImpl.getContent(JournalArticleLocalServiceImpl.java:XXX)
Caused by: java.lang.NullPointerException
    at com.liferay.portlet.journal.util.JournalUtil.processContent(JournalUtil.java:XXX)
```

**Source File:** `portal-impl/src/com/liferay/portlet/journal/service/impl/JournalArticleLocalServiceImpl.java`
**GitHub:** https://github.com/liferay/liferay-portal/blob/7.1.3-ga4/portal-impl/src/com/liferay/portlet/journal/service/impl/JournalArticleLocalServiceImpl.java

**Common Causes:**
- Article XML content is malformed (backward compatibility issue with 7.0 data).
- Image field contains old-format URL instead of JSON (see File 01).
- Missing or invalid DDM structure ID referenced by the article.

**Diagnostic Steps:**
1. Validate the article's `content` XML via `JournalArticle.getContent()`.
2. Check if `DDMStructure` referenced by `structureId` still exists.
3. Look for JSON format vs old URL format in `dynamic-content` of Image fields.

---

### 2.4 `NoSuchGroupException` — Invalid Site Reference

**Typical Stacktrace:**
```
com.liferay.portal.kernel.exception.NoSuchGroupException
    at com.liferay.portal.service.impl.GroupLocalServiceImpl.fetchGroup(GroupLocalServiceImpl.java:XXX)
```

**Source File:** `portal-impl/src/com/liferay/portal/service/impl/GroupLocalServiceImpl.java`
**GitHub:** https://github.com/liferay/liferay-portal/blob/7.1.3-ga4/portal-impl/src/com/liferay/portal/service/impl/GroupLocalServiceImpl.java

**Common Causes:**
- Deleted site but stale references in `layout`, `assetentry`, or `resourcepermission` tables.
- LAR import with missing group mapping.

---

### 2.5 `RequiredFieldException` in DDM form submission

**Typical Stacktrace:**
```
com.liferay.dynamic.data.mapping.exception.RequiredFieldException
    at com.liferay.dynamic.data.mapping.form.values.factory.impl.DDMFormValuesFactoryImpl.create(DDMFormValuesFactoryImpl.java:XXX)
```

**Source File:** `modules/apps/dynamic-data-mapping/dynamic-data-mapping-form-values-factory/src/main/java/com/liferay/dynamic/data/mapping/form/values/factory/internal/DDMFormValuesFactoryImpl.java`
**GitHub:** https://github.com/liferay/liferay-portal/blob/7.1.3-ga4/modules/apps/dynamic-data-mapping/dynamic-data-mapping-form-values-factory/src/main/java/com/liferay/dynamic/data/mapping/form/values/factory/internal/DDMFormValuesFactoryImpl.java

**Common Causes:**
- Required field in a DDM structure not filled by the user.
- JavaScript validation bypassed (e.g., programmatic submission).

---

### 2.6 `WorkflowException` / `ActionExecutorException` — Kaleo Workflow

**Typical Stacktrace:**
```
ActionExecutorException: com.liferay.portal.kernel.scripting.UnsupportedLanguageException: javascript
    at com.liferay.portal.workflow.kaleo.runtime.internal.action.KaleoActionExecutorImpl.execute(KaleoActionExecutorImpl.java:69)
```

**Source File:** `modules/apps/portal-workflow/portal-workflow-kaleo-runtime-impl/src/main/java/com/liferay/portal/workflow/kaleo/runtime/internal/action/KaleoActionExecutorImpl.java`
**GitHub:** https://github.com/liferay/liferay-portal/blob/7.1.3-ga4/modules/apps/portal-workflow/portal-workflow-kaleo-runtime-impl/src/main/java/com/liferay/portal/workflow/kaleo/runtime/internal/action/KaleoActionExecutorImpl.java

**Common Causes:**
- Workflow definition XML uses `<script-language>javascript</script-language>` — only **Groovy** is supported in Liferay 7.1.
- Timer collisions causing `OptimisticLockException` (known issue LPS-182166).

**Fix:** Replace `javascript` with `groovy` in workflow definition XML.

---

### 2.7 `NoNodeAvailableException` — Elasticsearch Connection Failure

**Typical Stacktrace:**
```
NoNodeAvailableException[None of the configured nodes are available:
[{#transport#-1}{...}{127.0.0.1}{127.0.0.1:9300}]]
```

**Source File:** `modules/apps/portal-search-elasticsearch6/portal-search-elasticsearch6-impl/src/main/java/com/liferay/portal/search/elasticsearch6/internal/connection/ElasticsearchConnectionManager.java`
**GitHub:** https://github.com/liferay/liferay-portal/blob/7.1.3-ga4/modules/apps/portal-search-elasticsearch6/portal-search-elasticsearch6-impl/src/main/java/com/liferay/portal/search/elasticsearch6/internal/connection/ElasticsearchConnectionManager.java

**Common Causes:**
- Elasticsearch 6.x is not running on the configured transport address (port 9300).
- Cluster name mismatch between Liferay config and Elasticsearch config.
- Network firewall blocking transport port.
- In Docker: `network.publish_host` not set on Elasticsearch container.

**Fix:** Verify ES transport port accessible; set `clusterName` correctly in `com.liferay.portal.search.elasticsearch6.configuration.ElasticsearchConfiguration.config`:
```
operationMode="REMOTE"
transportAddresses="127.0.0.1:9300"
clusterName="liferay-cluster"
logExceptionsOnly="false"
```

> **Important:** Liferay 7.1.3 uses **Elasticsearch 6.x** with the Transport Client (port 9300), NOT the REST client (port 9200).

---

### 2.8 `NoSuchPortletPreferencesException` — Asset Publisher Failure

**Typical Stacktrace:**
```
com.liferay.portal.kernel.exception.NoSuchPortletPreferencesException
    (static Asset Publisher with custom layout template)
— "Asset Publisher is temporarily unavailable"
```

**Source File:** `modules/apps/web-experience/asset/asset-publisher-web/src/main/java/com/liferay/asset/publisher/web/portlet/AssetPublisherPortlet.java`
**GitHub:** https://github.com/liferay/liferay-portal/blob/7.1.3-ga4/modules/apps/web-experience/asset/asset-publisher-web/src/main/java/com/liferay/asset/publisher/web/portlet/AssetPublisherPortlet.java

**Common Causes:**
- Custom Layout Templates with static Asset Publisher instances fail (LPS-88239).
- `AssetRendererFactory` service not yet available (race condition at startup).

**Fix:** Create config file `com.liferay.asset.publisher.web.configuration.AssetPublisherPortletInstanceConfiguration.config` in `osgi/configs/`:
```
emailAssetEntryAddedEnabled="false"
```
Then restart the bundle via Gogo Shell.

---

### 2.9 `MissingReferenceException` — LAR Import / Staging

**Typical Stacktrace:**
```
com.liferay.exportimport.kernel.exception.MissingReferenceException:
    Missing references detected during import
```

**Source File:** `modules/apps/export-import/export-import-service/src/main/java/com/liferay/exportimport/internal/controller/PortletImportControllerImpl.java`
**GitHub:** https://github.com/liferay/liferay-portal/blob/7.1.3-ga4/modules/apps/export-import/export-import-service/src/main/java/com/liferay/exportimport/internal/controller/PortletImportControllerImpl.java

**Common Causes:**
- The LAR file references entities (users, structures, categories) that do not exist in the target environment.
- Staging publish with page variation throws `ORMException` (LPS-87163).
- Asset Publisher referencing Document folder causes NPE in staging (LPS-197922).

**Fix:** Pre-create referenced entities on target; check the "Missing References" UI during import wizard; avoid nested fieldsets if importing structures.

---

### 2.10 `DuplicateFileException` / `FileExtensionException` — Document Library

**Typical Stacktrace:**
```
com.liferay.document.library.kernel.exception.DuplicateFileException(companyId, repositoryId, fileName, version)
com.liferay.document.library.kernel.exception.FileExtensionException: "pdf"
com.liferay.document.library.kernel.exception.FileSizeException: "large_file.zip"
```

**Source Files (all in `portal-kernel/src/com/liferay/document/library/kernel/exception/`):**
- `DuplicateFileException.java` — https://github.com/liferay/liferay-portal/blob/7.1.3-ga4/portal-kernel/src/com/liferay/document/library/kernel/exception/DuplicateFileException.java
- `FileExtensionException.java` — https://github.com/liferay/liferay-portal/blob/7.1.3-ga4/portal-kernel/src/com/liferay/document/library/kernel/exception/FileExtensionException.java
- `FileSizeException.java` — https://github.com/liferay/liferay-portal/blob/7.1.3-ga4/portal-kernel/src/com/liferay/document/library/kernel/exception/FileSizeException.java
- `FileNameException.java` — https://github.com/liferay/liferay-portal/blob/7.1.3-ga4/portal-kernel/src/com/liferay/document/library/kernel/exception/FileNameException.java

**Common Causes:**
- `DuplicateFileException`: File with same name/title exists in the target folder.
- `FileExtensionException`: Extension not in the allowed list (System Settings → Document Library).
- `FileNameException`: Invalid characters in filename (`/`, `\`, null char).
- `FileSizeException`: File exceeds `dl.file.max.size` or container-level limit.

**Fix:** Check existence before upload with `DLAppService.getFileEntry()`; add extension to allowed list; sanitize filenames; increase `dl.file.max.size` in `portal-ext.properties`.

---

### 2.11 `JspException` / `PWC6033` — Portlet / JSP Compilation

**Typical Stacktrace:**
```
org.apache.jasper.JasperException: PWC6033: Error in Javac compilation for JSP
Caused by: java.lang.NullPointerException: entry
    at com.sun.tools.javac.api.JavacTaskImpl.handleExceptions

— OR —

javax.servlet.jsp.JspException:
    com.liferay.taglib.aui.LayoutTag cannot be cast to javax.servlet.jsp.tagext.Tag
```

**Source File:** `modules/apps/portal-osgi-web/portal-osgi-web-servlet-jsp-compiler/src/main/java/com/liferay/portal/osgi/web/servlet/jsp/compiler/internal/JspServlet.java`
**GitHub:** https://github.com/liferay/liferay-portal/blob/7.1.3-ga4/modules/apps/portal-osgi-web/portal-osgi-web-servlet-jsp-compiler/src/main/java/com/liferay/portal/osgi/web/servlet/jsp/compiler/internal/JspServlet.java

**Common Causes:**
- `PWC6033` + `NullPointerException`: JDK 11.0.6 bug (JDK-8237875) affecting JSP compilation. Known as LPS-107983.
- `ClassCastException`: Tag library JARs duplicated in both `WEB-INF/lib` and Tomcat's global lib.
- `Catastrophic initialization failure`: Guava 30+ pulling in annotations not on classpath.

**Fix:** Downgrade to JDK 11.0.5 or upgrade to 7.2+ for LPS-107983; remove duplicate taglib JARs from `WEB-INF/lib`; downgrade Guava to 23.x.

---

## 3. Service Layer Key Classes Reference

| Class | Service | GitHub Path (7.1.3-ga4) |
|-------|---------|--------------------------|
| `UserLocalServiceImpl` | User management | `portal-impl/src/com/liferay/portal/service/impl/UserLocalServiceImpl.java` |
| `UserServiceImpl` | User permission-checked operations | `portal-impl/src/com/liferay/portal/service/impl/UserServiceImpl.java` |
| `GroupLocalServiceImpl` | Site/Group management | `portal-impl/src/com/liferay/portal/service/impl/GroupLocalServiceImpl.java` |
| `RoleLocalServiceImpl` | Role management | `portal-impl/src/com/liferay/portal/service/impl/RoleLocalServiceImpl.java` |
| `AssetEntryLocalServiceImpl` | Asset entry CRUD | `portal-impl/src/com/liferay/portlet/asset/service/impl/AssetEntryLocalServiceImpl.java` |
| `AssetEntryServiceImpl` | Asset entry (permission-checked) | `portal-impl/src/com/liferay/portlet/asset/service/impl/AssetEntryServiceImpl.java` |
| `JournalArticleLocalServiceImpl` | Web Content CRUD | `portal-impl/src/com/liferay/portlet/journal/service/impl/JournalArticleLocalServiceImpl.java` |
| `JournalArticleServiceImpl` | Web Content (permission-checked) | `portal-impl/src/com/liferay/portlet/journal/service/impl/JournalArticleServiceImpl.java` |
| `DDMStructureLocalServiceImpl` | DDM Structure management | `modules/apps/dynamic-data-mapping/dynamic-data-mapping-service/src/main/java/com/liferay/dynamic/data/mapping/service/impl/DDMStructureLocalServiceImpl.java` |
| `DLFileEntryLocalServiceImpl` | Document & Media file operations | `portal-impl/src/com/liferay/portlet/documentlibrary/service/impl/DLFileEntryLocalServiceImpl.java` |
| `LayoutLocalServiceImpl` | Page management | `portal-impl/src/com/liferay/portal/service/impl/LayoutLocalServiceImpl.java` |
| `OrganizationLocalServiceImpl` | Organization management | `portal-impl/src/com/liferay/portal/service/impl/OrganizationLocalServiceImpl.java` |
| `KaleoActionExecutorImpl` | Workflow action execution | `modules/apps/portal-workflow/portal-workflow-kaleo-runtime-impl/src/main/java/com/liferay/portal/workflow/kaleo/runtime/internal/action/KaleoActionExecutorImpl.java` |
| `DefaultWorkflowEngineImpl` | Workflow engine core | `modules/apps/portal-workflow/portal-workflow-kaleo-runtime-impl/src/main/java/com/liferay/portal/workflow/kaleo/runtime/internal/DefaultWorkflowEngineImpl.java` |
| `WorkflowTaskManagerImpl` | Workflow task management | `modules/apps/portal-workflow/portal-workflow-kaleo-runtime-integration-impl/src/main/java/com/liferay/portal/workflow/kaleo/runtime/integration/internal/WorkflowTaskManagerImpl.java` |
| `ElasticsearchConnectionManager` | ES connection management | `modules/apps/portal-search-elasticsearch6/portal-search-elasticsearch6-impl/src/main/java/com/liferay/portal/search/elasticsearch6/internal/connection/ElasticsearchConnectionManager.java` |
| `ElasticsearchIndexSearcher` | ES search execution | `modules/apps/portal-search-elasticsearch6/portal-search-elasticsearch6-impl/src/main/java/com/liferay/portal/search/elasticsearch6/internal/ElasticsearchIndexSearcher.java` |
| `AssetPublisherPortlet` | Asset Publisher portlet | `modules/apps/web-experience/asset/asset-publisher-web/src/main/java/com/liferay/asset/publisher/web/portlet/AssetPublisherPortlet.java` |
| `PortletExportControllerImpl` | LAR export process | `modules/apps/export-import/export-import-service/src/main/java/com/liferay/exportimport/internal/controller/PortletExportControllerImpl.java` |
| `PortletImportControllerImpl` | LAR import process | `modules/apps/export-import/export-import-service/src/main/java/com/liferay/exportimport/internal/controller/PortletImportControllerImpl.java` |
| `DLFileEntryLocalServiceImpl` | Document Library file ops | `portal-impl/src/com/liferay/portlet/documentlibrary/service/impl/DLFileEntryLocalServiceImpl.java` |

---

## 4. Common Exception Patterns & Quick Fixes

| Exception Pattern | Likely Source Class | Quick Fix |
|-------------------|-------------------|-----------|
| `NullPointerException` in `UserLocalServiceImpl.addUser` | `UserLocalServiceImpl.java` | Check `ServiceContext`, `screenName`, `emailAddress` are non-null |
| `PrincipalException` in `AssetEntryServiceImpl.getEntry` | `AssetEntryServiceImpl.java` | Assign proper role with `VIEW` permission on the asset type |
| `SystemException` in `JournalArticleLocalServiceImpl.getContent` | `JournalArticleLocalServiceImpl.java` | Validate XML content; check structureId and templateKey exist |
| `NoSuchGroupException` in `GroupLocalServiceImpl.fetchGroup` | `GroupLocalServiceImpl.java` | Verify `groupId` exists; re-import LAR with correct mapping |
| `RequiredFieldException` in `DDMFormValuesFactoryImpl.create` | `DDMFormValuesFactoryImpl.java` | Ensure all required DDM fields are submitted with values |
| `StaleObjectStateException` in Hibernate | Any `*LocalServiceImpl` | Refresh entity before update; increase Hibernate versioning consistency |
| `DuplicateKeyException` in database insert | `*LocalServiceImpl` | Check for unique constraint violation (e.g., duplicate `screenName`) |
| `ClassNotFoundException` in portlet deployment | OSGi WAB processor | Check `Import-Package` in MANIFEST.MF; deploy missing dependency bundle |
| `ValidatorException` in LDAP import | `LDAPUserImporterImpl` | Check LDAP attribute mapping; verify LDAP search filter syntax |
| `NoSuchLayoutException` in page rendering | `LayoutLocalServiceImpl` | Page (`plid`) was deleted; restore from backup or trim stale references |
| `ActionExecutorException: UnsupportedLanguageException: javascript` | `KaleoActionExecutorImpl` | Replace `<script-language>javascript</script-language>` with `groovy` in workflow XML |
| `NoNodeAvailableException: None of the configured nodes are available` | `ElasticsearchConnectionManager` | Check ES 6.x transport port (9300); verify cluster name matches; fix Docker network |
| `NoSuchPortletPreferencesException` (Asset Publisher) | `AssetPublisherPortlet` | Create config `AssetPublisherPortletInstanceConfiguration.config` with `emailAssetEntryAddedEnabled="false"` |
| `MissingReferenceException` (LAR import) | `PortletImportControllerImpl` | Pre-create referenced entities; check "Missing References" in import wizard |
| `DuplicateFileException` (file upload) | `DLFileEntryLocalServiceImpl` | Check if file already exists in folder; enable versioning or use unique names |
| `FileExtensionException` (file upload) | `DLFileEntryLocalServiceImpl` | Add extension to allowed list in System Settings → Document Library |
| `FileSizeException` (file upload) | `DLFileEntryLocalServiceImpl` | Increase `dl.file.max.size` in `portal-ext.properties` |
| `PWC6033: Error in Javac compilation for JSP` | `JspServlet` (OSGi) | Downgrade JDK 11.0.6 to 11.0.5 (known Java bug JDK-8237875 / LPS-107983) |
| `OptimisticLockException` (workflow timer) | `KaleoActionExecutorImpl` | Avoid duplicate concurrent task timers (LPS-182166) |
| `search_phase_execution_exception` (ES aggregation) | `ElasticsearchIndexSearcher` | Set `index.number_of_replicas: 0` on single-node ES cluster; fix fielddata mapping |

---

## 5. Using the GitHub Tag for Source-Level Debugging

### Navigate to the Exact Release Tag
```
https://github.com/liferay/liferay-portal/tree/7.1.3-ga4
```

### Search Specific File Patterns
| Pattern | Example URL |
|---------|-------------|
| Class name in path | `https://github.com/liferay/liferay-portal/blob/7.1.3-ga4/portal-impl/src/com/liferay/portal/service/impl/UserLocalServiceImpl.java` |
| OSGi module | `https://github.com/liferay/liferay-portal/blob/7.1.3-ga4/modules/apps/dynamic-data-mapping/dynamic-data-mapping-service/src/main/java/com/liferay/dynamic/data/mapping/service/impl/DDMStructureLocalServiceImpl.java` |
| JSP file | `https://github.com/liferay/liferay-portal/blob/7.1.3-ga4/portal-web/docroot/html/portlet/journal/edit_article.jsp` |
| Taglib | `https://github.com/liferay/liferay-portal/blob/7.1.3-ga4/util-taglib/src/com/liferay/taglib/ui/SearchContainerTag.java` |

### Finding the Source for a Stacktrace Line
When a stacktrace shows:
```
at com.liferay.portlet.journal.service.impl.JournalArticleLocalServiceImpl.getArticle(JournalArticleLocalServiceImpl.java:450)
```

1. Navigate to: `https://github.com/liferay/liferay-portal/blob/7.1.3-ga4/portal-impl/src/com/liferay/portlet/journal/service/impl/JournalArticleLocalServiceImpl.java`
2. Append `#L450` to the URL: `...JournalArticleLocalServiceImpl.java#L450`
3. The exact code at line 450 is displayed.

---

## 6. Log Analysis Pattern

### 6.1 ERROR vs WARN vs DEBUG
Log each exception **in its full context** (not just the exception message):

```
YYYY-MM-DD HH:mm:ss.SSS ERROR [http-nio-8080-exec-3][JournalArticleLocalServiceImpl:285]
    com.liferay.portal.kernel.exception.SystemException: ...
    at com.liferay.portlet.journal.service.impl.JournalArticleLocalServiceImpl.getArticle(...)
    at com.liferay.portlet.journal.service.JournalArticleLocalServiceUtil.getArticle(...)
    ...
Caused by: java.lang.NullPointerException
    at com.liferay.portlet.journal.util.JournalUtil.processContent(JournalUtil.java:75)
    ...
```

**Analysis:**
1. **Thread:** `http-nio-8080-exec-3` — HTTP request thread.
2. **Component:** `JournalArticleLocalServiceImpl:285` — service method at line 285.
3. **Root cause:** `NullPointerException` in `JournalUtil.processContent` at line 75.
4. **Action:** Check `JournalUtil.java` around line 75 — likely dealing with null article XML.

### 6.2 Pattern for OSGi Bundle Errors
```
ERROR [fileinstall-directory-watcher][org_apache_felix_fileinstall:?]
    Unable to start bundle: file:/opt/liferay/deploy/my-bundle.jar
org.osgi.framework.BundleException: ...
    at org.eclipse.osgi.internal.framework.BundleContextImpl.startActivator(...)
Caused by: java.lang.NoClassDefFoundError: com/some/library/SomeClass
```

**Analysis:**
1. **Bundle** `my-bundle.jar` failed to start.
2. **Root cause:** `NoClassDefFoundError` — missing class from a dependency.
3. **Action:** Deploy the bundle containing `com.some.library.SomeClass`, or add it as a dependency in `bnd.bnd`.

---

## 7. Thread Dump Analysis (for Deadlocks / Hangs)

Trigger a thread dump from the terminal (requires `jdk` tools):

```bash
# Find Tomcat PID
jps -l | grep Bootstrap

# Take thread dump
jstack -l <PID> > threaddump_$(date +%Y%m%d_%H%M%S).txt

# On Windows
& "C:\Program Files\Java\jdk1.8.0_xxx\bin\jstack.exe" -l <PID>
```

**Look for these patterns in the thread dump:**
- `BLOCKED` threads with a monitor owner — potential lock contention.
- `HttpServletDispatcher` threads in `TIMED_WAITING` — possible connection pool exhaustion.
- Multiple threads waiting on the same `Liferay Pool` connection — database connection leak.

---

## References
- Liferay GitHub: Tag `7.1.3-ga4` — https://github.com/liferay/liferay-portal/tree/7.1.3-ga4
- Liferay Documentation: Portal Properties — https://docs.liferay.com/ce/portal/7.1/propertiesdoc/portal.properties.html
- Liferay Dev: Recommendations for portal-ext.properties — https://liferay.dev/b/recommendations-for-your-portal-ext-properties
- Liferay Dev: Professional Liferay Deployment — https://liferay.dev/b/professional-liferay-deployment
- Liferay Dev: Troubleshooting from Source — https://liferay.dev/b/troubleshooting-liferay-from-source
- Liferay Learn: Logging Configuration — https://learn.liferay.com/w/dxp/installation-and-upgrades/reference/logging-configuration
- Liferay Learn: Troubleshooting Elasticsearch — https://learn.liferay.com/w/dxp/search/installing-and-upgrading-a-search-engine/elasticsearch/troubleshooting-elasticsearch-installation
- Apache Tomcat SSL How-To — https://tomcat.apache.org/tomcat-9.0-doc/ssl-howto.html
- HikariCP Wiki (official) — https://github.com/brettwooldridge/HikariCP/wiki
