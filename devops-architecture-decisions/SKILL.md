# Skill: devops-architecture-decisions
- **Scope:** Choosing deployment and platform architecture for current and future projects: modular monolith vs microservices, Docker Compose vs Kubernetes, self-hosted vs managed, single server vs distributed.
- **Decision Rules:**
  1. **Start From Load and Team, Not Fashion:** State expected users/requests, data sensitivity, team size, operator skill, budget, and availability target before naming any tool.
  2. **Adoption Triggers:** Recommend heavier platforms only on a named trigger — measured saturation, independent scaling of one part, legal/security isolation, multi-team ownership conflict, or a hard availability requirement. National scale or team growth alone is not a trigger.
  3. **Compare Real Alternatives:** Always include the simplest option (often modular monolith on one server with Compose), the proposed option, and one managed option; score cost, complexity, blast radius, operability by one person, and exit cost.
  4. **Keep Boundaries, Defer Extraction:** Enforce module boundaries and data ownership now so a part can be extracted later without a rewrite.
  5. **Record the Decision:** Significant choices go to an ADR with rejected options and the trigger that would reopen the decision.
- **Verify:** A recommendation without numbers (load, cost, operator hours) is labelled inference, not a decision.
