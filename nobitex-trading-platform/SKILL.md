# Nobitex AI Trading Platform — Build & Evaluation Discipline

Mehdi's deterministic AI-assisted trading platform for Nobitex (تعهدی/margin first), built precisely because the prompt-era systems in the Economic consultant archive failed structurally. Repo: `~/workspace/nobitex-trading-platform` (private GitHub `mehdinikzad68/nobitex-trading-platform`); project document: `~/workspace/trading-platform-research/project-document-2026-12-04.md`; goal workspace: `~/workspace/goals/ai-trading-platform-development/` (briefs per phase). **Status snapshot in this skill is dated 2026-12-04 (evening) — always re-check the project document and the goal briefs for the current state before acting; this skill carries the discipline and the verified facts, not live status.**

## The platform's laws (verified in the integrated code, 2026-12-04 evaluation)

1. **AI never issues trade commands.** LLMs produce numbers and text for humans and for the supervisor's fact pack; only the deterministic risk gate mints `TradeCommand`s, from strictly-structured proposals (free-text fields raise). The gate never reads the shadow verdict (Jev) — it is recorded, never consulted.
2. **Single command construction site; the seal lives only in the gate package.** A `TradeCommand` constructed anywhere else must raise.
3. **Close-path independence.** The gate issues ENTRY commands only. Closes (SL/TP/max-hold/liquidation/manual) never pass through the gate and are never blocked by any kill-switch level.
4. **Single-sourced numbers.** Every fee, cap and threshold lives in one frozen config (GateConfig / PaperConfig / passport thresholds). A number appearing in two places is a defect — the archive died of exactly this (five fee models, capital constants in five files).

## Phase map (as of 2026-12-04 evening)

Phase 0 scaffold + ADRs · Phase 1 order-book recorder + testnet proofs (Proof 3 parked: testnet SMS gateway delivered 0 of 3 codes — **Mehdi reads and enters SMS codes himself; never read his SMS**) · Phase 2 deterministic paper engine + append-only journal (real order-book fills, isolated margin 1–5x both directions, liquidation at commitment ratio 1.1) · Phase 3 strategy engine (trend-pullback) + validation passport · Phase 4 risk gate + hash-chained decision trail + 3-level kill switch · Phase 5 supervisor · **Phase 5.5 draft** (state durability + wake-up reconciliation, session-aware passport loader, validation hardening, §9 cap recalibration, security fixes, IRT premium fact-pack field) · Phase 6 execution adapter — **live orders are NO-GO until the Go/No-Go checklist closes** (`references/go-nogo-checklist.md`).

## Evaluation checklists

### A. Strategy validation — the passport protocol (Phase 3, binding)
- Walk-forward with expanding train windows; parameter selection ONLY on train data; the final holdout is evaluated **exactly once**.
- The parameter grid is pre-registered in code (≤ 27 combinations). Never tune the grid or thresholds to change a verdict.
- **Neighbor stability:** a parameter set passes only if its immediate grid neighbors also show positive out-of-sample expectancy — no isolated peaks.
- **Passport thresholds:** OOS trades ≥ 30 (below → `INSUFFICIENT_DATA` regardless of other numbers); expectancy > 0 **after all paper-engine costs**; profit factor > 1.1; positive expectancy in ≥ half the test folds.
- **No look-ahead:** the signal at bar k uses only bars ≤ k, proven by a truncation test — and the test's fixture must be *sensitive* (the 2026-12-04 evaluation found a dedicated truncation test that missed a mutation its siblings caught; an insensitive proof is no proof).
- **Synthetic proofs must discriminate:** planted-edge series → PASS; seeded pure noise → never PASS, with the specific control that stopped it documented. A template-replay planted edge that a rubber stamp would pass does not count (evaluation should-fix). Add seed sweeps and confidence intervals so the passport's false-PASS rate is measured, not assumed.
- All evaluation runs through the paper engine (real fills, real fees) — never a shortcut PnL formula. A manufactured PASS on tiny data fails the phase; an honest `INSUFFICIENT_DATA` passes it.
- Companion skill: `scientific-ml-audit` for leakage/statistics discipline, `statistical-analysis` for significance claims.

### B. Risk gate (Phase 4, §9 $5-protocol profile — defaults in GateConfig)
Market allowlist BTCIRT/ETHIRT/BTCUSDT/ETHUSDT · leverage hard cap **5** · one open position · SL and TP mandatory and on the correct side of entry · per-trade risk (stop distance × notional + estimated round-trip fees) ≤ 15% of declared capital · liquidation buffer: distance(entry→liquidation) ≥ 1.5 × distance(entry→stop) · daily stop after 2 consecutive losses · cumulative stop at −30% of capital · duplicate proposal id rejected · every rejection names the rule(s) that fired, in the verdict and in the trail.
Kill switch: SOFT = no new entries · HARD = + close-all intent on the independent close path · EMERGENCY = HARD + gate locks; only an explicit owner reset clears it, and the reset is itself a trail record. **Known defect class (blocker 6):** gate/kill-switch state must be rebuilt from the persistent trail + an exchange read at every session start — in-memory state that silently resets on restart is a critical failure, and EMERGENCY must survive restarts.
Decision trail: append-only JSONL, SHA-256 hash-chained (`verify_chain` must locate any mutation, deletion or reordering); data-time for replay events, wall-clock only for live operator actions, source marked per record.
Note the evaluation's §9 warning: at the original parameters the caps could never fire (full SL = 1.2% of capital vs a 10–15% cap; 10 straight losses = −12% vs the −30% stop) — a cap that cannot fire certifies nothing. Recalibration numbers are the owner's to set.

### C. Data integrity
- Gaps are gaps: the session-aware loader treats unrecorded intervals as gaps and **never fabricates flat bars across sessions**. (Flat bars inside a recorded session, flagged, are the Phase 3 bar-builder rule — a different thing.)
- Recorder hardening (Phase 5.5): channel allowlist + `^[A-Z0-9]+$` symbol validation against server-supplied names; one malformed frame must never silently kill the recorder; dependency lockfile required.

### D. Nobitex facts — verified only
Use `references/nobitex-verified-facts.md` (official Nobitex magazine + API docs, verified 2026-12-04). Key anchors: commitment ratio formula; automatic liquidation at ratio **1.1** (leverage 1–5) / **1.03** (5.5–20) on the mark price; margin API accepts limit/market/stop_market/stop_limit/OCO; **no reduceOnly** — exit via the position-close endpoint; isolated only; Iran-IP required for the API; Ed25519-signed keys with immutable permissions.
**Open fee warning:** the spot/IRT trading fee is NOT settled — a secondary-source 0.25% swings the $5 setup's breakeven win rate between 53.3% and 80.0%. Never state a trading-fee number as fact until it is settled from the official fee schedule + the account's actual tier (Go/No-Go blocker 3). Per-market margin fee fields come from the live `GET /margin/markets` response.

### E. Before any live order
Work `references/go-nogo-checklist.md` item by item against current evidence. As of 2026-12-04 the verdict is **NO-GO (unanimous across six evaluation dimensions)**: the engine room is sound; the blockers are durability, honest multi-session data, fee settlement, key panel check, margin minimums, native-stop proof, the human surface v0, and the owner's approval-model decision (per-order approval is incompatible with 60-second bars — bounded session mandate is the alternative on the table). The market recommendation on record is BTCUSDT (breakeven win rate 50.7% vs BTCIRT 66.7%) — the owner's decision, not this skill's.

## Archive failure patterns — red flags (stop and name them when seen)
Five conflicting fee models in one system · a rule duplicated in several files with drifted values (BTC penalty ×3) · worked examples contradicting their own rules · claimed adaptations never performed (a "Margin" file byte-identical to the Spot file) · reviews that gate themselves into never running · hard-coded capital constants living in prose · LLM-scored 0–100 numbers trusted by a gate · fixed-percentage exits (+8/+12/−4) · leverage granted because news risk looked low · performance claims (win rate, profit factor) with no backtest evidence behind them · pre-ticked consent checkboxes (the platform's session attestation must default to unchecked and require an active owner tap).

## Boundaries and routing
- This skill is engineering/evaluation discipline, **not financial advice**, and it never authorises live trading: live orders need the Go/No-Go checklist closed plus Mehdi's explicit order for that step. His leverage decision (ban lifted by his own order, 2026-12-04, small $5 start, short-term/scalp) is his; the platform's hard caps above still bind the code.
- Build discipline: `governed-vibe-coding`; pre-commit review: `requesting-code-review`; key custody / API security: `security-audit`; logging and audit trail standards: `observability-standards`; executor management: `weak-model-orchestration` + the Executor Delegation protocol in AGENTS.md (verify live, never ship on an executor's summary); decisions: `adr`; strategy ideas on trial before building: `court`; prompt components (supervisor prompts, Jev): `prompt-architect-auditor`.
- Heavy jobs on the laptop follow the shared heavy-jobs registry (AGENTS.md); the live API runs only from the laptop (Iran-IP rule) with the VPN off or split-tunnelled for Nobitex traffic.
