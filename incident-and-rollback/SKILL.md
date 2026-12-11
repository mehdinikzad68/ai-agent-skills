# Skill: incident-and-rollback
- **Scope:** Calm, evidence-first incident response and safe recovery without blind guesswork.
- **5-Step Protocol:**
  1. **Freeze & Scope:** Stop further changes in the affected area. Identify exact blast radius (which service, host, users, or data are affected vs unaffected).
  2. **Collect Live Evidence (Tier 1):** Gather exact error messages, exit codes, timestamps (anchored with UTC offset), recent commits/deploys, and resource/log snapshots. Never diagnose from memory.
  3. **Stabilize First (Rollback Before Deep Fix):** If a recent change caused the outage, propose the fastest verified **Rollback** to the last known-good state (Tier 2/3 approval as applicable) before attempting a live forward fix.
  4. **Verify Recovery Live:** Confirm service health via real endpoints, logs, or target-device checks — never rely on status labels alone.
  5. **Brief Post-Incident Note:** Summarize in plain Persian: (a) what failed and verified root cause, (b) how it was stabilized, and (c) 1 concrete preventive check to avoid recurrence. Store in the project file only if verified and lasting.
