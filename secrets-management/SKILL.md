# Skill: secrets-management
- **Scope:** Storing, injecting, rotating, and revoking secrets: environment files, SOPS, HashiCorp Vault, and cloud KMS/secret managers.
- **Decision Rules:**
  1. **Match Tool to Scale:** A `600`-permission env file outside the repo fits one server; SOPS fits git-based teams; Vault/KMS fits many services, dynamic credentials, or audit requirements.
  2. **Never in Artefacts:** Secrets never in git, images, logs, tickets, chat, or backups in plaintext; a leaked secret is rotated, not just deleted.
  3. **Least Privilege and Scope:** One credential per service and environment, narrowest permissions, expiry where supported.
  4. **Rotation Is a Procedure:** Named owner, interval, dual-credential overlap where possible, and a tested revocation path for people leaving and providers changing.
  5. **Break-Glass:** Emergency access is documented, sealed, and audited; it is not the daily path.
  6. **Verify:** After change, prove the old credential fails and the new one works on the real service.
