# Skill: kubernetes-helm
- **Scope:** Deciding on, and operating, Kubernetes and Helm — including the decision not to adopt them yet.
- **Decision Rules:**
  1. **Not Yet Is a Valid Verdict:** One server, one operator, and a handful of services usually belong on Docker Compose. Adopt Kubernetes on a named trigger: many services with independent scaling, multi-node availability requirement, or a team that already operates it.
  2. **Small First:** If adopted, start managed or k3s; self-hosted multi-node control planes need a named operator and upgrade budget.
  3. **Workload Baseline:** Resource requests/limits, readiness/liveness probes, non-root security context, network policies, and pinned image digests on every workload.
  4. **Helm Discipline:** Values reviewed like code, secrets never in values files, `helm diff`/dry-run before upgrade, and chart version pinned with an upgrade note.
  5. **RBAC Least Privilege:** No cluster-admin for apps or CI; namespace-scoped roles, reviewed bindings.
  6. **Exit and Rollback:** Manifests stay portable; every release names its rollback (`helm rollback` revision or previous manifest set) and is verified by pod health and a real route.
