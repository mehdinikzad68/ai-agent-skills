# Performance Audit — Android (senior-mobile-dev)

Measure on a REAL mid-range device, release build, with Macrobenchmark/Profiler. Never profile a debug build. No claim without a number.

## Budgets (official Android vitals bad-behaviour thresholds — stay well under)
| Metric | Budget |
|---|---|
| Cold start (TTID) | vitals flags ≥ 5 s — target < 2 s |
| Warm start | vitals ≥ 2 s — target < 1 s |
| Crash rate | ≤ 1.09% daily sessions |
| ANR rate | ≤ 0.47% daily sessions |
| Frame budget | 16 ms (60 Hz) / 11 ms (90 Hz) / 8 ms (120 Hz) |
| Excessive wakeups | ≤ 10 / hour |
| Stuck partial wake lock | ≤ 1 h in 24 h (background) |

## Audit steps
1. **Startup:** Macrobenchmark cold-start trace; Baseline Profile present and current; defer non-critical init off the first frame.
2. **Jank:** scroll the 3 heaviest screens with JankStats/Profiler; hunt recomposition storms (Layout Inspector counts), unstable parameters, state reads in composition that should be deferred to layout/draw via lambda modifiers.
3. **Memory:** LeakCanary clean on the main flows; Profiler heap check after navigation loops; bitmap sizes sane for their views.
4. **Battery/network:** no polling where push/event-driven works; WorkManager constraints set; wake-lock time reviewed; payload sizes and caching headers checked.
5. **Size:** AAB size trend vs last release; unused resources/deps removed; DEX count reviewed.
6. **Record:** write the numbers (device, build, before/after) into the task log — a regression budget (e.g. startup +10%) fails the audit until explained.
