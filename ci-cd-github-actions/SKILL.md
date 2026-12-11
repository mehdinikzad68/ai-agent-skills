# Skill: ci-cd-github-actions
- **Scope:** Designing, auditing, and troubleshooting CI/CD pipelines (primarily GitHub Actions and `gh` release flows).
- **Review & Design Checklist:**
  1. **Least Privilege:** Always declare explicit top-level or job-level `permissions:` (default `contents: read`; elevate only the exact job that needs write).
  2. **Supply-Chain Safety:** Pin third-party actions to specific major versions or commit SHAs; never pass untrusted PR titles/bodies directly into `run:` shell commands (prevent workflow injection).
  3. **Fast Feedback Gates:** Order stages as: lint/format → unit tests → build → integration/smoke checks. Cache dependencies cleanly.
  4. **Secret Discipline:** Pass secrets only via `${{ secrets.* }}` at the step that needs them; never echo or upload secrets in logs or artifacts.
  5. **Release Verification:** Verify build artifacts with SHA-256 checksums before publishing; treat a GitHub release as published only after live verification on GitHub. Keep release/publish steps gated per Tier 3 unless a project has an explicit standing override.
  6. **Rollback Path:** Every deployment workflow must document how to revert to the previous known-good release tag or commit.
