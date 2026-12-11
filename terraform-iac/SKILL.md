# Skill: terraform-iac
- **Scope:** Infrastructure as code with Terraform/OpenTofu: modules, state, plan review, and provider upgrades.
- **Decision Rules:**
  1. **Adopt When It Pays:** IaC earns its cost with repeatable environments, several resources, or audit needs; a single hand-kept VPS may be documented instead.
  2. **State Is Production Data:** Remote, locked, encrypted, versioned state; never edit state by hand; state files never in git.
  3. **Review the Plan, Not Only the Code:** Before apply, state what the plan creates, replaces, and destroys — a replace of a database or volume is a blocking question.
  4. **Pin and Test:** Provider and module versions pinned; `validate`, `fmt`, and plan in CI; upgrades in their own change.
  5. **Secrets Out of Code:** No credentials or sensitive defaults in `.tf`/`.tfvars`; sensitive variables marked and sourced from a secret store.
  6. **Apply Gate:** `apply`/`destroy` are Tier 3 with the saved plan shown; rollback is the previous configuration plus a plan, never console edits.
