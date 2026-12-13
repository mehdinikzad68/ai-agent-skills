# Liferay 7.1.3 CE GA4 + 7.4.3.132 GA132 — NIGEB Portal

This skill covers **two Liferay versions** — every version-sensitive claim carries its version tag:
- **Liferay Portal 7.1.3 CE GA4** — the archived stack (kept as history). The original NIGEB knowledge base, installed 2026-12-04, is written for this version.
- **Liferay Portal 7.4.3.132 GA132** — the live portal (container `liferay/portal:7.4.3.132-ga132`, `http://127.0.0.1:8080`), running the NIGEB site Mehdi is redesigning. Differences from 7.1.3 live in `references/I-LIFERAY-743-DELTA.md`.

Never answer a version-sensitive question without first establishing which version it is about. A 7.4-only feature must never be presented as available on 7.1.3, and a 7.1.3-only behaviour must never be presented as current on 7.4.3. DXP-only features and Commerce do not exist in either CE version; suggesting them is the classic hallucination this knowledge base was built to prevent.

Installed 2026-12-04 from the Archive's `Web-Developer/LifeRay Website Developer/` tree, canonicalised: the leveled `Liferay_Knowledge_Base/` (July 2026, Quality-Gate-passed per its README) is the primary source; the A–H map files and appendices from `Liferay-7.1.3-CE-GA4-Knowlege-Files/` are the detailed reference layer. Where the two parallel A–D versions differed, the Knowledge-Files versions (with appendices E–H) were kept. The older duplicate set in `Liferay-7.1.3/` was NOT copied.

Dual-version update (v2, 2026-12-13): 7.4.3.132 GA132 added as the live-portal version; the 7.1.3 files were left untouched as the archived-stack reference. All 7.4.3 claims live in `references/I-LIFERAY-743-DELTA.md` with their sources.

## KB validation protocol (mandatory, from GEM-Liferay-DEV / IDE-AI-Rules)

Before answering a Liferay question or writing/reviewing Liferay code:
0. **Which version?** — establish whether the question is about 7.1.3 CE GA4 or 7.4.3.132 GA132 (ask if unclear; the live portal is 7.4.3). Every version-sensitive claim in the answer carries its version tag: `[7.1.3]`, `[7.4.3]`, or `[both]`.
1. **Classify the claim** — is it about a Liferay feature, widget, API, path, or configuration? If yes, it must be validated against `references/` before it is stated.
2. **Check the discrepancies file first** (`references/D-LIFERAY-DISCREPANCIES.md` + `references/anti-hallucination.md`): if the thing is listed as non-existent, inactive, deprecated, or confidence < 0.85, say so and do not build on it.
3. **If the claim can differ between versions, check the delta file** (`references/I-LIFERAY-743-DELTA.md`) before answering: it records what changed, what was removed, and what is new in 7.4.3.
4. **Then check the relevant map** (table below) and answer from it, naming the file the fact came from.
5. **Free-use technologies need no KB validation:** plain HTML/CSS/JS, FreeMarker (FTL) syntax itself, and standard web practice — but the moment they touch a Liferay API, structure, or lifecycle, validation applies again.
6. **Fallback rule:** if the KB does not cover it, say "not in the knowledge base — unverified" and either check the live portal or ask. Never fill a Liferay gap from general model knowledge presented as fact.

## Reference map (load on demand, never all at once)

| Need | File |
|---|---|
| KB overview, quality gate, which file for which problem | `references/kb-readme.md` |
| Anti-hallucination rules (missing features, deprecated tools, SPA traps, CSS conflicts, DDM import bugs) | `references/anti-hallucination.md` |
| Control Panel & Site Administration paths | `references/A-LIFERAY-ADMIN-MAP.md` |
| Widgets & portlets by category | `references/B-LIFERAY-WIDGETS.md` |
| API & services, feature→service mapping, modules | `references/C-LIFERAY-API-SERVICES.md` |
| What does NOT exist / deprecated / low-confidence | `references/D-LIFERAY-DISCREPANCIES.md` |
| 7.1.3 → 7.4.3.132 differences (what changed, what was removed, what is new) | `references/I-LIFERAY-743-DELTA.md` |
| SPA (Senna.js) JavaScript standards | `references/E-LIFERAY-SPA-STANDARDS.md` |
| Faculty DDM structure & FTL guide | `references/F-LIFERAY-FACULTY-DDM-GUIDE.md` |
| Nginx & Tomcat configuration | `references/G-NGINX-TOMCAT-CONFIG.md` |
| Portlet validation via Gogo Shell | `references/H-LIFERAY-GOGO-SHELL-GUIDE.md` |
| Web Content, DDM & Asset Publisher (Level 1) | `references/level1-web-content-ddm.md` |
| Authentication, security, LDAP, SSO (Level 1) | `references/level1-auth-security.md` |
| Roles & permissions matrix (Level 1) | `references/level1-roles-permissions.md` |
| Deployment architecture, portal-ext.properties (Level 2) | `references/level2-deployment.md` |
| Gogo Shell & OSGi debugging (Level 2) | `references/level2-gogo-osgi.md` |
| Source-code & log debugging (Level 2) | `references/level2-source-log-debugging.md` |
| Known issues & LPS tracker, incl. CST-7113, CVE-2022-42130, CVE-2021-33324 (Level 2) | `references/level2-known-issues.md` |
| Faculty profile structure spec (Appendix A) | `references/appendix-a-faculty-structure.md` |
| Category naming (B) / ADT configuration (C) / Record naming (D) / QA & publication policy (E) | `references/appendix-b-category-naming.md`, `appendix-c-adt-config.md`, `appendix-d-record-naming.md`, `appendix-e-qa-policy.md` |
| Faculty ADT standard / test records | `references/faculty-adt-standard.md`, `references/faculty-test-records.md` |
| NIGEB institutes taxonomy & faculty database mapping | `references/nigeb-institutes-taxonomy.md` |

## Golden rules for code (from Central Brain / Orchestrator V3.0)

1. **Configuration Block rule (critical):** every delivered fragment/template/theme piece ships with its configuration block — where it goes, what it depends on, what to set — or it is not delivered.
2. **BEM & prefix rule:** CSS follows BEM with the project prefix; no unprefixed global classes that can collide with Liferay's own (Clay/Lexicon) styles.
3. **SPA rule [both]:** Liferay navigates via SPA on both versions (7.1.3: standalone Senna.js; 7.4.3: the in-repo `frontend-js-spa-web` module — `endNavigate` / `Liferay.SPA` verified live on the GA132 portal, see `references/I-LIFERAY-743-DELTA.md` §2.1). Classic `DOMContentLoaded`-only scripts silently die after the first SPA navigation. Use the `endNavigate` lifecycle, guard against duplicate listener registration (idempotency/global guard) — full pattern in `references/E-LIFERAY-SPA-STANDARDS.md`.
4. **RTL & localisation:** the NIGEB site is Persian/RTL-first. Check direction, font, and localised labels in every UI deliverable; a LTR-only result is an unfinished result.
5. **No import fantasy:** an AI agent cannot produce an import-ready Liferay site (LAR/Theme WAR are not text outputs — see the archive's own honest assessment). Deliver components, structures, templates and instructions; Mehdi imports/configures in the portal.
6. **Roles:** when a task needs a team split, use the Central Brain pattern — orchestrator routes to Frontend / SEO / Copy / UX-Accessibility roles (the Wars-and-Biosphere five-role set in `Prompts-for-liferay portal/` is the worked example) — and keep each role inside its own competence.

## Faculty profiles — QA & Hold rules
Faculty profile work follows Appendix A (structure), Appendix C + Faculty ADT Standard (rendering contract), and Appendix E (publication gate): a profile that fails a Hold rule (missing required field, wrong category per Appendix B, record name off-pattern per Appendix D) is held, not published, and the hold reason is reported. Test records in `references/faculty-test-records.md` are the positive examples to validate templates against.

## Boundaries
- Dual-version: this KB covers 7.1.3 CE GA4 and 7.4.3.132 GA132, each claim version-tagged. Never answer for DXP or any other version from this KB. If the environment moves to a new version, add a delta file for it — do not stretch an existing version's claims.
- Dashboard/portal changes follow Mehdi's standing rule: read-only by default; publishing or changing the live portal needs his approval of the exact change.
- The Liferay development environment is used only for Liferay site projects (Mehdi's standing scope note, 2026-12-01).
