# Pre-Live Go/No-Go Checklist — status as of 2026-12-04 (evening)

Source: `~/workspace/trading-platform-research/pre-phase6-evaluation/00-consolidated-go-no-go.md` (six independent dimension reports, consolidated without softening). **Verdict at that date: NO-GO for live orders, unanimous in effect.** This is a snapshot — before relying on it, re-check each item against the project document (`~/workspace/trading-platform-research/project-document-2026-12-04.md`) and the goal briefs; items close over time and this file is only updated when the skill is revised.

## Blockers (all must close before the first live order)

1. **Passport gate** — only a passported setup may trade, and no real-money trading without a passport on ≥ 1 month of native data. Real passport at evaluation: `INSUFFICIENT_DATA` on 61 bars (1 hour).
2. **Honest multi-session data tooling** — session-aware loader (gaps as gaps) must exist before the one-month clock can run honestly; plus the daily recording programme and weekly candle harvester (owner approval).
3. **Fee settlement** — official fee schedule + the account's actual tier; the unsettled 0.25% IRT fee swings breakeven win rate 53.3% ↔ 80.0% at $5.
4. **Key panel check** — IP whitelist status and full permission set unknown (only WITHDRAW=off confirmed). Permissions are immutable: an over-granted key is replaced before any TRADE use. One TOTP panel visit.
5. **Margin minimums** — تعهدی minimum order/collateral unverified; if the margin minimum exceeds the $3 active collateral, the $5 rung is infeasible as written.
6. **State durability + wake-up reconciliation** (triple-confirmed) — persist the decision trail in the integrated drivers; rebuild gate + kill-switch state from trail + exchange read at every session start; EMERGENCY survives restarts; trail writer resumes over an existing file.
7. **Native stop proof** — exchange-side SL/TP rests on documentation alone; Proof 3 parked on the testnet SMS failure. Either close Proof 3 when testnet access exists, or write an explicit "first live trade is the proof" step into the Phase 6 protocol with its own acceptance criteria. Watchdog deferral at $5 is valid ONLY while every session is attended, holds are sub-8h, and exchange-side stops are registered — the protocol must state this so the deferral is not forgotten.
8. **Human surface v0** — of the 8 human tasks the design assigns to the owner, 6 had no surface. Minimum: Bale bot (proposal approvals bound to a hash of exact terms, single-use, timeout = reject; kill switch with step-up confirmation; alerts), a kill/status CLI as the rehearsed manual path, a minimal watchdog, a daily-report renderer (~5–7 executor-days). The interface must never be able to raise gate caps, touch the trail, move collateral, or create manual orders.
9. **Approval-model decision (owner's, not a build)** — per-order approval is incompatible with 60-second bars and a 30-minute max hold. Choose and amend the document formally: (a) slower design with literal per-order approval, or (b) bounded session mandate (pre-approved envelope: market, leverage cap, risk caps, validity window; phone kill switch live). Plus: the Phase 6 adapter accepts only gate-issued TradeCommands, and the §13.5 human review of adapter, key custody and close path is recorded before go-live; adapter hard caps + startup self-checks are part of the Phase 6 build.

## Should-fix (before or inside the Phase 6 brief)
- §9 cap recalibration — at the original parameters the safety caps can never fire (full SL = 1.2% of capital vs the 10–15% cap; 10 straight losses = −12% vs the −30% stop). The owner sets the numbers; the phase implements and tests them.
- Validation hardening — discriminating planted-edge proof (not template replay), seed sweeps, confidence intervals; fix the insensitive truncation (no-look-ahead) test.
- Fee reconciliation after trade #1 — reconcile actual fees against the model before any capital ladder step-up.
- Market choice — breakeven win rate 66.7% (BTCIRT) vs 50.7% (BTCUSDT); the evaluation recommends **BTCUSDT** for Phase 6; owner's decision.

## Path to GO (sequence on record)
0. Owner panel visit (one TOTP session): blockers 3, 4, 5.
1. Phase 5.5 build: blocker 6, blocker 2, validation hardening + truncation test, §9 recalibration once the owner sets numbers.
2. Data programme (~1 month): daily recording + weekly harvest → honest real-data passport attempt.
3. UI v0 build + rehearsal: blocker 8; rehearsed manual close.
4. Owner decisions: blocker 9 (approval model), market choice, Proof 3 route (blocker 7).
5. Phase 6 build: adapter (TradeCommand-only, hard caps, self-checks), §13.5 review recorded → GO review against this checklist → $5 protocol.

## What the evaluation confirmed sound (do not re-litigate without new evidence)
All four architecture laws verify in the integrated code; mutation testing caught the risk-cap and hash-chain breaks; the paper engine's arithmetic matches an independent hand-calculation on real data. The engine room is not the problem — the missing pieces are durability, data, surface, and three owner decisions.
