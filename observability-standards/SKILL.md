# Observability Standards — if it isn't evidenced, it didn't happen

Purpose: a system run by AI executors and an autonomous brain is only as trustworthy as its evidence trail. This standard makes logs, events and metrics sufficient to answer, after the fact and without re-running anything: **what happened, in what order, decided by whom/what, on what inputs, at what cost, and where it failed.** It exists because an Agent OS exit review scored observability FAIL — "honest but blind": verdicts existed, but the evidence under them could not be audited.

## 1. The five questions every subsystem must answer from its records alone
1. What ran? (component, version/commit, config identity)
2. On whose authority? (principal: owner / brain-under-plan / manual / scheduled — with the authorising record's ID)
3. What did it consume and produce? (inputs/outputs by reference + hash or size, never by "trust me")
4. What did it cost? (tokens, money, wall-time, retries — actuals, or an explicit `unavailable`, never a silent zero)
5. How did it end? (terminal state from a closed vocabulary + the failure cause from a closed taxonomy, not free text)

If any answer requires reading code or re-running the job, the observability is insufficient — that is a defect, filed like any other.

## 2. Structured logging rules
- Logs are structured (JSON or key=value) with a fixed field set: `ts` (ISO-8601 with timezone), `level`, `event` (stable snake_case name from a registry, not a sentence), `component`, `correlation_id`, and the entity IDs in play (`job_id`, `plan_id`, `mission_id`…).
- One correlation ID per unit of work, minted at entry, propagated to every sub-call, executor session, and external request. Any log line without it is a bug in a multi-step system.
- Levels mean something: `error` = a human may need to act; `warn` = degraded but handled; `info` = state transitions and decisions; `debug` = off in production by default. "Log everything at info" is noise engineering.
- Decisions are events: every accept/reject/dispatch/escalate/approve decision is recorded as an event with the deciding principal, the rule or model that decided, and the evidence references used. A decision that exists only as a state change is unauditable.
- Event names and failure causes come from CLOSED vocabularies (a taxonomy file in the repo). Free-text causes are forbidden — they make aggregation and learning loops impossible.

## 3. The never-log list (hard rule)
Never in logs, events, or error messages: secrets, tokens, API keys (not even prefixes beyond an agreed 4-char fingerprint), passwords, full request headers with auth, personal data beyond the ID needed, message/prompt contents in production logs (store content in the content store, reference by ID+hash), or stack traces shipped to end users. A log pipeline that can leak a secret is a security defect, not a logging choice. Scrub at the emit point, not downstream.

## 4. Metrics & health
- Every long-running service exposes: liveness, readiness, and a small set of business counters (jobs by terminal state, failures by taxonomy cause, decision latency, cost per job). Counters beat anecdotes: dashboards read aggregates, not raw logs.
- Actuals or honesty: cost/token figures come from provider evidence; when a provider returns none, the record says `unavailable` — estimated numbers are labelled `estimated` with the method named. Never fabricate precision.
- Retention is a decision: how long logs/events are kept, where, and what is sampled — written in the project docs (an ADR when it has cost/privacy force).

## 5. Tracing & debugging readiness
- Any failure must be reproducible from records: the failing unit's inputs (by reference), code version, config hash, and the exact error event. "Works on rerun" without a root-cause event is an open defect.
- Silent failure is the worst class: no code path may swallow an exception without either handling it with a recorded reason or emitting an error event. Retry loops record every attempt; a retry that succeeds still leaves its failure events.
- Timeouts, caps and budgets emit events when they bite (a cap that fires silently teaches the system nothing).

## 6. Review checklist (apply in code review)
- [ ] New state transition → new event with correlation ID and principal.
- [ ] New failure mode → added to the taxonomy, not a new free-text string.
- [ ] New external call → logged by reference (endpoint, status, latency, cost evidence) with secrets scrubbed.
- [ ] New background/loop work → counters for runs, skips, and cap hits.
- [ ] Anything the owner will later ask "why did it do that?" about → the answer is findable in records in < 2 minutes.

## 7. Anti-patterns
- Print-statement archaeology: debugging by adding prints after the fact because the events were never designed.
- Verdict without evidence: an evaluator/approver records PASS but not what it checked.
- Two sources of truth for the same event stream (DB events + a log file telling different stories).
- Cost dashboards built on estimates presented as actuals.
- Logging prompt/message contents "temporarily" — temporary logs are permanent leaks.
