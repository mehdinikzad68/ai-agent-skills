# Modern Web Guidance — local trial wrapper (reviewed 2026-12-10)

Upstream: `GoogleChrome/modern-web-guidance` ( stewarded by Chrome, Edge, Firefox and MDN teams; Apache-2.0). This wrapper adapts the upstream SKILL.md for Vision's environment after a three-look review (full SKILL.md text read, CLI smoke-tested live, version pinned). **Status: TRIAL** — installed on Mehdi's approval (option [1], 2026-12-10) for use on one web project first (Hami Darman page/mockup work); promote or remove after a real comparison.

## Version pin (differs from upstream on purpose)

Upstream commands use `modern-web-guidance@latest`. **Never use `@latest` here.** The reviewed, pinned version is:

```
npx -y modern-web-guidance@1.0.4 search "<query>"
npx -y modern-web-guidance@1.0.4 retrieve "<id>"
```

Upgrading the pin requires a fresh review of the new version's SKILL.md and a live smoke test, recorded here with the date.

## When to use

Before implementing or updating any web UI, CSS layout/animation, or client-side JS logic (modals/dialogs/popovers, tables, forms, dark mode, container queries, view transitions, scroll-driven animations, accessibility, CWV/performance, image optimization, sanitization, passkeys, web components, dates/timezones), search the guidance FIRST instead of writing from training memory — web APIs evolve and training weights contain obsolete patterns.

Do NOT trigger for backend (SQL, ORMs, API routes), infra/scripts (CI/CD, Docker, Git), or trivial tooling/copy edits.

## Workflow

1. **Search** — one focused query per capability: 2–5 word, action-oriented English (`<verb> + <UI/platform object>`), no framework or product names. Split multi-feature tasks into separate searches. Name the implied UI primitive (e.g. "confirmation modal dialog", not "confirm destructive action"). If results are empty/weak, rephrase once with the concrete component noun before proceeding without a guide.
2. **Retrieve** — fetch the matching specific guide(s) plus any broader discipline guide that applies (`html`, `css`, `js`, `forms`, `accessibility`, `color`, `performance`, `security`). If retrieve saves large output to a temp file, read that file in full.
3. **Verify & disclose** — cross-check the implementation against the retrieved guide (patterns + fallbacks) before concluding. When a guide shaped the code, weave ONE brief line into the delivery summary naming Modern Web Guidance and the non-obvious choice it caused.

## Browser support rule

Guides assume Baseline Widely Available features are safe without fallbacks. For features not Baseline widely available, follow the guide's fallback recommendations unless Mehdi has set a custom browser policy for the project.

## Restrictions in this environment

- `legacy-scan` runs ONLY on an explicit broad-modernization request from Mehdi — never as part of a feature fix or audit of a specific component.
- Allowlist, if ever needed, is exactly `npx -y modern-web-guidance@1.0.4 *` — never bare `npx *`.
- The CLI is a self-contained npm package (no dependencies); search/retrieve run locally against its bundled index. The only network step is the initial npx fetch of the pinned package from the npm registry.
- This skill complements `frontend-design` (visual direction) and the section-F design-inspiration protocol; it governs platform correctness, not aesthetics.
