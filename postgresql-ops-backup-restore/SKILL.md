# Skill: postgresql-ops-backup-restore
- **Scope:** Operating PostgreSQL in production: roles, tuning basics, backup, restore verification, upgrade, and replication decisions. Schema change itself belongs to `database-migrations`.
- **Rules:**
  1. **Read-Only First:** Confirm exact host, database, version, role, and size (`pg_stat_user_tables`, active connections, slow queries) before proposing change.
  2. **Least Privilege:** Application roles never own the database or hold superuser; separate migration, app, backup, and read-only roles.
  3. **Backup Counts Only After Restore:** A backup is valid only after a timed restore into a scratch instance with row-count checks on the largest tables. Record measured RPO/RTO.
  4. **Choose Backup Type by RPO:** `pg_dump -Fc` for small databases; base backup + WAL archiving (PITR) when data loss tolerance is minutes; managed snapshots only with an export path.
  5. **Never Restore Over Production:** Restore to a new instance first; replacement needs Tier 3 approval with target time and write-stop confirmed.
  6. **Tune From Evidence:** Change one setting at a time from measured waits/locks/cache hit, never from generic tuning lists.
