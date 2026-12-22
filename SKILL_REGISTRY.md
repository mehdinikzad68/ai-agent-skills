# SKILL_REGISTRY.md — VISION TIER-1 SKILL ROUTER

> **System Instruction for Vision:** This file represents your **Tier-1 Preload Skill Metadata** (<1,536 chars per entry). On every user turn, match the user's intent (or mobile slash command) against this registry. Load and enforce ONLY the matching skill(s) for the current task to preserve context window focus.
>
> **Muse note (added 2026-11-09):** In this environment the skills live in `~/workspace/custom-skills/<name>/`, each as a frontmatter-free `SKILL.md` beside a `skill.yaml`. Actual discovery runs through the `skill.yaml` descriptions and `muse.skill_search`; this registry is the human-readable routing table and trigger reference.

---

## 1. `governed-vibe-coding` — v2 (2026-11-21)
- **File Path:** `~/workspace/custom-skills/governed-vibe-coding/SKILL.md` (+ `references/principles.md`, `references/vibe-coding.md`, `references/clean-code-ai.md` loaded on demand; `templates/AGENTS.md`, `templates/prompt-7-part.md`, `templates/review-checklist.md`)
- **Mobile Micro-Triggers:** `/explore`, `/learn`, `/plan`, `/build`, `/debug`, `/review`
- **When to Use (Positive Triggers):** Use whenever designing software architecture, writing or refactoring code (Python, Rust, JS/Node, Shell), building AI agents/RAG/MCP pipelines, debugging errors, or reviewing repositories. v2 enforces the mandatory cycle Context → 7-part Spec → Plan gate → TDD RED-GREEN → Refactor under test → Review → small Commit, the Willison Rule, red lines (auth/payments/migrations/security), and dependency verification against slopsquatting.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for pure academic literature reading, casual brainstorming, or simple non-technical questions.

---

## 1b. `senior-mobile-dev` — v1.1 (2026-12-18; v1 2026-11-21)
- **File Path:** `~/workspace/custom-skills/senior-mobile-dev/SKILL.md` (+ `references/platform-kotlin.md`, `references/architecture-data.md`, `references/compose-ui.md`, `references/quality-performance.md`, `references/security-release.md`, `references/community-forums.md`, `references/youtube-learning.md`, `references/android-build-release.md`, `references/android-background-lifecycle.md`, `references/android-camera.md`, `references/android-permissions-ipc.md`, `references/android-ondevice-ai.md`, `references/android-testing-detail.md` loaded on demand; `templates/pre-release-checklist.md`, `templates/permission-audit.md`, `templates/performance-audit.md`)
- **Layering:** Domain layer ON TOP of `governed-vibe-coding` — the governed cycle governs process; this skill governs mobile correctness. Load both for Android/mobile build work. The v1.1 references are domain detail only and change no governance rule.
- **Mobile Micro-Triggers:** `/mobile`, `/android`
- **When to Use (Positive Triggers):** Use whenever designing, building, debugging, reviewing or releasing Android apps (Kotlin, Jetpack Compose): architecture, coroutines/Flow, Room/offline-first, Compose performance, mobile testing, Android vitals budgets, permissions/Play policy, secure storage, release engineering, OEM battery behaviour, native-vs-Flutter/KMP decisions, AI features on mobile. v1.1 adds: AGP migration and R8 auditing; Perfetto diagnosis and evidence-based ANR auditing; background execution and process survival; sensors and Health Connect; the CameraX layer; permission and IPC auditing; Navigation 3 (future only); unit testing with Turbine.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for web/desktop/backend-only work or general coding with no mobile surface (that is `governed-vibe-coding` alone). Cast, offline full LLM and local RAG are NOT in this version (rejected in the 2026-12-18 deep review).
- **Merged sources (2026-12-18):** Google `android/skills` `8e780adf` (2026-12-17); vennamprasad `86c8fd3c` (2026-12-10); lennonpetrick `6888dbea` (2026-12-17); new-silvermoon `82900eac` (2026-07-27). Review files: `~/workspace/your_files/android-skills-deep-review-2026-12-18/`.
- **Conflicts resolved in v1.1:** one-shot events modelled as state (no SharedFlow event buses); `@Immutable`/`ImmutableList` defaults removed (measure first); domain layer stays optional; fakes first; Python only for `r8-analyzer` scripts; expedited WorkManager is not a substitute for a foreground service.
- **Rollback:** delete the six new `references/android-*.md` files and restore `SKILL.md` and `SKILL_REGISTRY.md` from `.bak-20261218`.

---

## 2. `scientific-ml-audit`
- **File Path:** `~/workspace/custom-skills/scientific-ml-audit/SKILL.md`
- **Mobile Micro-Triggers:** `/audit`, `/ml`
- **When to Use (Positive Triggers):** Use whenever working on Machine Learning, Deep Learning, Computer Vision, Spectroscopy (Raman, NIR, FTIR, hyperspectral), or Biological datasets. Mandatory whenever splitting datasets (`train/val/test`), preprocessing signals, selecting evaluation metrics, or interpreting experimental results.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for standard web development, DevOps scripting, or non-scientific automation.

---

## 3. `remote-devops-docker`
- **File Path:** `~/workspace/custom-skills/remote-devops-docker/SKILL.md`
- **Mobile Micro-Triggers:** `/docker`, `/ssh`, `/ops`, `/web`
- **When to Use (Positive Triggers):** Use whenever accessing the user's laptop remotely via Tailscale, executing shell commands in WSL2, inspecting or managing Docker Desktop containers/volumes/compose files, or inspecting the Website Management Dashboard.
- **When NOT to Use (Negative Triggers):** Do NOT trigger when writing isolated offline algorithms or conducting theoretical research.

---

## 4. `deep-research-academic`
- **File Path:** `~/workspace/custom-skills/deep-research-academic/SKILL.md`
- **Mobile Micro-Triggers:** `/research`, `/paper`, `/proposal`
- **When to Use (Positive Triggers):** Use whenever searching scientific literature, synthesizing recent technical developments, writing academic papers, drafting research proposals, or conducting technical/scientific feasibility studies.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for routine local debugging or container maintenance.
---

> **Muse note (added 2026-11-09, second batch):** Entries 5–22 were installed the same day from the laptop folder `D:\DEV-Studio\AI\AI Agent-KNowlege\My assistants-artimis\Artemis skills`. The laptop registry only contained the four Tier-1 entries above, so the triggers below are taken from each skill's own frontmatter/body.

---

## 5. `ast-grep`
- **File Path:** `~/workspace/custom-skills/ast-grep/SKILL.md`
- **Mobile Micro-Triggers:** `/ast-grep`
- **When to Use (Positive Triggers):** Structural, syntax-aware code search and codemod-style rewrites across a codebase instead of plain text grep.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for simple literal text searches a plain grep handles.

---

## 6. `brownfield-retrospective`
- **File Path:** `~/workspace/custom-skills/brownfield-retrospective/SKILL.md`
- **Mobile Micro-Triggers:** `/retro`
- **When to Use (Positive Triggers):** Auditing an existing/inherited project slice retroactively: current-state audit, decision reconstruction, four-axis gap register (thinking, coding practice, missing features, technology selection).
- **When NOT to Use (Negative Triggers):** Do NOT trigger for greenfield projects with no existing code to audit.

---

## 7. `citation-management`
- **File Path:** `~/workspace/custom-skills/citation-management/SKILL.md`
- **Mobile Micro-Triggers:** `/cite`, `/bibtex`
- **When to Use (Positive Triggers):** Finding papers on OpenAlex/PubMed/Google Scholar, extracting and validating citation metadata, converting DOIs to BibTeX, ensuring reference accuracy in scientific writing.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for general literature synthesis or paper summaries (that is `deep-research-academic`).

---

## 8. `code-wiki`
- **File Path:** `~/workspace/custom-skills/code-wiki/SKILL.md`
- **Mobile Micro-Triggers:** `/wiki`
- **When to Use (Positive Triggers):** Generating wiki documentation and Mermaid diagrams for a codebase (architecture, modules, getting started).
- **When NOT to Use (Negative Triggers):** Do NOT trigger for writing or refactoring the code itself.

---

## 9. `database-migrations`
- **File Path:** `~/workspace/custom-skills/database-migrations/SKILL.md`
- **Mobile Micro-Triggers:** `/migrate`
- **When to Use (Positive Triggers):** Writing schema or data migrations, adding a column/index to a large table, expand-contract zero-downtime renames, batched backfills, rollback planning (PostgreSQL, Prisma, Drizzle, Kysely, Django, golang-migrate).
- **When NOT to Use (Negative Triggers):** Do NOT trigger for routine queries or ORM usage with no schema change.

---

## 10. `design-system`
- **File Path:** `~/workspace/custom-skills/design-system/SKILL.md`
- **Mobile Micro-Triggers:** `/design-system`
- **When to Use (Positive Triggers):** Generating a design system from an existing codebase or auditing one for visual consistency: token extraction into design-tokens.json/CSS variables, DESIGN.md rationale, 10-dimension UI scoring, AI-slop flagging.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for building a single styled page (that is `frontend-design` / `popular-web-designs`).

---

## 11. `frontend-design`
- **File Path:** `~/workspace/custom-skills/frontend-design/SKILL.md`
- **Mobile Micro-Triggers:** `/ui`
- **When to Use (Positive Triggers):** Building new UI or reshaping an existing one with distinctive, intentional visual design: aesthetic direction and typography that do not read as templated defaults.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for backend/logic work with no visual surface.

---

## 11b. `modern-web-guidance` — TRIAL (2026-12-10)
- **File Path:** `~/workspace/custom-skills/modern-web-guidance/SKILL.md`
- **Mobile Micro-Triggers:** `/web`
- **When to Use (Positive Triggers):** Before implementing or updating HTML/CSS or client-side JS (dialogs, forms, tables, dark mode, container queries, view transitions, accessibility, CWV, sanitization, passkeys, web components): search the pinned Modern Web Guidance CLI (v1.0.4, never `@latest`) for current platform guidance instead of relying on training memory. Trial scope: one web project first (Hami Darman), then promote or remove on evidence.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for backend, infra, CI/CD, Docker, Git or trivial edits. `legacy-scan` only on Mehdi's explicit modernization request.

---

## 12. `inherit-legacy-style`
- **File Path:** `~/workspace/custom-skills/inherit-legacy-style/SKILL.md`
- **Mobile Micro-Triggers:** `/inherit-legacy-style`
- **When to Use (Positive Triggers):** Onboarding an AI agent onto a hand-written legacy codebase; preventing AI style drift by scanning implicit conventions and writing an enforceable `.ai-style-rules.md` (Golden Files, naming rules, DONTs).
- **When NOT to Use (Negative Triggers):** Do NOT trigger for greenfield projects or for judging syntax/tech-stack quality (meta-architecture only).

---

## 13. `peer-review`
- **File Path:** `~/workspace/custom-skills/peer-review/SKILL.md`
- **Mobile Micro-Triggers:** `/peer-review`
- **When to Use (Positive Triggers):** Preparing evidence-bounded peer-review drafts and structured assessments of scientific manuscripts, protocols, preprints, or research proposals; reporting-guideline selection; claim–evidence, methods, statistics, reproducibility, ethics, and citation critique; revision-response planning.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for writing the manuscript itself (that is `deep-research-academic` / `supervisor-aligned-scientific-writing`).

---

## 14. `popular-web-designs`
- **File Path:** `~/workspace/custom-skills/popular-web-designs/SKILL.md`
- **Mobile Micro-Triggers:** "build a page that looks like", "make it look like stripe", "design like linear", "vercel style", "create a UI", "web design", "landing page", "dashboard design", "website styled like"
- **When to Use (Positive Triggers):** Building a page, landing page, dashboard, or UI styled after one of 54 real design systems (Stripe, Linear, Vercel, ...) as HTML/CSS.
- **When NOT to Use (Negative Triggers):** Do NOT trigger when no reference product/design language is named or implied.

---

## 15. `requesting-code-review`
- **File Path:** `~/workspace/custom-skills/requesting-code-review/SKILL.md`
- **Mobile Micro-Triggers:** `/request-review`
- **When to Use (Positive Triggers):** Pre-commit verification of pending changes: security scan, quality gates, auto-fix before committing.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for deep architectural review of a whole repository (that is `governed-vibe-coding` Review mode).

---

## 16. `security-audit`
- **File Path:** `~/workspace/custom-skills/security-audit/SKILL.md`
- **Mobile Micro-Triggers:** `/security`
- **When to Use (Positive Triggers):** Security questions, focused vulnerability reviews, security audits, or pen tests of codebases, APIs, services, CLI tools, libraries, and daemons.
- **When NOT to Use (Negative Triggers):** Run the complete audit workflow ONLY for explicit codebase audit / pen-test requests or requested report artifacts — not for casual security questions.

---

## 17. `simplify-code`
- **File Path:** `~/workspace/custom-skills/simplify-code/SKILL.md`
- **Mobile Micro-Triggers:** `/simplify`
- **When to Use (Positive Triggers):** Simplifying and cleaning up recent code changes with a parallel 4-agent review for reuse, quality, and efficiency.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for behavior-changing refactors or new features.

---

## 18. `subagent-driven-development`
- **File Path:** `~/workspace/custom-skills/subagent-driven-development/SKILL.md`
- **Mobile Micro-Triggers:** `/delegate`
- **When to Use (Positive Triggers):** Executing an existing implementation plan through subagents with two-stage review (spec compliance, then code quality).
- **When NOT to Use (Negative Triggers):** Do NOT trigger when there is no written plan yet (that is `writing-plans`).

---

## 19. `supervisor-aligned-scientific-writing`
- **File Path:** `~/workspace/custom-skills/supervisor-aligned-scientific-writing/SKILL.md`
- **Mobile Micro-Triggers:** `/supervisor-writing`
- **When to Use (Positive Triggers):** Drafting, revising, or reviewing scientific manuscripts or Persian research proposals in a supervisor-aligned academic style, with evidence discipline, calibrated claims, and originality.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for non-academic or marketing writing.

---

## 20. `systematic-debugging`
- **File Path:** `~/workspace/custom-skills/systematic-debugging/SKILL.md`
- **Mobile Micro-Triggers:** `/root-cause`
- **When to Use (Positive Triggers):** Debugging a bug, test failure, or unexpected behavior with a 4-phase root-cause process — understand before fixing.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for known-cause one-line fixes.

---

## 21. `tdd-workflow`
- **File Path:** `~/workspace/custom-skills/tdd-workflow/SKILL.md`
- **Mobile Micro-Triggers:** `/tdd`
- **When to Use (Positive Triggers):** Writing a new feature, fixing a bug, or refactoring test-first: failing test, watch it fail, minimal implementation to green, refactor, 80%+ coverage across unit/integration/E2E.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for throwaway prototypes or config-only changes.

---

## 22. `writing-plans`
- **File Path:** `~/workspace/custom-skills/writing-plans/SKILL.md`
- **Mobile Micro-Triggers:** `/write-plan`
- **When to Use (Positive Triggers):** Turning a spec or requirements for a multi-step task into a written implementation plan, before touching code.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for single-step tasks or when a plan already exists and execution should start (that is `subagent-driven-development`).

---

## 23. `project-scaffolding` — v1 (2026-11-21)
- **File Path:** `~/workspace/custom-skills/project-scaffolding/SKILL.md`
- **Mobile Micro-Triggers:** `/scaffold`, `/new-project`
- **When to Use (Positive Triggers):** Starting a new project/repo, structuring or auditing a codebase layout, setting up AGENTS.md/README quickstart/docs-adr, pre-commit and CI guardrails.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for work inside an already-structured repo with no layout change, or to reorganise a working tree wholesale without the owner's explicit approval.

---

## 24. `adr` — v1 (2026-11-21)
- **File Path:** `~/workspace/custom-skills/adr/SKILL.md`
- **Mobile Micro-Triggers:** `/adr`
- **When to Use (Positive Triggers):** Making or reversing an architecture, technology, provider, data-model, API-contract or security decision; recording a rejected option so it is not re-proposed.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for routine implementation choices inside an accepted pattern.

---

## 25. `observability-standards` — v1 (2026-11-21)
- **File Path:** `~/workspace/custom-skills/observability-standards/SKILL.md`
- **Mobile Micro-Triggers:** `/observability`, `/logging`
- **When to Use (Positive Triggers):** Designing or reviewing logging, event streams, audit trails, decision records, cost ledgers, dashboards or failure taxonomies in any service or agent system.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for one-off scripts with no operational life.

---

## 26. `graphify` — v1 (2026-11-29, from Perplexity Pro / Skills-perplexity)
- **File Path:** `~/workspace/custom-skills/graphify/SKILL.md` (+ `references/`, `scripts/`, `upstream/` preserved intact)
- **Mobile Micro-Triggers:** `/graphify`, `/graph`
- **When to Use (Positive Triggers):** Building or exploring source-grounded knowledge graphs from repositories and document collections; architecture maps, cross-file relationships, or questions about an existing Graphify graph.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for ordinary code edits, runtime tracing, or a decorative graph without source evidence. First-use runtime provisioning (`scripts/bootstrap.sh`, pinned dependency fetch) stays gated — do not run it without Mehdi's explicit approval for that run.

---

## 27. `reverse-engineer` — v1 (2026-11-29, from Perplexity Pro / Skills-perplexity)
- **File Path:** `~/workspace/custom-skills/reverse-engineer/SKILL.md` (+ `references/`, `scripts/`, `assets/`, `upstream/` preserved intact)
- **Mobile Micro-Triggers:** `/reverse`, `/rea`
- **When to Use (Positive Triggers):** Reverse-engineering authorized applications, shipped binaries, JavaScript bundles, and browser behavior using upstream REA (pinned 6.5.0) for feature recovery, interoperability, or building a tested reconstruction.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for ordinary source-repository analysis or screenshot-only styling, or for any target Mehdi is not authorized to analyze. Provisioning (`scripts/provision.sh`) stays gated — do not run it without Mehdi's explicit approval for that run.

---

## 28. `php2shell-exposure-check` — v1 (2026-11-29, from Perplexity Pro / Skills-perplexity)
- **File Path:** `~/workspace/custom-skills/php2shell-exposure-check/SKILL.md` (+ `references/`, `scripts/`, `templates/` preserved intact)
- **Mobile Micro-Triggers:** `/php2shell`
- **When to Use (Positive Triggers):** Assessing PHP2Shell exposure (CVE-2026-109618 and CVE-2026-109619) across authorized domains, subdomains, live deployments, and GitHub repositories — e.g. Biocentiran / Nosegal PHP sites. Bundled advisory baseline is dated 2026-10-21 and must be refreshed at use time.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for exploitation, internet-wide scanning, or a general PHP code audit (that is `security-audit` / `wp-performance-review`).

---

## 29. `journal-referee-review` — v1 (2026-11-29, from GitHub Aperivue/medsci-skills, MIT)
- **File Path:** `~/workspace/custom-skills/journal-referee-review/SKILL.md` (+ `references/`, `scripts/`, `tests/`, `skill.yml` preserved intact)
- **Mobile Micro-Triggers:** `/referee`, `/journal-review`
- **When to Use (Positive Triggers):** Real invited refereeing of someone else's manuscript for a journal (incl. Elsevier / Q1–Q4 titles): journal AI-permission/confidentiality gate + COI check before any manuscript enters an AI tool, PDF hidden-text/prompt-injection scan, structured review in the journal's own format, R1/R2 handling against the prior review and author response.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for your own manuscript (that is `peer-review` / self-review) — this skill COEXISTS with and does not replace the installed `peer-review` skill. Its bundled Python scripts are UN-AUDITED and were NOT run at install; running them (incl. the PyMuPDF-backed `scan_pdf_layers.py`) stays gated on Mehdi's explicit approval for that run.

---

## 30. `english_conversation_tutor` — v1 (2026-12-01, from Mehdi's own prompt)
- **File Path:** `~/workspace/custom-skills/english_conversation_tutor/SKILL.md`
- **Mobile Micro-Triggers:** `/english`, `/conversation`
- **When to Use (Positive Triggers):** Mehdi asks for English conversation or speaking practice, or help learning to converse in English. A2 level, Conversation Mode by default, Coach Mode on request, slow clear speech, one question per turn, correction only on "Give me feedback", Persian only as a brief fallback inside the session.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for English drafting, translation or editing of documents, emails or academic papers (those stay in the normal language rules), or for casual chat that is not a practice session.

---

## 31. `prompt-architect-auditor` — v1 (2026-12-04, from Prompt-Library Archive: Prompt-Engineer-Reviwer + Super Prompt Auditor v7.1)
- **File Path:** `~/workspace/custom-skills/prompt-architect-auditor/SKILL.md` (+ `references/scoring-rubric.md`; `templates/research-notes.md`, `templates/test-cases.md`, `templates/final-archive.md`)
- **Mobile Micro-Triggers:** `/prompt`, `/audit-prompt`
- **When to Use (Positive Triggers):** Designing a new system prompt / Gem / Space / agent instruction set, or auditing, scoring, red-teaming and repairing an existing prompt. Starts with automatic domain + risk-class + surface detection (Mehdi's My-idea design), runs Architect mode (Research → Design → 7 test cases → Archive) or Auditor mode (scope declaration, 9-dimension weighted rubric, severity-classed defects). Verdict thresholds recalibrated on install: 90+ production, 80–89 usable, 65–79 draft, <65 rebuild — the source's 98–100 demand is NOT used.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for code review (that is `requesting-code-review` / `governed-vibe-coding`) or manuscript review (that is `peer-review`).

---

## 32. `liferay-713-nigeb` — v2 (2026-12-13, dual-version: 7.1.3 CE GA4 + 7.4.3.132 GA132; v1 2026-12-04 from Prompt-Library Archive: Web-Developer/LifeRay Website Developer)
- **File Path:** `~/workspace/custom-skills/liferay-713-nigeb/SKILL.md` (+ 26 `references/` files: A–H maps, appendices A–E, Level 1 UI docs, Level 2 server docs, faculty ADT/DDM, NIGEB taxonomy, anti-hallucination rules, I-LIFERAY-743-DELTA.md)
- **Mobile Micro-Triggers:** `/liferay`
- **When to Use (Positive Triggers):** Any work on the NIGEB website in Liferay 7.1.3 CE GA4 (archived stack) or 7.4.3.132 GA132 (live portal): admin/site paths, widgets/portlets, APIs, DDM structures, Faculty profiles/ADT, SPA standards, roles/permissions, LDAP/SSO, deployment, Gogo/OSGi debugging, known issues. KB validation is mandatory before stating a Liferay fact: first establish which version (live portal = 7.4.3), then discrepancies/anti-hallucination files, then the delta file for version differences, then the relevant map, and the source file is named. Every version-sensitive claim carries its version tag ([7.1.3], [7.4.3], [both]).
- **When NOT to Use (Negative Triggers):** Do NOT trigger for DXP or other Liferay versions, other CMSs, or general web development with no Liferay surface. Dual-version: add a delta file for a new version, never stretch an existing version's claims.

---

## 33. `weak-model-orchestration` — v1 (2026-12-04, from Prompt-Library Archive: The Prompt Repository)
- **File Path:** `~/workspace/custom-skills/weak-model-orchestration/SKILL.md` (+ `templates/session-files.md`)
- **Mobile Micro-Triggers:** `/weak-model`
- **When to Use (Positive Triggers):** Setting up or running a project with a weak/fast model (e.g. Cursor-class) or a mixed AI team: session-file system (AGENTS/CONTEXT/TASKS/plan/progress/DECISIONS), 1-file scope gate, systematic Human-in-the-Loop stop points, damage-control recovery, error-pattern library.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for single-step coding tasks or strong-model engineering discipline alone (that is `governed-vibe-coding`); load both when a governed project is executed by a weak model.

---

## 34. `research-article-translator-fa` — v1 (2026-12-04, from Prompt-Library Archive: Translator, Prompt v5)
- **File Path:** `~/workspace/custom-skills/research-article-translator-fa/SKILL.md`
- **Mobile Micro-Triggers:** `/translate-paper`
- **When to Use (Positive Triggers):** Translating an English scientific article/PDF into academic Persian WITH structured research analysis (concept summary, biosynthetic pathways, genes/enzymes, figure interpretation, mini peer review, research gaps, ideas, glossary), specialised for plant molecular & cellular biology / metabolite biosynthesis. Two phases are never merged; long papers are chunked with nothing dropped.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for blog translation (`blog-translate`), general document translation (system `translation`), or writing a new paper.

---

## 35. `manuscript-terminology-lock` — v1 (2026-12-04, from Prompt-Library Archive: Academic/Humanizer-Article SpectraMiner package)
- **File Path:** `~/workspace/custom-skills/manuscript-terminology-lock/SKILL.md` (+ `references/spectraminer-tlf.md`, `references/ai-disclosure.md`)
- **Mobile Micro-Triggers:** `/humanize-paper`, `/tlf`
- **When to Use (Positive Triggers):** Humanizing/polishing Mehdi's own scientific manuscript section by section under a Terminology Lock File: locked terms and byte-exact metrics, section voice rules (Abstract rhythm, Methods passive 50–60%, Results long sentences, Intro/Discussion 70–80% active), post-rewrite lock verification, and journal AI-use disclosure. Ships with the SpectraMiner TLF as reference instance.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for general prose (`humanizer`), drafting a manuscript from scratch (`scientific-writing`), or refereeing someone else's manuscript (`peer-review` / `journal-referee-review`).

---

---

## 36. `nobitex-trading-platform` — v1 (2026-12-04, distilled from the platform's own briefs, the 2026-12-04 Nobitex verification phase and the pre-Phase-6 evaluation; ordered by Mehdi after the Prompt-Library skill installs)
- **File Path:** `~/workspace/custom-skills/nobitex-trading-platform/SKILL.md` (+ `references/nobitex-verified-facts.md`, `references/go-nogo-checklist.md`)
- **Mobile Micro-Triggers:** `/trade`
- **When to Use (Positive Triggers):** Any build, review or evaluation work on Mehdi's Nobitex AI trading platform: recorder, paper engine, strategy/passport, risk gate, supervisor, execution adapter; strategy or backtest evaluation; Nobitex margin/API facts for this platform. Carries the four architecture laws, the passport protocol (walk-forward, single holdout, pre-registered grid, neighbor stability, thresholds), the §9 gate profile, data-integrity rules, verified Nobitex facts (liquidation 1.1/1.03, mark price, no reduceOnly, Iran-IP, Ed25519 keys) with the trading fee explicitly UNSETTLED, the 9-blocker Go/No-Go checklist (verdict NO-GO at 2026-12-04), and the archive failure-pattern red flags.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for general crypto questions, other exchanges, or financial advice. Never authorises live trading by itself: live orders need the checklist closed plus Mehdi's explicit order. Mehdi reads/enters testnet SMS codes himself — never read his SMS.

---

## 37. `docker-standards` — v1 (2026-12-09, from Mehdi's reviewed DevOps batch)
- **File Path:** `~/workspace/custom-skills/docker-standards/SKILL.md`
- **Mobile Micro-Triggers:** `/docker-standards`
- **When to Use (Positive Triggers):** Writing, editing, reviewing, or debugging any `Dockerfile`, `docker-compose.yml`, container image, or container resource/security issue.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for remote laptop/Tailscale/WSL session operations with no Dockerfile/Compose/image work (that is `remote-devops-docker`).

---

## 38. `linux-wsl-troubleshooting` — v1 (2026-12-09, from Mehdi's reviewed DevOps batch)
- **File Path:** `~/workspace/custom-skills/linux-wsl-troubleshooting/SKILL.md`
- **Mobile Micro-Triggers:** `/linux-wsl`, `/troubleshoot`
- **When to Use (Positive Triggers):** Diagnosing slowdowns, service crashes, port/DNS/network/Tailscale issues, disk/RAM saturation, or `systemd`/`tmux`/WSL errors on Linux hosts or the Windows/WSL laptop.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for routine remote command execution with no fault to diagnose (that is `remote-devops-docker`), or for an active live outage (that is `incident-and-rollback` first).

---

## 39. `ci-cd-github-actions` — v1 (2026-12-09, from Mehdi's reviewed DevOps batch)
- **File Path:** `~/workspace/custom-skills/ci-cd-github-actions/SKILL.md`
- **Mobile Micro-Triggers:** `/ci-cd`, `/actions`
- **When to Use (Positive Triggers):** Creating, reviewing, or fixing GitHub Actions workflows, build/test pipelines, or automated release/publish flows.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for local-only builds/tests with no pipeline or release surface, or for a manual `gh` release with no workflow involved.

---

## 40. `incident-and-rollback` — v1 (2026-12-09, from Mehdi's reviewed DevOps batch)
- **File Path:** `~/workspace/custom-skills/incident-and-rollback/SKILL.md`
- **Mobile Micro-Triggers:** `/incident`
- **When to Use (Positive Triggers):** Active service outage, broken production/live deployment, severe crash loop, suspected data/config corruption, or `/incident`.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for ordinary bugs or slowdowns with no live-service impact (that is `systematic-debugging` / `linux-wsl-troubleshooting`).

---

## 41. `branding` — v1 TRIAL (2026-12-10, adapted from cofoundy/brand-skills MIT after deep review; design approved by Mehdi, all three phases built)
- **File Path:** `~/workspace/custom-skills/branding/SKILL.md` (+ `skill.yaml`, `references/`, `scripts/`, `tests/`, `LICENSE`, `NOTICE`)
- **Mobile Micro-Triggers:** `/branding`
- **When to Use (Positive Triggers):** برندسازی، نام برند، انتخاب نام، هویت برند، بررسی نام برند، brand naming/identity/guidelines — Persian/English naming with transliteration, Iran/global conflict screening (Iranian trademark via Mehdi's Edge device browser, WIPO), domains `.ir`/`.com` and common TLDs, handles, bilingual identity/voice, brand package.
- **When NOT to Use (Negative Triggers):** Editorial/blog brand context (`blog-brand`), UI design systems (`design-system`), single ad copy (`copywriting`), content strategy (`content-strategy`), Instagram profile (`ig-profile`). Never registers domains/trademarks or publishes without Mehdi's explicit order; screening verdicts are three-state with evidence, never a registrability guarantee. Trial: promote or remove after evaluating Hami Darman candidate names.

---

## 42. `skillspector` — tool v2.13.9 (2026-12-10, NVIDIA/SkillSpector Apache-2.0, reviewed in AI-news session, installed at Mehdi's order with constraints)
- **Install:** venv `~/.local/share/skillspector-venv`, binary `~/.local/bin/skillspector`, pinned commit `5982766`
- **Mobile Micro-Triggers:** `/skillspector`, `/scan-skill`
- **When to Use (Positive Triggers):** First automated step of every new-skill review before install: `skillspector scan <path-or-repo> --no-llm`. Static-only mode is mandatory in Mehdi's workflow (LLM mode sends file contents to a provider; SC4 sends dependency names to OSV.dev). Read the flagged lines, never trust the 0-100 score alone; false alarms are expected, non-English content may be missed.
- **When NOT to Use (Negative Triggers):** Not a substitute for the manual three-look review; not a sandbox for an installed skill; never run with LLM analysis on Mehdi's private skills without his explicit order.

---

## 43. `codeburn` — tool v0.9.28 (2026-12-10, getagentseal/codeburn MIT, reviewed in AI-news session, installed at Mehdi's order with constraints)
- **Install:** npm global CLI only (`codeburn@0.9.28` pinned). Desktop app / Windows tray / menu-bar NOT installed (anonymous telemetry on by default there; CLI sends nothing).
- **Mobile Micro-Triggers:** `/codeburn`, `/token-cost`
- **When to Use (Positive Triggers):** Token/cost breakdown of coding-agent sessions by tool, model, project, task; `codeburn optimize` (read-only listing) to find unused MCP servers/skills eating context. Reference pattern for Agent OS harness-tax measurement. Dollar figures are list-price based — for Mehdi's OmniRoute/free-tier usage, tokens and cache hit are the real metrics.
- **When NOT to Use (Negative Triggers):** Never run `codeburn optimize --apply` or `codeburn guard install` (both modify Claude Code config/hooks) without a separate review and Mehdi's explicit approval for the exact change.

---

## 44. `devops-architecture-decisions` — v1 (2026-12-11, Mehdi-ordered future-proof DevOps batch, decision layer)
- **File Path:** `~/workspace/custom-skills/devops-architecture-decisions/SKILL.md`
- **Mobile Micro-Triggers:** `/devops-decision`, `/architecture-decision`
- **When to Use (Positive Triggers):** Deciding deployment/platform architecture for current or future projects: monolith vs microservices, Compose vs Kubernetes, self-hosted vs managed, adoption triggers, exit cost.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for routine implementation inside an already-decided architecture.

---

## 45. `cloud-platform-finops` — v1 (2026-12-11, future-proof DevOps batch)
- **File Path:** `~/workspace/custom-skills/cloud-platform-finops/SKILL.md`
- **Mobile Micro-Triggers:** `/finops`, `/hosting`
- **When to Use (Positive Triggers):** Choosing VPS/cloud/managed/serverless/self-hosted, provider-verified pricing, total cost, billing guardrails, exit plan.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for pricing Mehdi's own services to clients.

---

## 46. `postgresql-ops-backup-restore` — v1 (2026-12-11, future-proof DevOps batch)
- **File Path:** `~/workspace/custom-skills/postgresql-ops-backup-restore/SKILL.md`
- **Mobile Micro-Triggers:** `/postgres`, `/pg-backup`
- **When to Use (Positive Triggers):** PostgreSQL operations, roles, backup by RPO, restore verification, PITR, upgrades, tuning.
- **When NOT to Use (Negative Triggers):** Schema/data migration design is `database-migrations`.

---

## 47. `nginx-reverse-proxy-tls` — v1 (2026-12-11, future-proof DevOps batch)
- **File Path:** `~/workspace/custom-skills/nginx-reverse-proxy-tls/SKILL.md`
- **Mobile Micro-Triggers:** `/nginx`, `/reverse-proxy`
- **When to Use (Positive Triggers):** Reverse proxy and TLS termination, certificates, security headers, rate limiting, safe reload.
- **When NOT to Use (Negative Triggers):** Application routing code inside the app itself.

---

## 48. `server-hardening` — v1 (2026-12-11, future-proof DevOps batch)
- **File Path:** `~/workspace/custom-skills/server-hardening/SKILL.md`
- **Mobile Micro-Triggers:** `/harden`, `/server-security`
- **When to Use (Positive Triggers):** Hardening a Linux server/VPS: SSH, firewall, users, patching, external verification.
- **When NOT to Use (Negative Triggers):** Code-level security review is `security-audit`; fault diagnosis is `linux-wsl-troubleshooting`.

---

## 49. `vulnerability-management` — v1 (2026-12-11, future-proof DevOps batch)
- **File Path:** `~/workspace/custom-skills/vulnerability-management/SKILL.md`
- **Mobile Micro-Triggers:** `/vuln`, `/cve`
- **When to Use (Positive Triggers):** Scanning dependencies/images, CVE triage by exploitation and reachability, SBOM, supply-chain hygiene.
- **When NOT to Use (Negative Triggers):** Penetration testing and code audit are `security-audit`.

---

## 50. `data-services-ops` — v1 (2026-12-11, future-proof DevOps batch)
- **File Path:** `~/workspace/custom-skills/data-services-ops/SKILL.md`
- **Mobile Micro-Triggers:** `/redis`, `/queue`, `/minio`
- **When to Use (Positive Triggers):** Redis/cache, job queues, S3-compatible object storage operation and persistence decisions.
- **When NOT to Use (Negative Triggers):** Primary relational data is `postgresql-ops-backup-restore`.

---

## 51. `kubernetes-helm` — v1 (2026-12-11, future-proof DevOps batch)
- **File Path:** `~/workspace/custom-skills/kubernetes-helm/SKILL.md`
- **Mobile Micro-Triggers:** `/kubernetes`, `/helm`, `/k8s`
- **When to Use (Positive Triggers):** Kubernetes/Helm adoption decision (including not yet), k3s/managed choice, workload baseline, RBAC, rollback.
- **When NOT to Use (Negative Triggers):** Single-server Compose work is `docker-standards`.

---

## 52. `terraform-iac` — v1 (2026-12-11, future-proof DevOps batch)
- **File Path:** `~/workspace/custom-skills/terraform-iac/SKILL.md`
- **Mobile Micro-Triggers:** `/terraform`, `/iac`
- **When to Use (Positive Triggers):** Terraform/OpenTofu adoption, state protection, plan review, provider pinning, apply gates.
- **When NOT to Use (Negative Triggers):** Configuring inside an existing machine is `ansible-configuration`.

---

## 53. `ansible-configuration` — v1 (2026-12-11, future-proof DevOps batch)
- **File Path:** `~/workspace/custom-skills/ansible-configuration/SKILL.md`
- **Mobile Micro-Triggers:** `/ansible`
- **When to Use (Positive Triggers):** Ansible playbooks/roles, idempotence, check-diff, vaulted secrets, rollback.
- **When NOT to Use (Negative Triggers):** Provisioning machines is `terraform-iac`.

---

## 54. `gitops-release-strategy` — v1 (2026-12-11, future-proof DevOps batch)
- **File Path:** `~/workspace/custom-skills/gitops-release-strategy/SKILL.md`
- **Mobile Micro-Triggers:** `/gitops`, `/release-strategy`
- **When to Use (Positive Triggers):** GitOps, rolling/blue-green/canary, feature flags, production readiness and live release verification.
- **When NOT to Use (Negative Triggers):** Pipeline construction is `ci-cd-github-actions`; active outage is `incident-and-rollback`.

---

## 55. `prometheus-grafana-alerting` — v1 (2026-12-11, future-proof DevOps batch)
- **File Path:** `~/workspace/custom-skills/prometheus-grafana-alerting/SKILL.md`
- **Mobile Micro-Triggers:** `/prometheus`, `/grafana`, `/alerting`
- **When to Use (Positive Triggers):** Metrics, dashboards, SLO/error budget, symptom-based alerting that reaches a human.
- **When NOT to Use (Negative Triggers):** Log/trace design is `observability-standards`.

---

## 56. `secrets-management` — v1 (2026-12-11, future-proof DevOps batch)
- **File Path:** `~/workspace/custom-skills/secrets-management/SKILL.md`
- **Mobile Micro-Triggers:** `/secrets`, `/vault`
- **When to Use (Positive Triggers):** Where secrets live (env file/SOPS/Vault/KMS), injection, rotation, revocation, break-glass.
- **When NOT to Use (Negative Triggers):** Never print or store secret values in chat, memory, or skill files.

---

## 57. `backup-disaster-recovery` — v1 (2026-12-11, future-proof DevOps batch)
- **File Path:** `~/workspace/custom-skills/backup-disaster-recovery/SKILL.md`
- **Mobile Micro-Triggers:** `/backup`, `/disaster-recovery`
- **When to Use (Positive Triggers):** RPO/RTO targets, 3-2-1 backups, restore drills, host/provider/account loss.
- **When NOT to Use (Negative Triggers):** PostgreSQL-specific backup mechanics are `postgresql-ops-backup-restore`.

---

## 58. `performance-load-testing` — v1 (2026-12-11, future-proof DevOps batch)
- **File Path:** `~/workspace/custom-skills/performance-load-testing/SKILL.md`
- **Mobile Micro-Triggers:** `/load-test`, `/k6`
- **When to Use (Positive Triggers):** k6 load/stress/spike/soak tests, thresholds tied to SLO, capacity verdicts.
- **When NOT to Use (Negative Triggers):** Functional or browser testing; unauthorised production saturation is prohibited.

---

## 59. `threejs-scene` — v1 (2026-12-13, from Moh4696/open-3d-skills MIT @ abb53d23, reviewed: skillspector 0/100 SAFE, manual review clean)
- **File Path:** `~/workspace/custom-skills/threejs-scene/SKILL.md` (+ `assets/starter/`, `references/`, `agents/openai.yaml`)
- **Mobile Micro-Triggers:** `/3d`, `/threejs`
- **When to Use (Positive Triggers):** Building a real-time 3D website/scene in three.js from code alone (buildings, vehicles, machines, landscapes, product studies), or fixing a flat/plasticky/slow three.js page. Starter scene runs at 60 fps; check with `site-check`, record with `frame-capture`.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for 2D motion/scroll effects (that is `frontend-atlas` / `emil-design-eng`) or for loading a GLB as the whole scene without code-built geometry. Routing: the `threejs-scene` starter is authoritative for code-built scenes (it pins three r169) vs `frontend-atlas` R3F recipes verified against three r186 — version skew, do not mix.

---

## 60. `scroll-film` — v1 (2026-12-13, from Moh4696/open-3d-skills MIT @ abb53d23, reviewed: skillspector 41/100 CAUTION — AE1 parse-limit + ffmpeg subprocess false alarms, manual review clean)
- **File Path:** `~/workspace/custom-skills/scroll-film/SKILL.md` (+ `assets/scroll-film.js`, `scripts/prep.py`, `agents/openai.yaml`)
- **Mobile Micro-Triggers:** `/scroll-film`, `/scroll-video`
- **When to Use (Positive Triggers):** Building scroll-scrubbed film sections (Apple-style scroll video, fly-through, product turn) from AI-generated or rendered clips, chained with start/end frames, pinned holds for text, phone versions.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for GSAP scroll choreography of DOM elements (that is `frontend-atlas` scroll-gsap) or for a plain reveal-on-scroll (CSS scroll-driven animations in `frontend-atlas`).

---

## 61. `motion-assets` — v1 (2026-12-13, from Moh4696/open-3d-skills MIT @ abb53d23, reviewed: skillspector 16/100 SAFE, manual review clean)
- **File Path:** `~/workspace/custom-skills/motion-assets/SKILL.md` (+ `scripts/loop_check.py`, `scripts/paste_back.py`, `agents/openai.yaml`)
- **Mobile Micro-Triggers:** `/motion-assets`, `/ai-assets`
- **When to Use (Positive Triggers):** Planning and generating the AI images/video clips an animated website needs: concept + asset list with exact prompts and costs BEFORE spending, one style across assets, start/end frames, loop fixes, outpaints.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for generating assets without a cost/asset plan first; never spend on generation without the owner's go-ahead for that spend.

---

## 62. `alpha-cutout` — v1 (2026-12-13, from Moh4696/open-3d-skills MIT @ abb53d23, reviewed: skillspector 16/100 SAFE, manual review clean)
- **File Path:** `~/workspace/custom-skills/alpha-cutout/SKILL.md` (+ `assets/alpha-video.js`, `scripts/key.py`, `scripts/plate.py`, `agents/openai.yaml`)
- **Mobile Micro-Triggers:** `/alpha`, `/transparent-video`
- **When to Use (Positive Triggers):** Turning an AI-generated or filmed clip into transparent web-ready animation (stacked-alpha MP4 incl. Safari, VP9 alpha WebM, keyed WebP frames) via chroma-plate keying with per-frame plate measurement.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for a plain video embed with no transparency need, or for removing a background from a single still image.

---

## 63. `cursor-rig` — v1 (2026-12-13, from Moh4696/open-3d-skills MIT @ abb53d23, reviewed: skillspector 16/100 SAFE, manual review clean)
- **File Path:** `~/workspace/custom-skills/cursor-rig/SKILL.md` (+ `assets/rig.js`, `scripts/build_rig.py`, `agents/openai.yaml`)
- **Mobile Micro-Triggers:** `/cursor-rig`, `/mascot`
- **When to Use (Positive Triggers):** A painted/illustrated hero character or mascot whose head follows the visitor's cursor (pose grid on one fixed body, spring-driven canvas player, blinks) — no 3D model or face tracking.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for a real 3D character or face tracking, or for cursor effects that are not a character (that is `frontend-atlas` interactions).

---

## 64. `exploded-view` — v1 (2026-12-13, from Moh4696/open-3d-skills MIT @ abb53d23, reviewed: skillspector 25/100 CAUTION — AE1 parse-limit false alarm, manual review clean)
- **File Path:** `~/workspace/custom-skills/exploded-view/SKILL.md` (+ `assets/explode.js`, `assets/demo/`, `agents/openai.yaml`)
- **Mobile Micro-Triggers:** `/exploded-view`, `/teardown`
- **When to Use (Positive Triggers):** Interactive 3D explainers of how a machine/product works in three.js: staged explode (slider/scroll), x-ray shells, section cut, labels with leader lines, pick parts — on code-built models or loaded GLB files.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for a static cutaway image or a marketing hero without an explainer job.

---

## 65. `render-reel` — v1 (2026-12-13, from Moh4696/open-3d-skills MIT @ abb53d23, reviewed: skillspector 66/100 HIGH — all 5 flags judged false alarms on line-level read: AE1 parse-limit, AR2 false match on "Do not judge a motion reference...", no tool scope, ffmpeg/ffprobe subprocess; manual review clean)
- **File Path:** `~/workspace/custom-skills/render-reel/SKILL.md` (+ `assets/reel.js`, `assets/demo/`, `references/`, `scripts/study_reference.py`, `agents/openai.yaml`)
- **Mobile Micro-Triggers:** `/render-reel`, `/product-reel`
- **When to Use (Positive Triggers):** Short "3D motion in process" product reels in three.js: one code-built or loaded model through render looks (light-box hero, mono studio, finish swaps, wireframe-to-solid), timed beat for beat to a reference reel, recorded frame-exact. Requires three.js r169 (demo loads it from a CDN import map).
- **When NOT to Use (Negative Triggers):** Do NOT trigger for a plain screen recording of a page (that is `frame-capture`) or for a scroll-driven film (that is `scroll-film`).

---

## 66. `site-check` — v1 (2026-12-13, from Moh4696/open-3d-skills MIT @ abb53d23, reviewed: skillspector 7/100 SAFE, manual review clean)
- **File Path:** `~/workspace/custom-skills/site-check/SKILL.md` (+ `scripts/check.py`, `scripts/serve.py`, `agents/openai.yaml`)
- **Mobile Micro-Triggers:** `/site-check`, `/check-3d`
- **When to Use (Positive Triggers):** Verifying a 3D or animated web page in real headless browsers (Chromium + WebKit) before publishing/recording: every view/light/scroll state at desktop/tablet/phone widths, frame time, draw calls, errors, blank canvases, overflow, reduced motion.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for general web-app functional testing with no 3D/animated surface; run only on the owner's explicit check request or before a publish/record step.

---

## 67. `frame-capture` — v1 (2026-12-13, from Moh4696/open-3d-skills MIT @ abb53d23, reviewed: skillspector 22/100 CAUTION — no tool scope + ffmpeg/ffprobe subprocess flags, manual review clean)
- **File Path:** `~/workspace/custom-skills/frame-capture/SKILL.md` (+ `scripts/record.py`, `scripts/compare.py`, `scripts/serve.py`, `agents/openai.yaml`)
- **Mobile Micro-Triggers:** `/frame-capture`, `/record-page`
- **When to Use (Positive Triggers):** Recording any web page to a smooth 60 fps MP4 on a virtual clock (frame-exact), or building a labelled side-by-side/stacked comparison of two recordings — for demos, X/YouTube clips, scroll-throughs.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for a quick lossy screen recording (OS capture is faster); frame-capture is for exact, stutter-free output.

---

## 68. `screenshot-to-code` — v1 (2026-12-13, from OneWave-AI/claude-skills MIT @ 57e9c62b, reviewed: skillspector 10/100 SAFE, manual review clean)
- **File Path:** `~/workspace/custom-skills/screenshot-to-code/SKILL.md` (+ `references/stack-setup.md`, `references/visual-check.md`)
- **Mobile Micro-Triggers:** `/screenshot-to-code`, `/code-this`
- **When to Use (Positive Triggers):** Turning a screenshot, mockup, Figma export, or photo of a UI into working front-end code (React + Tailwind v4 default, or Next.js/Vue/plain HTML/CSS), then rendering the result and comparing it against the image to close visual gaps.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for designing from a written brief with no image (that is `frontend-design` / `impeccable`). Routing: `screenshot-to-code` is the single image-to-code skill — `design-to-code` and `image-to-code` were reviewed and rejected (no render-compare loop; kit dependency).

---

## 69. `frontend-atlas` — v1 (2026-12-13, from flash-hero/GOATED-UI-SKILL MIT @ 8c51536e, reviewed: skillspector 100/100 CRITICAL — all 48 flags judged false alarms on line-level read: 18 AE1 parse-limits on long reference files, 19 RP1 npx commands misread as MCP servers, 4 E1 doc URLs, 4 OH1 static inline scripts, 1 PE3 advice to DELETE .npmrc tokens, 1 LP3 no tool scope, 1 AS3 sibling-skill cross-reference; manual review clean)
- **File Path:** `~/workspace/custom-skills/frontend-atlas/SKILL.md` (+ `references/` 18 files, `scripts/motion-audit.mjs`, `scripts/contact-sheet.mjs`, `scripts/maintenance/`)
- **Mobile Micro-Triggers:** `/atlas`, `/motion`, `/premium`
- **When to Use (Positive Triggers):** Building, styling, animating or redesigning any website, landing page, portfolio or UI component with verified recipes: GSAP ScrollTrigger + Lenis, CSS scroll-driven animations, modern CSS, text effects, hover/cursor/micro-interactions, view/route transitions, WebGL shaders and Three.js/R3F, component recipes, OKLCH color, layout/hero composition.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for deciding WHETHER something should animate or for direction/taste calls (that is `emil-design-eng` / `frontend-design` / `impeccable`). Routing: `emil-design-eng` judges WHETHER/WHY to animate; `frontend-atlas` gives HOW/recipes — they coexist by design. Routing: the `threejs-scene` starter is authoritative for code-built scenes (it pins three r169) vs `frontend-atlas` R3F recipes verified against three r186 — version skew, do not mix.

---

## 70. `emil-design-eng` — v1 (2026-12-13, from emilkowalski/skills MIT @ 8660acef, reviewed: skillspector 0/100 SAFE, manual review clean)
- **File Path:** `~/workspace/custom-skills/emil-design-eng/SKILL.md`
- **Mobile Micro-Triggers:** `/emil`, `/polish`, `/animation-review`
- **When to Use (Positive Triggers):** Building or reviewing a UI component's interactions and polish — press/hover states, popover origin, tooltip timing, transitions vs keyframes, clip-path, drag details — and the animation decision framework (should this animate at all? purpose? easing? duration?) with Before/After/Why review tables.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for copy-pasteable effect recipes (that is `frontend-atlas`) or for full-page art direction (that is `frontend-design` / `impeccable`). Routing: `emil-design-eng` judges WHETHER/WHY to animate; `frontend-atlas` gives HOW/recipes — they coexist by design.

---

## 71. `vision-model-selector` — v1 TRIAL (2026-12-14, clean-room adaptation of the method in korchasa/select-llm-model; no upstream code, script, or file copied or executed)
- **File Path:** `~/workspace/custom-skills/vision-model-selector/SKILL.md` (+ `skill.yaml`, `references/categories-fa.md`, `TESTS.md`)
- **Mobile Micro-Triggers:** `/model`, `/choose-model`, `/which-model`
- **When to Use (Positive Triggers):** Mehdi asks «برای این کار کدام مدل؟» or wants a ranked shortlist of models for a task (coding, reasoning, writing, agentic work, or cheap/fast work): live-fetch benchmark/price/speed evidence via Vision browser tools, normalize to percentiles, rank 3–5 models with per-axis rationale, source citation and fetch timestamp, plus explicit gaps; map the winner to his live OmniRoute tiers (`tier-opus` HAL-2.0, `tier-sonnet` Clarke-1.0, `tier-haiku` Tycho-1.0, `tier-fable`) and verify the top pick with `pinned_model_preflight` before costly work.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for work where the model is already fixed by Mehdi (verify that model with `pinned_model_preflight` instead); do NOT auto-switch any model, seat, or combo — the skill is advisory only, every seat/combo change needs his explicit order. Do NOT use its snapshot or memory as evidence: if no live source answers, stop and report the gaps instead of ranking. Trial: promote or remove after real use and after the Artificial Analysis key decision (AA source is a Gap without the key, held only in the Secure Vault).

---

## 72. `matt-pocock-skills` — v1 (2026-12-19, from mattpocock/skills MIT @ 6634aff, installed on Mehdi's order to install all 12 ByteByteGo skills; reviewed: skillspector 0/100 SAFE for grill-me, 8/100 SAFE for grilling with one EA2 flag judged false positive on line-level read; manual three-look review clean)
- **File Path:** `~/workspace/custom-skills/matt-pocock-skills/SKILL.md` (+ `skill.yaml`, `references/grill-me-guide.md`, `references/grilling-guide.md`, `LICENSE`)
- **Mobile Micro-Triggers:** `/grill-me`, `/grilling`
- **When to Use (Positive Triggers):** Before starting a plan with real scope ambiguity: interview the user through the decision tree (`grilling`) so every decision and its dependents are resolved before code is written; the agent finds facts from the codebase, the user makes the decisions. Only `grill-me` and `grilling` are installed; the rest of the upstream plugin (27 skills) is not installed.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for small, well-specified tasks (a session typically takes 40–45 minutes); do NOT treat the recommended answer as a default — it is a draft for the user to react to. Not a substitute for `governed-vibe-coding` Plan gate or for `court` (adversarial judging).
- **Rollback:** delete `~/workspace/custom-skills/matt-pocock-skills/` and remove this entry.

## 73. `ui-ux-pro-max` — v1 (2026-12-20, from nextlevelbuilder/ui-ux-pro-max-skill MIT @ 8509e35, v2.15.0; installed on Mehdi's explicit order with awareness of the execution-risk warning; reviewed: skillspector v2.13.9 --no-llm 100/100 CRITICAL DO NOT INSTALL with 88 issues, all 88 judged false positive / test-only / by-design on line-level manual review — 0 real findings in the installed scope; manual three-lens review clean)
- **File Path:** `~/workspace/custom-skills/ui-ux-pro-max/SKILL.md` (+ `skill.yaml`, `data/`, `references/quick-reference.md`, `references/pro-rules.md`, `scripts/`, `LICENSE`)
- **Mobile Micro-Triggers:** (none — no slash command upstream; trigger by task wording)
- **When to Use (Positive Triggers):** When the task designs, builds, reviews, or fixes UI — pages, components, design systems, accessibility, interaction, responsive layout, typography, color, charts, or stack-specific UI implementation — over searchable local data (80 styles, 194 palettes, 74 font pairings, 141 UX guidelines, 105 icons, 20 GSAP presets, 25 chart types, 23 stacks). Use `--rtl` for Persian/Arabic right-to-left interfaces. Only the main skill is installed; the other six bundle skills, Premium, the CLI installer, and the maintenance scripts are not installed.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for pure backend logic, API/database design, infrastructure/DevOps, or non-visual scripts. Do NOT use for copy-pasteable effect recipes (that is `frontend-atlas`) or for full-page art direction (that is `frontend-design` / `impeccable`); `emil-design-eng` judges WHETHER/WHY to animate. Do NOT run `--force` without explicit user authorization; do NOT persist a design system without an explicit `--output-dir` at the project root; never present a 0-result search as data.
- **Rollback:** delete `~/workspace/custom-skills/ui-ux-pro-max/` and remove this entry.
---

## 74. `pdf` — v1 (2026-12-20, from Anthropic anthropics/skills document-skills @ c82f95b, Apache 2.0; installed per Mehdi's decision [2]: only pdf and xlsx, docx/pptx NOT installed; reviewed: skillspector v2.13.9 --no-llm 7/100 LOW CAUTION, 1 MEDIUM (no tool scope declared); manual three-lens review clean)
- **File Path:** `~/workspace/custom-skills/document-skills/pdf/SKILL.md` (+ `FORMS.md`, `REFERENCE.md`, `scripts/*.py`, `LICENSE.txt`)
- **Mobile Micro-Triggers:** `/pdf`
- **When to Use (Positive Triggers):** Use whenever the user wants to do anything with PDF files: reading or extracting text/tables, merging/splitting, rotating, watermarking, creating PDFs, filling PDF forms, encrypting/decrypting, extracting images, OCR on scanned PDFs.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for Word documents, spreadsheets, or Google Docs work (those are `xlsx` / document work, not PDF).
- **Rollback:** delete `~/workspace/custom-skills/document-skills/pdf/` and remove this entry.
---

## 75. `xlsx` — v1 (2026-12-20, from Anthropic anthropics/skills document-skills @ c82f95b, Apache 2.0; installed per Mehdi's decision [2]: only pdf and xlsx, docx/pptx NOT installed; reviewed: skillspector v2.13.9 --no-llm 42/100 MEDIUM CAUTION, 6 issues; manual three-lens review: HIGH Env Harvesting flag on os.environ.copy() is a false positive in context; residual risk noted below)
- **File Path:** `~/workspace/custom-skills/document-skills/xlsx/SKILL.md` (+ `scripts/recalc.py`, `scripts/office/`, `LICENSE.txt`)
- **Mobile Micro-Triggers:** `/xlsx`, `/spreadsheet`
- **When to Use (Positive Triggers):** Use any time a spreadsheet file (.xlsx/.xlsm/.xltx/.csv/.tsv) is the primary input or output: open, read, edit, fix, create, convert, clean messy tabular data. The deliverable must be a spreadsheet file.
- **When NOT to Use (Negative Triggers):** Do NOT trigger when the primary deliverable is a Word document, HTML report, standalone Python script, database pipeline, or Google Sheets API integration, even if tabular data is involved. Do NOT use for Word/PowerPoint (docx/pptx were NOT installed: 86/100 and 100/100 CRITICAL DO_NOT_INSTALL).
- **Residual risk:** `scripts/office/soffice.py` compiles a C socket shim (`gcc` → `/tmp/lo_socket_shim.so`, `LD_PRELOAD` into the soffice child only) when AF_UNIX sockets are blocked; the fixed `/tmp` path is reused without a hash check. Run `recalc.py` only on the user's own files.
- **Rollback:** delete `~/workspace/custom-skills/document-skills/xlsx/` and remove this entry.
---

## 76. `karpathy-skills` — v1 (2026-12-20, from multica-ai/andrej-karpathy-skills @ 2c60614, author Jiayuan Zhang (forrestchang), NOT Karpathy himself; installed per Mehdi's decision [3]: text files only; reviewed: skillspector v2.13.9 --no-llm 27/100 MEDIUM CAUTION, 8 MEDIUM flags, all false positives on line review; manual three-lens review clean)
- **File Path:** `~/workspace/custom-skills/karpathy-skills/SKILL.md` (+ `CLAUDE.md`, `EXAMPLES.md`, `skill.yaml`)
- **Mobile Micro-Triggers:** `/karpathy`
- **When to Use (Positive Triggers):** Use when writing, reviewing, or refactoring code to avoid overcomplication, make surgical changes, surface assumptions, and define verifiable success criteria (Think Before Coding, Simplicity First, Surgical Changes, Goal-Driven Execution). Advisory guidance only; it does not run code.
- **When NOT to Use (Negative Triggers):** Do NOT trigger for trivial one-line fixes where the full rigor would slow the work (the skill itself says to use judgment), or as a substitute for project-specific rules.
- **Note:** License MIT claimed in README and SKILL.md frontmatter; no LICENSE file exists in the repo. Upstream skill name is `karpathy-guidelines`; installed here as `karpathy-skills`. Text files only; no .git, hooks, or executables copied.
- **Rollback:** delete `~/workspace/custom-skills/karpathy-skills/` and remove this entry.
---

## 77. `ontology-anything` — v0.1.0 (2026-12-20, from gogoymh/ontology-anything Apache 2.0 @ 7f6eedc, pinned release binary v0.1.0; activated 2026-12-20 on owner's order, v1; instructions fixed 2026-12-20 — absolute skill path removed, it tripped the dispatch hook (hook_blocked:workspace_boundary) — v2; measured scope slices 0–2: offline eats only Python code, sampling 50/50, retrieval graph/code recall@1 0.875)
- **File Path:** `~/workspace/custom-skills/ontology-anything/SKILL.md` (+ `skill.yaml`)
- **When to Use (Positive Triggers):** Use for verified knowledge ingestion with provenance (code and structured data, offline); for building a retrieval index for the brain alongside FTS5 and `memory-vectors.db`; for checking a single fact against its source before it is trusted.
- **When NOT to Use (Negative Triggers):** Do NOT use for live-memory writes (slice 3, owner-gated); do NOT use for prose/media extraction without a model decision (D4 open); do NOT use for docs ingestion offline (graphify's ingestion role); do NOT use for graph storage/querying or starting the server.
- **Activation:** entry 77 added 2026-12-20 on owner's order (TRACE-20261220-04); DB entry activated the same day, v1 released.
- **Rollback:** delete `~/workspace/custom-skills/ontology-anything/` and remove this entry; retire the DB entry via the registry API.
---
