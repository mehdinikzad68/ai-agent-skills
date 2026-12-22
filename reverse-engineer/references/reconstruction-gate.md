# Reconstruction and demonstration gate

For a build request, maintain a compact ledger:

| Behavior | Target evidence | Implementation | Changed-input test | Status |
|---|---|---|---|---|
| One named behavior | Exact REA Evidence ID plus artifact or capture identity | Relevant module | Observable expected vs actual result | Verified, partial, or blocked |

Before calling the result verified:

1. Establish at least one nontrivial target observation that actually affects the implementation. An incidental REA invocation is insufficient.
2. Separate observed behavior from documentation assumptions, source-assisted knowledge, and new product choices. Preserve material unknowns.
3. Test changed inputs, boundaries, failure handling, and the full promised workflow. Compare with the target when available; a self-consistent implementation test is not target equivalence.
4. Exercise all controls shown in a demo using normal user inputs. Open exported files and reload saved editable projects. An export button returning success is not proof the file works.
5. Record actual app interactions, not generated UI footage or fabricated logs. Label acceleration and edits honestly. Do not imply video duration equals build duration.
6. Keep private testing separate from publication. Confirm assets, attribution, claims, and intended audience before a public release.

If target access is blocked, a useful independently built prototype may still be delivered, but label its actual provenance and keep the target-comparison gate open.
