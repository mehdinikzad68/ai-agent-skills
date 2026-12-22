# Session File Templates (blank shapes — fill with the strong model/human, never the weak model alone)

## AGENTS.md
- Project intro (one paragraph) / Stack / Build & test commands
- Absolute rules (never violate) / Code style / Agent output pattern

## docs/CONTEXT.md
- Goal (one paragraph) / Overall architecture / Naming contracts
- Key decisions table (date | decision | reason) / Non-functional requirements
- Current technical debt / Things that must never change

## docs/TASKS.md
- 🔄 In Progress: `- [ ] task — agent — file`
- ✅ Done: `- [x] task — date`
- 📋 Backlog (prioritised) / 🚫 Blocked (with reason) / 💡 Ideas (unverified)

## docs/DECISIONS.md
- `## [date] — [decision title]` + what was decided + why + what it supersedes

## docs/ARCHITECTURE.md
- System structure, layers, data flow (short; link out for detail)

## plan.md (per feature)
- Feature + date + approved-by
- Goal (one sentence) / Files involved (create/edit/delete)
- Ordered steps, each: file, action, input/output, acceptance criterion
- Edge cases / Final acceptance checklist

## progress.md (per session)
- Date + session goal / Overall project state (one paragraph)
- Steps done this session / Next step (exact, with file)
- Current error (message, file+line, last attempt) / Session decisions / Sensitive TODOs / Note for next session

## .cursor/rules/global.mdc
- Read docs/CONTEXT.md first; change only named files; max 1 file without approval; never package.json/.env/public interfaces; explain before, marker comment after; unsure → stop and ask.

## .cursor/rules/error-patterns.mdc
- One entry per solved error: `## [date] — [error type]` + symptom + root cause + fix + how to recognise it next time.
