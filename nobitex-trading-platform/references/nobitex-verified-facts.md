# Nobitex Verified Facts — margin (تعهدی) and API

Source: `~/workspace/trading-platform-research/nobitex-verification-phase-2026-12-04.md` — official Nobitex magazine (nobitex.ir/mag, articles updated 2026-11-17) and official API docs (apidocs.nobitex.ir), verified 2026-12-04. Documentation-level facts; items marked "practical proof pending" still need a testnet/live check. Re-verify against the official sources before relying on any number that has money attached.

## Commitment (margin) mechanics
- **Commitment ratio** = (collateral + current value of the borrowed asset) ÷ value of the committed asset.
- **Automatic liquidation:** ratio **1.1** for leverage 1–5; **1.03** for leverage 5.5–20 (theoretical liquidation is 1.0; Nobitex liquidates early with a safety margin and returns the remaining collateral). Basis is the **mark price** (weighted average of global exchanges + Nobitex at lower weight, updated every 5 seconds), not the local price. Nobitex sends a native liquidation warning.
- **Extension (rollover) fee:** 0.03% per 8 hours (IRT: 333 toman per 1M toman or less; USDT: 0.01 USDT per 30 USDT or less) — **only when the pool's remaining lending capacity is exhausted; otherwise free**. It also applies to open orders (even unfilled portions) until cancelled.
- **Pool share of profit:** 0% if the position closes the same day; with extension into later days, **0.5% of realised profit per extension day** goes to the pool (10 days = 5%). Losses are entirely the borrower's.
- **Maximum duration:** magazine says 60 days (one passage says "one month", the mark-price article says day 30); the API `expiration` parameter caps at **30 days — code follows the API**. Irrelevant to sub-8h scalps; recorded because the sources disagree.
- **Pool capacity by user level:** level 1 → 3% of pool liquidity; **level 2 and Trader → 15% (the owner's level)**; level 3 → 30%; level 4 → 50%. Borrowing is capped by remaining pool capacity and the user's level cap; a full pool means no position opens.
- **Leverage:** public text says "up to 5x", but the 5.5–20 liquidation tier shows higher multipliers exist for some markets — read the exact per-market cap from the panel / `GET /margin/markets`. The `leverage` parameter applies to BOTH buy and sell margin orders (the magazine's "no leverage on sell" line is outdated), in 0.5 steps from 1.

## Margin API (apidocs.nobitex.ir)
- `POST /margin/orders/add` accepts the same five execution types as spot: limit, market, **stop_market, stop_limit, oco** (with `stopPrice`; OCO with `ocoPrice`/`ocoStopPrice`) → exchange-side stop protection for margin positions exists at documentation level (practical proof pending — testnet Proof 3).
- **TP/SL at entry via `exitOrders` (verified 2026-12-08, official margin-order docs + Nobitex Telegram announcement):** a `limit` main order can carry an `exitOrders` exit strategy; on full fill — or partial fill followed by cancelling the remainder — the system immediately registers the TP and SL close orders for the opened position on the remaining margin. Buy: TP above entry, SL below entry and above the liquidation price; sell: reversed. **Status: BETA, limit orders only, rolled out to only some users** — the owner's account eligibility is UNVERIFIED. The docs page does not explicitly state that a triggered exit order auto-cancels its sibling (that auto-cancel IS documented for standalone OCO orders); exitOrders sibling behaviour remains a live-proof item (blocker 7 scope narrows, does not close).
- **No `reduceOnly` flag in the docs** — emergency exit = close the position via `POST /margin/positions/{id}/close`, not a reverse order.
- **Isolated only** (Cross exists as a parameter but is inactive).
- Order rate limit: 300 requests per 10 minutes.
- Per-market fee fields come from `GET /margin/markets` (`longFeeRate`/`shortFeeRate`, liquidation/maintenance rates, `extensionFee` end-of-day in the API narrative). The magazine's 0.03%/8h conditional story and the API's per-market fields differ in framing; for simulation, take the numbers from the live call. For sub-8h scalps both accounts put extension cost at ≈ 0.
- Private WebSocket channels exist: `private:orders`, `private:trades` (JWT token, 1200 s validity + refresh endpoint).

## Testnet
- Site `testnet.nobitex.ir`; API `https://testnetapiv2.nobitex.ir`. Whether the margin endpoints are enabled on testnet is NOT stated in the docs — first practical test of the next phase. (Platform status 2026-12-04: Proof 3 parked because the testnet SMS gateway delivered 0 of 3 codes; Mehdi reads/enters codes himself.)

## Access and keys
- **Iran IP required:** "all requests must be sent from an Iranian IP" (official FAQ + getting-started). Consequences: the laptop's VPN must be off or split-tunnelled for Nobitex API traffic; Codespaces (foreign IP) can never call the live API — execution runs on the laptop only.
- **API keys:** Ed25519 signatures (headers Nobitex-Key / Nobitex-Signature / Nobitex-Timestamp; clock skew > 30 s = error → clock health is a real checklist item). IP whitelist up to 15 IPs; up to 20 active keys; optional expiry; **permissions are immutable after creation** (a wrongly-scoped key must be replaced, not edited); the private key is shown once; key creation requires TOTP.
- Margin activation = reading and accepting the terms in the panel; no higher verification level was found in the checked official sources for the owner's level-2/Trader 15% pool share.

## NOT settled (do not state as fact)
- The spot/IRT **trading fee** for the owner's account tier: the figure in circulation (0.25%) is secondary-source and swings the $5 setup's breakeven win rate between 53.3% and 80.0%. Settlement path: official fee schedule + the account's actual fee tier (Go/No-Go blocker 3), and reconcile the first live trade's actual fees against the model before any capital step-up.
- Exact per-market leverage caps and margin minimum order/collateral (blocker 5) — read live, do not assume.
