# Skill: gitops-release-strategy
- **Scope:** Release and deployment strategy: GitOps (ArgoCD/Flux), rolling/blue-green/canary deploys, feature flags, and production readiness gates.
- **Decision Rules:**
  1. **Match Strategy to Risk:** Rolling for routine stateless change; blue-green when instant rollback matters; canary when user impact must be sampled; feature flags when release and exposure must separate.
  2. **Git Is the Desired State:** In GitOps, production changes land as reviewed commits; manual cluster edits are drift to be reverted or adopted explicitly.
  3. **Guard the Sync:** No unguarded auto-prune, no wildcard project permissions, pinned revisions — mutable refs (`latest`, floating branches) are blocking findings.
  4. **Readiness Gate:** Health checks, migrations backward-compatible with the previous release, backup verified, rollback command named, and an owner watching the first minutes.
  5. **Database Change Separately:** Expand-contract migrations so old and new code can run during the rollout window.
  6. **Verify the Release Live:** Version actually serving, error rate, and a real user route checked after deploy; a green pipeline alone is not a release.
