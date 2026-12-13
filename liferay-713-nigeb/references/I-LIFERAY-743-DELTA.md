# 7.1.3 CE GA4 → 7.4.3.132 GA132 Delta — NIGEB Portal

> **Purpose:** what changed between the two versions this skill covers, so no 7.4-only
> feature is ever presented as available on 7.1.3 and no 7.1.3-only behaviour is ever
> presented as current on 7.4.3. Every claim below carries a version tag and a source.
> Claims that could not be verified are tagged **[unverified]** with what would settle them.
>
> **Version identity [7.4.3]:** Liferay Portal CE 7.4.3.132-ga132, released 2025-02-19
> (GitHub `liferay/liferay-portal` release `7.4.3.132-ga132`). CE now releases annually,
> aligned with the DXP LTS, and 7.4.3.132-ga132 is the current CE release
> (discuss.liferay.com, "Liferay Portal Community Edition Status?"). The official bundle
> is Tomcat 9.0.98 on OpenJDK 21. The live NIGEB portal runs this exact version
> (container `liferay/portal:7.4.3.132-ga132`, inspection 2026-12-13).
>
> **Version identity [7.1.3]:** Liferay Portal 7.1.3 CE GA4, JDK 8 era, Elasticsearch 6.x
> era. The archived stack is kept as history; the original KB (references A–H, Level 1/2,
> appendices) is written for this version.

## 0. How to use this file

- A claim tagged `[7.4.3]` applies only to 7.4.3.132 GA132 (and later 7.4 updates unless
  noted). A claim tagged `[7.1.3]` applies only to 7.1.3 CE GA4. `[both]` applies to both.
- Before answering a version-sensitive question, SKILL.md step 0 asks "which version?".
  If the answer is the live portal, it is 7.4.3.
- Section 4 lists what did **not** change — the 7.1.3 KB remains valid there, tagged `[both]`.
- Section 6 lists what is still **unverified** — do not answer from it; verify first.

## 1. What is new in 7.4.3 [7.4.3]

### 1.1 Client Extensions — the 7.4-native extension path
- **New in 7.4:** Client Extensions exist entirely outside the OSGi container. They are
  deployed independently and communicate with the portal via REST APIs.
  (Source: Liferay's 7.4 deprecations page recommends "site initializers or client
  extensions" as the replacement for the removed Resource Importer;
  `learn.liferay.com/w/dxp/self-hosted-installation-and-upgrades/upgrading-liferay/deprecations-and-breaking-changes-reference/7-4-deprecations-and-breaking-changes/maintenance-mode-and-deprecations-in-7-4`.)
- **NIGEB consequence:** the project workspace `liferay-workspace/client-extensions/`
  (which holds both NIGEB islands) is the 7.4-native extension path. New portal work
  goes here, not into EXT plugins (removed, §3) or the Resource Importer (removed, §3).

### 1.2 Liferay Objects — low-code custom objects
- **New in 7.4:** Liferay Objects is a low-code way to create custom business objects
  through the UI: define the data model (fields, data types), optionally create custom
  layouts; objects can have one-to-one or one-to-many relationships with any other
  object, including system objects like User.
  (Source: Liferay 7.4 feature highlights, `liferay.com`.)
- **Replaces [7.4.3]:** Dynamic Data Lists (deprecated in 7.3) and App Builder /
  App Builder Workflow (removed in 7.4). Do not build new list-based data features on
  DDL or App Builder on 7.4.3.

### 1.3 Collections, Collection Pages, Display Page Templates
- **Enhanced for 7.4:** Collections, Collection Pages, and Display Page Templates are a
  more flexible alternative to Asset Publisher and Widget Templates. Display pages can
  now be created for Categories, in addition to Web Content, Documents, and Blogs.
  Collection Display fragments support filtering, searching, sorting, and pagination.
  Collection Providers expose filtering configuration and can serve sub-types (e.g. all
  articles of a specific Web Content Structure).
  (Source: Liferay 7.4 feature highlights, `liferay.com`; Learn, "Resources for
  Transitioning from Asset Publisher to Collections".)
- **Asset Publisher default changed [7.4.3]:** in 7.4 U10+ / GA14+, Asset Publishers use
  the collection configuration by default. The old Dynamic and Manual asset selection
  options are deprecated and hidden behind deprecation feature flag LPD-39304
  (from 2024.Q4 / GA129). GA132 is later than GA129, so this applies to the live portal.
  (Source: Learn, "Displaying Assets Using the Asset Publisher Widget".)
- **Custom User Attribute in Asset Publisher [7.4.3]:** deprecated as of DXP 2024.Q1+ /
  Portal GA112+; replaced by Collections and Experiences. GA132 is later than GA112.
  (Source: same Learn page.)

### 1.4 Information Templates for more item types [7.4.3]
- FreeMarker templates for structures are no longer limited to web content: Information
  Templates can now be created for Blog Entries, Documents, Categories, and Assets.
  (Source: Liferay 7.4 feature highlights, `liferay.com`.)

### 1.5 DDM — two new field types [7.4.3]
- Two new Web Content Structure field types: **Boolean** and **Search Location**.
  (Source: Liferay 7.4 feature highlights, `liferay.com`.)
- Everything else about DDM structures (field types, validation, FTL rendering) is
  unchanged unless §6 says otherwise.

### 1.6 Headless Delivery, REST Builder, GraphQL [7.4.3]
- Headless Delivery APIs are expanded in 7.4; REST Builder generates REST APIs and
  GraphQL APIs are available out of the box. The Mobile SDK was removed and replaced by
  Headless Delivery (§3).
  (Source: Liferay 7.4 deprecations page; 7.4 upgrade guide.)

### 1.7 Content Dashboard, Account Management, Stylebooks [7.4.3]
- Content Dashboard now shows Web Content and Documents from all sites and Asset
  Libraries, filterable by asset type. The Account Management widget can be deployed to
  any page (no longer administrator-only). Stylebooks (introduced in 7.3) style theme
  elements without a custom theme.
  (Source: Liferay 7.4 feature highlights, `liferay.com`.)

## 2. What changed (behaviour or default differs) [7.4.3]

### 2.1 SPA engine: senna.js → frontend-js-spa-web [both, mechanism changed]
- **SPA navigation still exists in 7.4** and the navigation lifecycle is unchanged:
  the live GA132 portal serves `/o/frontend-js-spa-web/__liferay__/index.js`, which
  contains `Liferay.SPA` (25 occurrences), `endNavigate` (4), `startNavigate` (4), and
  `data-senna-off` (2) — verified live 2026-12-13 by fetching the portal's own JS.
  The SKILL.md golden rule 3 ("classic `DOMContentLoaded`-only scripts die after SPA
  navigation; use the `endNavigate` lifecycle") therefore applies to **[both]** versions.
- **What changed is the mechanism:** standalone `senna.js` is deprecated; development
  continues inside the `liferay-portal` repo in the `frontend-js-spa-web` module, not as
  an independent project. The last standalone `senna` npm release (v2.7.9) is used by
  pre-EOL versions 7.0–7.3.
  (Source: Learn, "Single-Page Application (SPA)"; skypack/jsDelivr `senna` package notes.)
- **Configuration [both]:** enable/disable SPA in Instance Settings (or System Settings)
  under Infrastructure → Frontend SPA Infrastructure; before 2025.Q4 the portal property
  is `javascript.single.page.application.enabled`.
  (Source: Learn, "Single-Page Application (SPA)".)

### 2.2 Clay / Lexicon major version [7.4.3]
- Several core apps were rewritten on React with **Clay 3** in 7.4. Custom JSP/markup
  customizations must be re-validated against the new front end.
  (Source: Liferay 7.2→7.4 Upgrade Guide, `wasimshaikh.com/tools/liferay-upgrade-planner/7.2-to-7.4`
  — third-party guide checked against Liferay's compatibility matrices 2026-10-12.)
- **Live corroboration:** the GA132 portal homepage serves `@clayui/*` exports
  (`clay/__liferay__/exports/@clayui$alert.js`, etc.) — the Clay 3 npm scope —
  verified live 2026-12-13.
- **Consequence:** ADT/FTL markup written against 7.1.3 (Clay 2 / Lexicon) must be
  re-checked on 7.4.3; do not assume a 7.1.3 template renders identically.

### 2.3 Bootstrap [both]
- Liferay 7.4 continues using **Bootstrap 4 (version 4.4.1)**, the same as 7.3, 7.2,
  and 7.1. What was **removed** is only the Bootstrap 3 & Bootstrap 4 **compatibility
  layer** for themes (§3) — opt in during a theme upgrade or add the layer manually.
  (Source: Liferay, "Upgrading from Liferay 7.x to 7.4" PDF.)

### 2.4 Runtime: JDK and search [7.4.3]
- **JDK:** 7.4 supports JDK 11 for runtime and compilation; the GA132 bundle runs
  OpenJDK 21. JDK 8 is gone from 7.4 (removed from 2024.Q2). 7.1.3 ran on JDK 8.
  (Source: Liferay 7.4 upgrade guide; GA132 bundle listings.)
- **Search:** 7.4 supports Elasticsearch 7.14–7.17 (7.3 dropped Elasticsearch 6).
  The live stack runs `liferay-es-plugins:7.17.27` — consistent.
  (Source: Liferay 7.2→7.4 Upgrade Guide; live stack inspection 2026-12-13.)

### 2.5 portal-ext.properties and upgrade behaviour [7.4.3]
- More legacy properties were **removed or moved to OSGi configuration** in 7.4.
  Diff any carried-over `portal-ext.properties` against the 7.4 defaults and migrate
  anything that no longer applies.
  (Source: Liferay 7.2→7.4 Upgrade Guide.)
- `upgrade.database.auto.run` default is **false** in 7.4: upgrades do not run
  automatically on startup, giving control over database changes.
  (Source: Liferay, "Upgrading from Liferay 7.x to 7.4" PDF.)
- APIs deprecated across the 7.x line are **removed** in 7.4. Recompile all modules
  against the 7.4 target platform and fix remaining references before deploying.
  (Source: Liferay 7.2→7.4 Upgrade Guide.)

## 3. What was removed or archived in 7.4.3 [7.4.3]

All rows below are from Liferay's official 7.4 deprecations page unless noted otherwise
(`learn.liferay.com/.../7-4-deprecations-and-breaking-changes/maintenance-mode-and-deprecations-in-7-4`,
read 2026-12-13). "Removed" = feature and code unavailable. "Archived" = unavailable,
code only in Liferay's sources artifact. "Bundled" = still included (often deprecated).

| Feature | Status in 7.4 | Replacement / note |
|---|---|---|
| EXT Plugins support | **Removed** | Configuration settings and standard extension points. Do not build EXT plugins for 7.4.3. |
| Export/Import Resource Importer | **Removed** (in 7.4 U74 / GA74) | Site initializers or client extensions. |
| App Builder, App Builder Workflow | **Removed** | Liferay Objects (§1.2). |
| Dynamic Data Lists | **Bundled**, deprecated in 7.3 | Liferay Objects (§1.2). |
| Polls | **Removed** | Forms / Forms Reports. |
| Liferay Screens | **Removed** (final version 7.3) | Mobile SDK and headless APIs for mobile development. |
| Mobile SDK | **Removed** | Headless Delivery (§1.6). |
| Bootstrap 3 & 4 compatibility layer | **Removed** | Opt in during theme upgrade or add manually. |
| Image Editor (Soy-based) | **Removed** | React-based image editor. |
| Commerce Account Widget | **Removed** | DXP/Portal Accounts Widget. |
| Commerce Bill of Materials (BOM) | **Removed** | Shop By Diagram. |
| Central Authentication Service (CAS) | **Archived**, deprecated 7.2 | SAML, OpenID Connect, Token-based SSO. |
| Google Login / SSO | **Archived**, deprecated 7.2 | SAML, OpenID Connect, Token-based SSO. |
| NTLM | **Archived**, deprecated 7.2 | Kerberos. |
| OAuth 1.0a | **Archived**, deprecated 7.2 | Liferay Connector to OAuth 2.0. |
| Liferay Sync Connector and Sync Client | **Archived**, deprecated 7.3 | No direct replacement. |
| Liferay Mobile Device Detection Enterprise | **Archived**, deprecated 7.2 | Contact 51Degrees for definitions. |
| Theme: Hello World | **Archived**, deprecated 7.3 | No direct replacement. |
| Web Content Search widget | **Archived** | No direct replacement. |
| Search widget (classic) | **Bundled**, deprecated 7.1 | Search widgets. |
| SOAP Web Services | **Bundled, disabled by default** | JSON web services, REST services, GraphQL services. |
| Digest Authentication | **Bundled** | Requires weak password hash storage (a vulnerability). |
| JAAS support code | **Bundled** | No replacement. |
| Live Users | **Bundled**, deprecated 7.2 | Analytics Cloud. |
| Commerce Categories Navigation widget | **Bundled** | Display Page Templates Menu Display support. |
| Commerce Category Content widget | **Bundled** | Display Page Templates. |
| Custom User Attribute (Asset Publisher) | **Bundled** | Collections and Experiences (§1.3). |
| AlloyUI Components | **Bundled**, deprecated since 7.2 | Flag LPD-57347 controls the `liferay-auto-fields` module. AUI taglibs deprecated as of 7.1 — use Clay. Do not build new work on AlloyUI. |
| Message Boards | **Bundled**, deprecated since 2024.Q4 | Flag LPD-105225. |
| Staging Page Variations | **Bundled**, deprecated | No direct replacement. |

Maintenance mode in 7.4 (supported, no further enhancements): Contacts Module
(Contacts Center, Members, My Contacts, Profile portlets) and Solr Connector
(use Elasticsearch if possible).

## 4. What stays the same [both]

- **DDM structures + ADT/FTL rendering model:** structures, templates, and FreeMarker
  rendering work the same way on both versions. Only the two new field types (§1.5)
  and the Clay 3 markup (§2.2) differ — re-validate templates on 7.4.3.
- **Asset Publisher widget:** still exists on both versions; its configuration model
  changed on 7.4.3 (§1.3).
- **Roles & permissions model, LDAP/SSO:** same model on both versions. (CAS, Google
  Login, and NTLM are archived on 7.4.3 — use SAML, OpenID Connect, or Kerberos.)
- **Gogo Shell / OSGi module model:** same debugging approach on both versions
  (`references/H-LIFERAY-GOGO-SHELL-GUIDE.md`, `references/level2-gogo-osgi.md`).
- **SPA navigation lifecycle:** `endNavigate` / `Liferay.SPA` survive on 7.4.3 (§2.1).
- **portal-ext.properties:** the file still exists on both versions; individual keys
  changed (§2.5).
- **Control Panel structure:** the same areas (Users, Sites, Content, System Settings)
  exist on both versions; individual paths must be verified per page on 7.4.3 (§6).
- **Clay/Lexicon design system:** present on both versions; major version changed
  (Clay 2 on 7.1.3 → Clay 3 on 7.4.3, §2.2).

## 5. NIGEB-specific consequences

1. **Faculty DDM/ADT work [7.4.3]:** structures carry over, but every ADT/FTL template
   written against 7.1.3 must be re-validated against Clay 3 markup on the live portal
   before it is trusted. The Faculty QA & Hold rules (Appendix A/C/E) are version-neutral
   and still apply.
2. **News-section work [7.4.3]:** build the news list on Collections / Collection Display
   (or the Asset Publisher with a collection), not on Dynamic Data Lists and not on the
   old Dynamic/Manual Asset Publisher selection.
3. **New portal work [7.4.3]:** use Client Extensions (`liferay-workspace/client-extensions/`,
   which already holds both NIGEB islands). Never propose EXT plugins, the Resource
   Importer, or App Builder for the live portal.
4. **Authentication [7.4.3]:** if SSO is ever needed, SAML or OpenID Connect — CAS,
   Google Login, and NTLM are archived.
5. **Deployment [7.4.3]:** diff `portal-ext.properties` against the 7.4 defaults before
   carrying any key over from 7.1.3; recompile modules against the 7.4 target platform.
6. **The 7.1.3 stack is archived, not deleted.** If a question is about the archived
   environment, answer from the 7.1.3 files and tag it `[7.1.3]` — do not silently apply
   7.4.3 answers to it.

## 6. Unverified — do not answer from these

- **[unverified]** Whether individual Control Panel paths differ between 7.1.3 and
  7.4.3. Settles it: walk the path on the live GA132 portal (read-only) and compare
  with `references/A-LIFERAY-ADMIN-MAP.md`.
- **[unverified]** The exact list of `portal-ext.properties` keys removed or moved to
  OSGi configuration in 7.4. Settles it: diff the 7.1.3 file against the 7.4 defaults
  from the official bundle.
- **[unverified]** Whether any 7.1.3 DDM field type besides Boolean and Search Location
  changed (added, removed, or re-typed) in 7.4. Settles it: the official 7.4 DDM
  documentation or a side-by-side check on both portals.
- **[unverified]** Whether the 7.1.3 Faculty ADT standard renders byte-identically on
  7.4.3. Settles it: render the faculty test records (`references/faculty-test-records.md`)
  on the live portal and compare.
- **[unverified]** The full 7.4 breaking-changes list beyond the deprecations table in §3.
  Settles it: Liferay's "7.4 Breaking Changes" reference
  (`learn.liferay.com/.../7-4-deprecations-and-breaking-changes/`, linked from the
  deprecations page read 2026-12-13).
- **[unverified]** The Bootstrap major version on 7.1.3. `references/anti-hallucination.md`
  §4 states Bootstrap 3 as the 7.1.3 default, but Liferay's upgrade guide states 7.4
  continues Bootstrap 4.4.1, "the same as 7.3, 7.2, and 7.1". Settles it: check the
  7.1.3 bundle's frontend CSS. Do not build on either version number until then.

## Sources (read 2026-12-13)

1. Liferay Learn, "Maintenance Mode and Deprecations in 7.4" (official):
   `https://learn.liferay.com/w/dxp/self-hosted-installation-and-upgrades/upgrading-liferay/deprecations-and-breaking-changes-reference/7-4-deprecations-and-breaking-changes/maintenance-mode-and-deprecations-in-7-4`
2. Liferay Learn, "Single-Page Application (SPA)" (official):
   `https://learn.liferay.com/w/dxp/sites/optimizing-sites/single-page-application`
3. Liferay Learn, "Displaying Assets Using the Asset Publisher Widget" (official):
   `https://learn.liferay.com/w/dxp/sites/displaying-content/using-the-asset-publisher-widget/displaying-assets-using-the-asset-publisher-widget`
4. Liferay Learn, "Resources for Transitioning from Asset Publisher to Collections" (official):
   `https://learn.liferay.com/w/reference/customer-portal-legacy-articles/announcements/resources-for-transitioning-from-asset-publisher-to-collections`
5. Liferay, "Liferay 7.4 — New & Improved Feature Highlights" (official):
   `https://www.liferay.com/documents/10182/3292406/Liferay+DXP+7.4+Nuevas+y+mejoradas+funcionalidades.pdf/c071cf9b-9df6-2280-b0c5-217c1e6ae291?version=1.0&t=1635876619982&download=true`
6. Liferay, "Upgrading from Liferay 7.x to 7.4" (official):
   `https://www.liferay.com/documents/10182/3292406/Upgrading+from+Liferay+7.x+to+7.4.pdf/f8248f99-8337-6c68-828b-2c5df909bfe4?t=1663731169764`
7. GitHub `liferay/liferay-portal`, release 7.4.3.132-ga132 (2025-02-19):
   `https://www.webkkk.net/liferay/liferay-portal/releases/tag/7.4.3.132-ga132`
8. Liferay Discuss, "Liferay Portal Community Edition Status?" (CE annual cycle, GA132 current):
   `https://discuss.liferay.com/t/liferay-portal-community-edition-status/119`
9. Liferay 7.2→7.4 Upgrade Guide (third-party, checked against Liferay's compatibility matrices 2026-10-12):
   `https://www.wasimshaikh.com/tools/liferay-upgrade-planner/7.2-to-7.4`
10. Live portal verification 2026-12-13 (read-only): homepage `http://127.0.0.1:8080/`
    HTTP 200 (68,720 bytes) references `/o/frontend-js-spa-web/__liferay__/index.js`
    and `@clayui/*` exports; that JS (38,248 bytes) contains `Liferay.SPA` (25),
    `endNavigate` (4), `startNavigate` (4), `data-senna-off` (2). Live stack inspection
    2026-12-13: image `liferay/portal:7.4.3.132-ga132`, ES `liferay-es-plugins:7.17.27`.
