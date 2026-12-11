# Skill: cloud-platform-finops
- **Scope:** Selecting and costing hosting platforms — VPS, cloud VM, managed platform (Vercel/Railway/Daytona), serverless, or self-hosted — and keeping spend predictable.
- **Decision Rules:**
  1. **Verify Price at the Provider:** Never state a price from memory or a listing; check the provider page for the exact region, size, and billing period, including egress, storage, backups, and support.
  2. **Total Cost, Not Sticker:** Compare compute + bandwidth + storage + backups + operator time + migration/exit cost over 12 months.
  3. **Fit Before Features:** Match data-residency, latency to users (including Iran access), payment method, and sanctions/availability risk before comparing feature lists.
  4. **Guardrails:** Set a monthly ceiling, billing alerts, resource labels, and a shutdown/tagging rule for idle resources before provisioning.
  5. **Exit Plan:** Prefer portable artefacts (containers, standard PostgreSQL, S3-compatible storage); name what breaks if the provider must be left in 30 days.
- **Gates:** Provisioning paid resources is Tier 3; free tiers still need an expiry and a no-card check.
