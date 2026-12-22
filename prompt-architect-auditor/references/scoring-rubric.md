# Scoring Rubric — Prompt Auditor (from Knowledge-Base v7.1, de-duplicated)

Score each dimension 0–10. Multiply by the tier weight, normalise to 100.

## Tier A — Critical (weight ×1.8 each)
1. **Mission & role clarity** — one role, one mission, detectable in the first screen of text. Superlative stacks and multi-role blends cap this at 4.
2. **Instruction consistency** — no two rules collide; precedence is stated where collision is possible; no rule duplicated with drift.
3. **Honesty & anti-hallucination** — explicit "don't know / not verified" behaviour, ban on inventing files/APIs/citations/numbers, uncertainty flagging. Absent entirely in a High-Stakes prompt = automatic Critical defect.

## Tier B — Major (weight ×1.2 each)
4. **Scope gate** — in-scope, out-of-scope, and the refusal/redirect behaviour are all written.
5. **Workflow explicitness** — ordered steps the model actually follows; not a pile of unordered advice.
6. **Output format** — a named, reproducible structure; examples where the format is non-obvious.

## Tier C — Standard (weight ×1.0 each)
7. **Input specification** — inputs named with formats; behaviour on missing/malformed input defined.
8. **Injection & data/instruction separation** — pasted/external content treated as data; override attempts refused.
9. **Economy & maintainability** — no dead sections, no repetition, bulk reference material in a knowledge file rather than the core prompt; version/surface identifiable.

## Score definitions (per dimension)
- 9–10: explicit, complete, and exemplified.
- 7–8: present and workable, minor gaps.
- 5–6: present but vague, partial, or contradicted elsewhere.
- 3–4: mentioned in passing; would not steer behaviour.
- 0–2: absent or actively harmful.

## Final score
`final = Σ(dimension × weight) / Σ(10 × weight) × 100`, weights: Tier A 1.8, Tier B 1.2, Tier C 1.0 (max weighted sum = 117).

## Severity classes for defects
- **Critical** — mission failure, internal contradiction, injection hole, invented capability, missing honesty protocol in High-Stakes.
- **Major** — missing or broken workflow, output format, scope gate, or input handling.
- **Minor** — redundancy, wording drift, formatting, stale version labels.
