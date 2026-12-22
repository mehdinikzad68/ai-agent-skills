# ADR — Architecture Decision Records

Purpose: significant decisions must survive the chat they were made in. An ADR is a short, immutable, dated record of ONE decision: the context that forced it, the options considered, the choice, and its consequences. Chat history, commit messages and memory files are not decision records — they are unsearchable, editable, and mixed with everything else.

## When a decision needs an ADR (any ONE is enough)
- Choosing or replacing a technology, library, provider, protocol or data store.
- A structural choice: architecture pattern, module boundary, API contract shape, data model, tenancy/isolation model.
- A policy with engineering force: auth model, retention, pricing mechanics in code, security posture, deployment topology.
- Reversing or superseding an earlier decision.
- A "we will NOT do X" decision that future sessions would otherwise re-propose (rejected options are decisions too).

Not ADR-worthy: routine implementation choices inside an accepted pattern, naming, formatting (those belong to the style rules), anything reversible in one commit with no blast radius.

## Format (one file per decision, `docs/adr/NNNN-title.md`)
```markdown
# NNNN — <Decision in one line>
- Status: Proposed | Accepted | Deprecated | Superseded by NNNN
- Date: YYYY-MM-DD
- Deciders: <who decided — owner approval named explicitly when it was theirs>

## Context
The forces at play: the problem, constraints, evidence. Facts with sources/dates,
not opinions. What happens if we decide nothing?

## Options considered
1. <Option> — pros / cons / cost
2. <Option> — pros / cons / cost
(Include the "do nothing" option when it is real.)

## Decision
What was chosen, stated in one paragraph, unambiguous enough that a reader can
test code against it.

## Consequences
Positive, negative, and the follow-up work this decision creates or forbids.
Name the conditions under which this decision should be revisited.
```
Rules: numbering is sequential and never reused; an accepted ADR is NEVER edited — a change is a new ADR that supersedes it (link both ways); the index (`docs/adr/README.md`) lists every ADR with status, one line each.

## Procedure
1. Draft the ADR in the same change-set as the work it governs (before or with the implementation, never weeks after).
2. Evidence discipline: every load-bearing fact in Context carries a source or a measurement; mark estimates as estimates.
3. Owner approval: decisions in the owner's domains (architecture, cost, security, public behaviour) are `Proposed` until the owner accepts — record WHO accepted and WHEN in the file.
4. Supersede, don't rewrite: new ADR → old one's status becomes `Superseded by NNNN` (that status edit is the only edit an accepted ADR ever gets).
5. Executors must check `docs/adr/` before proposing architecture-level changes; a proposal that contradicts an accepted ADR must name it and argue the supersede explicitly.

## Anti-patterns
- ADR written after the fact to justify code already shipped (history theatre).
- A decision log hidden inside a chat summary or a memory file instead of the repo.
- Giant ADRs covering five decisions (one file = one decision).
- Options section with only the chosen option (no evidence a choice existed).
- Editing an accepted ADR's decision text when reality changes.
