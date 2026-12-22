# Weak-Model Project Orchestration

Mehdi's working method from `The Prompt Repository/`: treat a weak model as a **fast junior colleague** — quick hands, no judgement. The human (or the supervising strong model) owns scope, sequencing and verification; the weak model only executes small, named steps. This skill is the operating system for that arrangement.

Source material, merged on install (2026-12-04): the six Persian method documents in `The Prompt Repository/` (weak-model prompting, project file structure, error management & recovery, Human-in-the-Loop, the end-to-end example, and Mehdi's own work scenario) plus `Management-Project-with-AI/Project-Managment-Essential-files/`.

## The session-file system (project memory)

Every project run this way keeps these files; the weak model reads them instead of relying on chat history:

| File | Holds | Updated |
|---|---|---|
| `AGENTS.md` | Project intro, stack, build/test commands, absolute rules, code style, output pattern | Rarely — only by human decision |
| `docs/CONTEXT.md` | Goal, architecture, naming contracts, key decisions, non-functional requirements, current technical debt | When a decision changes |
| `docs/TASKS.md` | Board: In Progress / Done / Backlog (prioritised) / Blocked / Ideas | Every session |
| `docs/DECISIONS.md` | Dated decision log with reasons | When a decision is taken |
| `docs/ARCHITECTURE.md` | Technical structure | When structure changes |
| `plan.md` | The current feature: goal, files involved, ordered steps, edge cases, final acceptance criteria | Per feature |
| `progress.md` | This session: goal, done steps, next step, current error, session decisions, note for next session | Every session, end |
| `CHANGELOG.md` | Versioned change history | Per release |
| `.cursor/rules/global.mdc` (or equivalent) | Always-on agent rules (below) | Rarely |
| `.cursor/rules/error-patterns.mdc` | Library of this project's known errors and their fixes | Every time an error is solved |

Blank templates for all of these are in `templates/`.

## Absolute rules given to the weak model

Write these into its rules file verbatim in spirit:
- Read `docs/CONTEXT.md` before any change.
- Change **only** the files explicitly named in the current step — never more than **1 file** without explicit approval.
- Never touch `package.json`, config files, `.env`, or a public interface/API without an explicit order.
- Before a change: one line saying which file and why. After: the agreed marker comment (`// CURSOR: [what changed]`) where the stack supports it.
- If unsure: **stop and ask. Never guess.**

## Workflow

**Phase 0 — Setup (once per project):** create the session files; fill AGENTS.md and CONTEXT.md with the strong model/human, not the weak model; write the first plan.md together; run one small test task end-to-end to prove the loop works before real work.

**Per feature:** strong side writes `plan.md` (goal, files, ordered steps, acceptance criteria) → human approves → weak model executes **one step** → supervising side verifies against the step's acceptance criterion (real check: run it, open it, diff it — never the model's own claim) → mark in TASKS.md/progress.md → next step.

**Per session:** open by reading progress.md's "note for next session"; close by updating progress.md and TASKS.md. A session that ends without updating progress.md has lost its memory — treat that as a defect to repair first next time.

## Human-in-the-Loop stop points (systematic, not ad-hoc)

Because Mehdi's work includes scientific validation, stops are scheduled, not improvised. Always stop for the human at:
1. Any change to data, numbers, or scientific claims.
2. Any irreversible or outward-facing action (publish, send, delete, pay).
3. Any step whose acceptance criterion cannot be checked mechanically.
4. The first occurrence of a new error class.
5. Plan changes — the weak model never re-plans; it escalates.

## Damage control — when the weak model breaks something

From `مدیریت خطا و بازیابی وقتی مدل ضعیف خراب می‌کند.docx`:
1. **Stop the line.** No further edits until the damage is mapped.
2. **Diff, don't trust.** Inspect the actual changes (git diff / file state), not the model's account of them.
3. **Classify:** wrong file, wrong content, scope creep (extra files), or broken build.
4. **Revert surgically** to the last verified state for the affected files only; keep any verified-good steps.
5. **Record** the error and its fix in `error-patterns.mdc` the same session — an unrecorded error will recur.
6. **Tighten**: if the same class recurs twice, shrink step size or move that task class to the strong model permanently, and note it in DECISIONS.md.

## Division of labour (Mehdi's hybrid scenario)
- **Strong model / human:** architecture, plan.md, CONTEXT.md, reviews, scientific judgement, final acceptance.
- **Weak model:** single-file edits, boilerplate, format conversions, first drafts inside a written spec.
- **Rule of promotion:** a task class moves from weak to strong after two failures, never back without a passed test task.

## Worked pattern (the archive's end-to-end example)
Adding a cross-validation accuracy module to an image-extraction project: plan names one module file + one test file → weak model writes the function to spec → supervisor runs the tests and checks the accuracy computation against a hand-computed case (HITL stop #1 and #3) → only then is the module wired into the pipeline, as a separate step.
