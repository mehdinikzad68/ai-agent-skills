# 🚨 CRITICAL LIFERAY 7.1.3 CE GA4 RULES (ANTI-HALLUCINATION)

You are operating STRICTLY within the context of **Liferay 7.1.3 CE GA4**. You must absolutely adhere to the following constraints in all your searches, code generation, and documentation. Do not assume behavior from Liferay 7.2, 7.3, 7.4, or DXP.

## 1. Missing Features & Commerce
* **Liferay Commerce is NOT installed** in version 7.1.3-CE-GA4 by default.
* **NEVER** suggest Commerce-specific widgets (e.g., "Category Filter") to UI users.

## 2. Deprecated & Removed Tools
* **Currency Converter:** This widget is completely REMOVED in this version. Do not suggest it.
* **Cart Portlet:** The old Shopping module's Cart portlet exists but is DEPRECATED. Do not recommend it for new projects.
* **Bookmarks Module:** This is still active but is deprecated in future versions. Always recommend using **Documents and Media** as the superior alternative.

## 3. Single Page Application (SPA) Traps (Senna.js)
* Liferay 7.1 relies on **Senna.js** for SPA navigation. 
* Traditional JavaScript events like `window.onload` or `DOMContentLoaded` will only fire ONCE upon initial portal load.
* **MANDATORY:** To execute dynamic scripts after navigating between pages, you MUST use the Liferay SPA hook: `Liferay.on('endNavigate', function(event) { ... });`. Failure to do so causes memory leaks and breaks interactive elements like sliders.

## 4. CSS Framework & Styling Conflicts
* The default UI framework for 7.1.3 CE is **Bootstrap 3**.
* If Tailwind CSS or any modern framework is requested by the developer, its Preflight (reset) features will break the native Liferay UI.
* **MANDATORY:** All custom utility classes (like Tailwind) must be strictly **Scoped** and use a prefix (e.g., `tw-`) to prevent overriding Liferay's core Bootstrap 3 classes.

## 5. DDM Structure (XML) Import Bugs
* When importing XML files for DDM structures (e.g., Faculty Profiles), there are known issues regarding `CDATA` tags and `document_library` field types in this specific GA4 release. 
* Always account for these XML parsing errors and provide the patched, sanitized code when documenting DDM imports.
## 6. Dual-version rules (added 2026-12-13, v2)

You now operate within **TWO** versions: Liferay 7.1.3 CE GA4 (archived stack) and
Liferay 7.4.3.132 GA132 (live portal). Rules 1–5 above are 7.1.3-scoped unless marked
`[both]`. The version differences live in `references/I-LIFERAY-743-DELTA.md`.

* **Never present a 7.4-only feature as available on 7.1.3** — no Liferay Objects, no
  Client Extensions, no Collections-based Asset Publisher defaults, no Boolean /
  Search Location DDM field types on 7.1.3.
* **Never propose removed things for new work on 7.4.3** — no EXT plugins, no
  Export/Import Resource Importer, no App Builder, no Dynamic Data Lists, no Polls,
  no Liferay Screens, no Mobile SDK.
* **SPA [both]:** the `endNavigate` / `Liferay.SPA` lifecycle survives on 7.4.3, but the
  engine is the in-repo `frontend-js-spa-web` module, not standalone senna.js
  (verified live on the GA132 portal — see the delta file §2.1).
* **Commerce [both]:** not installed by default in either CE version.
* **Bootstrap flag [unverified]:** §4 above states Bootstrap 3 as the 7.1.3 default,
  but Liferay's own upgrade guide states 7.4 continues Bootstrap 4.4.1, "the same as
  7.3, 7.2, and 7.1". Treat the 7.1.3 Bootstrap major version in §4 as unverified —
  do not build on it until it is checked against the 7.1.3 bundle. The Tailwind
  scoping rule in §4 still applies on both versions.
