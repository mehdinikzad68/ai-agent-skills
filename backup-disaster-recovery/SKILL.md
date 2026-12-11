# Skill: backup-disaster-recovery
- **Scope:** Whole-system backup and disaster recovery: RPO/RTO targets, 3-2-1 copies, restore drills, and provider/host loss.
- **Rules:**
  1. **Targets Before Tools:** State RPO (acceptable data loss) and RTO (acceptable downtime) per system, agreed with the owner, before choosing tooling.
  2. **3-2-1 With One Off-Host:** Three copies, two media/locations, one off the production host and protected from the same credentials that could delete production.
  3. **Cover the Whole System:** Database, uploaded files, configuration, secrets recovery path, DNS, and the runbook itself — not only the database dump.
  4. **Encrypted and Versioned:** Backups encrypted, retention covers silent corruption (daily/weekly/monthly), and deletion requires separate credentials.
  5. **Drill on a Schedule:** Timed restore into a clean environment at a named interval; record actual RPO/RTO against target and fix the gap.
  6. **Disaster Decision Tree:** Host loss, provider loss, account loss, and ransomware each have a first-hour checklist and a named decision owner.
