# Project Scaffolding — every new project starts senior-shaped

Purpose: a new repository should be born with the structure, guardrails and memory hooks of a senior-run project, so AI executors (and humans) work inside visible standards from commit #1 instead of retrofitting order later. This skill is the standard layout + the bootstrap procedure. It layers on `governed-vibe-coding` (process) and pairs with `adr` (decisions) and `observability-standards` (runtime evidence).

## When to run
- Starting any new project/repo (any stack).
- Adopting an existing repo that has no structure standard (then run in AUDIT mode: map what exists against §2, fill only the missing guardrails — never reorganise a working tree wholesale without the owner's explicit approval).

## 1. Principles
1. **Structure is a contract.** Directory layout, naming and entry points are decided once, written down, and enforced by tooling — not by taste per file.
2. **The repo explains itself.** A fresh AI session (or a new human) must be able to answer "what is this, how do I run it, how do I test it, where does X live" from the repo alone in under 5 minutes.
3. **Guardrails are code, not advice.** Formatter, linter, type checks, tests and secret scanning run in pre-commit AND CI. A standard that only lives in a document will drift.
4. **Memory hooks from day one.** AGENTS.md (single source of truth for agents), docs/adr/, and a CHANGELOG or decision log exist before the second feature lands.
5. **Small, boring, reversible.** Prefer the stack's community-standard layout over invention. Any deviation is recorded as an ADR.

## 2. The standard layout (adapt names to the stack, keep the shape)

```
<project>/
  README.md            — what it is, quickstart (run/test/deploy in ≤5 commands), status
  AGENTS.md            — agent source of truth: stack, commands, conventions, red lines
  CLAUDE.md            — one line only: @AGENTS.md   (same for GEMINI.md if used)
  CHANGELOG.md         — human-readable notable changes (or docs/decisions log)
  .editorconfig        — indent/charset/EOL, language-agnostic floor
  .gitignore           — stack defaults + secrets + build outputs
  .env.example         — every required variable NAMED, no real values
  docs/
    adr/               — architecture decision records (see the `adr` skill)
    architecture.md    — one-page map: components, data flow, external deps
  src/ (or stack equivalent: app/, lib/, control-service/…)
    … source, organised by feature/domain, not by file type, once >1 feature
  tests/               — mirrors src/ structure; unit + integration separated by name/dir
  scripts/             — dev/ops scripts that are part of the workflow (named by verb)
  .github/workflows/   — CI: lint + typecheck + test + build on every PR
  .pre-commit-config.yaml (or husky/lefthook equivalent)
```

Stack notes:
- **Python:** `pyproject.toml` is the single config home (ruff + pytest + mypy/pyright config inside); src-layout for packages.
- **Node/TS:** `package.json` scripts are the command contract (`dev/test/lint/build/typecheck`); tsconfig strict on.
- **Android:** follow `senior-mobile-dev` (module shape, version catalog).
- **Static site / WordPress-adjacent work:** same shape minus src/tests where the platform forbids it; the docs + AGENTS.md + guardrail parts still apply.

## 3. Non-negotiable guardrails (install in the bootstrap commit)
- Formatter + linter configured and passing on the initial tree (per stack: ruff, ESLint+Prettier, ktlint, gofmt…).
- Type checking where the stack supports it (strict mode for new code).
- Secret scanning in pre-commit (gitleaks or equivalent) + `.env` gitignored from the FIRST commit.
- CI on PRs running: lint → typecheck → test → build. A red CI blocks merge; nobody merges red "to fix later".
- Dependency pinning/lockfile committed; automated dependency update PRs where the ecosystem supports them.
- `.gitattributes` for line endings when the team spans Windows/WSL/Linux.

## 4. AGENTS.md minimum content (the file agents actually read)
1. One-paragraph project identity + current status.
2. Exact commands: install / run / test (single test too) / lint / build — copy-pasteable.
3. Layout map: where features, tests, config and docs live.
4. Conventions that differ from stack defaults (naming, error handling, logging → point at `observability-standards`).
5. Red lines for this repo (what an agent must never do without owner approval: migrations, deploys, secret handling, public pushes…).
6. Pointers: docs/architecture.md, docs/adr/, and the skills that govern this repo.

## 5. Bootstrap procedure (agent-executable)
1. Inspect: stack, runtime versions, package manager — from the environment, not assumptions.
2. Propose the layout diff (what will be created/changed) — one screen, owner approves if anything is non-obvious or touches an existing tree.
3. Create the skeleton + guardrails; run formatter/linter/tests on the empty tree — all green BEFORE the first feature commit.
4. Write ADR-0001 (adopt this structure + stack choice) via the `adr` skill.
5. First commit contains ONLY the scaffold; feature work starts in the next commit.
6. Verify: fresh-clone (or clean checkout) → follow README quickstart literally → it must work. Record the verification in the task report.

## 6. Anti-patterns (findings in review)
- README that describes aspirations instead of commands; quickstart that no longer runs.
- AGENTS.md duplicated into CLAUDE.md/GEMINI.md with diverging copies (pointers only — one source of truth).
- Guardrails "planned": CI added months after features; formatter introduced mid-project creating a 400-file noise commit.
- Source organised by file type (all controllers in one folder) once the project has multiple features.
- Secrets or machine-specific paths committed "temporarily".
- Structure invented per project with no ADR — the next project starts from zero again.
