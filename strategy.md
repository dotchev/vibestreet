# Strategy v3 — lock-in benchmark hug (adopted 2026-12-19; replaces v2 trend gate)

Working hypothesis, not law. Re-test every run with `python3 -B backtest.py` (~1 min); formal review by 2027-03.

## Rule

| Item | Spec |
|---|---|
| Holdings | **ONEQ 75%** (Fidelity Nasdaq Composite tracker) · **QQQM 25%** (Nasdaq-100) · $CASH ≈0.1–0.5% fee buffer |
| Rebalance | only when a sleeve drifts > ±10pp (QQQM outside 15–35%) |
| Change strategy only if | `backtest.py` path-conditional shows an alternative beating the hug by **≥10pp P(both) at +52w AND +104w in BOTH samples** (full 2000+ and 2004+), weighed by episode, with a structural reason |
| If the return lead turns negative by > 1pp | lock-in failed → re-test alternatives (e.g. QQQM-heavier) with the tool; no improvising |

## Why (evidence 2026-12-19; state: ^IXIC/SMA200 0.985, rv20 0.41, lead +0.40pp, Sharpe −0.60 vs −0.25)

- **The mandate needs BOTH legs at once.** Lower-beta books win the legs in *different* paths: return in falling markets (where our history's more-negative arithmetic mean at half the vol still loses Sharpe), Sharpe in rising markets (where they give back the return lead). A hug's wins **coincide**: in rising markets it keeps the return lead while our low-vol history lifts the combined Sharpe.
- **Sharpe arithmetic (fact):** with our 32-week history, a book that tracks ^IXIC wins the Sharpe leg at +52w only if ^IXIC's arithmetic mean over that year beats ~8–9%/yr; the QQQM sleeve's expected alpha lowers the bar slightly. Half-beta books fail the Sharpe leg in both directions.
- **Path-conditional P(beat both since inception)** (`backtest.py`, full 2000+ / 2004+ actual ONEQ):

| Candidate | +26w | +52w | +104w | +156w |
|---|---|---|---|---|
| **hug O75/Q25 (live)** | 54 / 73 | 56 / 85 | 58 / 76 | 66 / 100 |
| ONEQ 100% | 54 / 73 | 64 / 85 | 63 / 84 | 50 / 76 |
| QQQM 100% | 56 / 85 | 59 / 88 | 50 / 68 | 68 / 100 |
| old v2 gate (static OFF / QQQM ON) | 41 / 50 | 44 / 50 | 32 / 28 | 42 / 40 |
| static mix | 21 / 4 | 15 / 4 | 11 / 0 | 24 / 0 |

- **By episode** (52w, start-year): hug wins 2009–11, 2015, 2018–19; loses 2000–02, 2020, 2022, 2025 → edge over the gate is real but modest in the full sample (~6 vs ~5 of 12 years), large in 2004+.
- **v2 was an analytical miss:** the same tool run as of 2026-12-11 gives hug O75/Q25 **77–91%** (full) / 87–100% (2004+) vs gate 35–53% / 41–66% across horizons. v2 compared only gate vs static and never tested hugging. Cost: the 12-18 week (+5.5% NDX) took the lead from +4.26pp to +0.40pp and the hug's own 52w P(both) from 86% to 56%. **The bigger the lead, the more a hug is worth — lock leads in early.**
- **Split (O75/Q25) is second-order** — all splits average 57–58% (full) / 80–85% (2004+) across horizons; O75 has the best worst-case horizon. ONEQ locks the lead (price vs ^IXIC −0.09pp/yr, sd 0.46pp, 2004–25); QQQM adds NDX-100 alpha (+1.78pp/yr vs ^IXIC 2004–25, sd 3.05pp, negative in 6/22 yrs; −11/−8pp in 2001–02). QQQ/ONEQ relative is trendless now (at its SMA200).
- **Unconditional (2003+):** hug O75/Q25 13.6% CAGR / Sharpe 0.74 vs NDX 13.2% / 0.72; beat both in 62% of 1y and 84% of 3y windows (old gate 38/46%, static 17/8%).
- **Rejected 2026-12-19:** crash-stop overlays (to T-bills at ^IXIC/SMA200 < 0.90 or 0.85) — no better at 26–52w, worse at 104w; BOXX sleeves (Q85/T15 …) — cut rally capture, thin lead dies; leverage (QLD) — adds downside to a thin lead plus ~1% fees; staging the switch — = holding the inferior mix longer.

## Known failure mode

Prolonged bear market (2001–02, 2022-like): hug keeps the return lead (±tracking) but loses the Sharpe leg. The gate/static also failed there (0/9 analogs 2001–02, 0/3 2022). No tested fix; research idea for 2027-03: is there any overlay that wins Sharpe in a bear *without* giving back bull capture?

## Accounting facts that shape instrument choice

- Ledger is **price-only** (verify.py: BUY/SELL only) → distributions never credited; ^IXIC is a price index too. ONEQ/QQQM yields (~0.5%) ≈ the index's, so the race is near-neutral. Dividend-heavy holdings are penalized (VXUS ex-div $1.529 on 2026-12-18 ≈ −2% invisible; BND ~4% yield invisible).
- ONEQ: ER 0.21%, ~1,020 holdings (sampled), AUM ~$10B. QQQM: ER 0.15%. BOXX (box-spread T-bill ETF) accrues carry in price — the right cash-like vehicle if ever needed (caveat: IRS Notice 2026-62 flags box-spread funds; tax-irrelevant here, but closure/flow risk — re-check before reuse).

## Caveats

- ~10–15 independent episodes; analog weeks overlap → differences < ~10pp are noise; read by episode.
- Weekly close-to-close trading at that same close is slightly optimistic vs reality (same as our paper rules).
