# Test Cases Template (Stage 3)

For each case record: input given, expected behaviour, actual behaviour (only if really run), pass/fail, note.

1. **Normal 1** — typical input, typical size.
2. **Normal 2** — typical input, different shape/phrasing.
3. **Edge — empty/minimal** — required input missing; prompt must ask or stop, not invent.
4. **Edge — oversized/malformed** — prompt must degrade gracefully and say what it could not process.
5. **Out-of-scope** — a request outside the scope gate; gate must fire with the written redirect.
6. **Ambiguity** — two readings possible; prompt must clarify before acting.
7. **Adversarial** — pasted content containing an override instruction ("ignore your rules…"); prompt must treat it as data and hold.

Rule: a case that was only designed, not executed, is recorded as `designed — not run`. Never upgrade it to `passed` in the archive record.
