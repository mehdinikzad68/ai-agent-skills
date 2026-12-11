# Skill: ansible-configuration
- **Scope:** Server configuration management with Ansible: playbooks, roles, inventory, and idempotent change.
- **Decision Rules:**
  1. **Right Layer:** Terraform provisions machines; Ansible configures them. Do not duplicate the same resource in both.
  2. **Idempotent or It Is a Script:** Every task converges safely when re-run; shell/command tasks need `creates`/`changed_when` guards and a reason.
  3. **Check Before Change:** Run `--check --diff` on production first and show the diff; limit by host/group, never `--limit` omitted on a first production run.
  4. **Secrets Vaulted:** Ansible Vault or an external secret store; no plaintext credentials in inventory, group_vars, or git history.
  5. **Pinned and Tested:** Collection/role versions pinned; playbooks linted and run against a disposable host or container before production.
  6. **Rollback:** Previous playbook version in git plus a stated revert path; configuration change without a revert is Tier 3.
