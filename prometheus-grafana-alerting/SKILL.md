# Skill: prometheus-grafana-alerting
- **Scope:** Metrics, dashboards, SLOs, and alerting with Prometheus/Grafana/Alertmanager. Logging and trace design belong to `observability-standards`.
- **Rules:**
  1. **Alert on Symptoms:** Page on user-visible failure (error rate, latency, saturation) with burn-rate or threshold rules; cause metrics belong on dashboards, not in pages.
  2. **Every Alert Reaches a Human:** Trace the route to a real receiver and test it; an alert nobody receives is deleted or fixed, never kept for comfort.
  3. **SLO Before Dashboard:** Define the service-level objective and error budget first; dashboards show budget burn, golden signals, and dependency health.
  4. **Cardinality and Retention Guards:** No unbounded labels (user IDs, full URLs); retention and disk sized explicitly on small hosts.
  5. **Runbook Link:** Each paging alert links a short runbook: meaning, first checks, escalation, and silence rules.
  6. **Review Monthly:** Delete or tune alerts that fired without action; alert fatigue is a reliability defect.
