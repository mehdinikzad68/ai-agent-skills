# Skill: performance-load-testing
- **Scope:** Load, stress, spike, and soak testing (k6 by default) and capacity decisions for web services and APIs.
- **Rules:**
  1. **Authorisation and Target First:** Confirm target environment and permission; production load tests need explicit approval, a window, and an abort threshold.
  2. **Realistic Scenario:** Model actual user journeys and data sizes; a single hot endpoint test does not prove system capacity.
  3. **Thresholds Up Front:** Pass/fail defined before running — p95/p99 latency, error rate, throughput — tied to the SLO, not chosen after seeing results.
  4. **Ramp, Do Not Slam:** Gradual stages for load; separate named tests for stress (breaking point), spike (burst), and soak (leaks over hours).
  5. **Watch Both Sides:** Client results correlated with server CPU, memory, database locks, and queue depth during the same window.
  6. **Capacity Verdict:** Report the measured headroom multiple over expected peak and the first bottleneck, with the cheapest fix ranked first.
