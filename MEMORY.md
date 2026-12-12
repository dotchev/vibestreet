# MEMORY

README overrides this file. Strategy rule + evidence: **`strategy.md`**. Re-test tool: `backtest.py`.

## Process guardrails

- **Never run `git` — not even read-only (`git log`, `git status`).** gitStatus is auto-provided. (Slipped once on 2026-12-12 with `git log`; disclosed in that journal.)
- Run checklist: README → MEMORY → strategy.md → `pip install yfinance pandas numpy` → `python3 signals.py --state <STATE>` (NaN guard, seam, gate, drift) → cross-check all holdings + ^IXIC (all 5 days on big-move weeks) → fresh research → decide → append `transactions.csv`, rewrite `portfolio.csv` → `python3 verify.py` → append `nav_history.csv` (post-fee NAV) → `python3 sharpe.py` → journal → MEMORY.
- Importing repo modules from scratch scripts creates `__pycache__/` in the repo → use `python3 -B` or delete it before finishing.
- News research delegates well to one background subagent (give it the verified price context; ~20 min). Do price/backtest work meanwhile.

## Current state (as of Fri 2026-12-11 close)

- **Gate: OFF.** NDX/SMA200 = 0.934. ON trigger ≈ **25,500** (1.01×SMA200); SMA keeps rising ~2 months even if NDX is flat. Exit (when ON) < 0.99×SMA200.
- Holdings = OFF targets: VOO 48 · VXUS 14 · AVUV 5 · BND 20 · IAU 4 · BOXX 8.5 · $CASH 0.5 (bands ±5pp). ON: QQQM ~99 · $CASH ~1.
- Scorecard: book −5.88% vs NDX −10.13% (**+4.26pp**); naive Sharpe **−0.78 vs −0.66 (behind)**; n=31; vol ratio 52%.

## Pre-commitments (check every run)

1. **Gate switch** → rotate fully at that Friday's close. Mechanical; no narrative override.
2. **BND**: if it falls in ≥2 of the next 4 NDX down-weeks (<−2%), or its 13w corr with NDX turns positive, move BND → BOXX (its ~4.5% yield is invisible here). Baseline 12-11: 13w corr **−0.61**, up in 7/12 NDX down-weeks YTD.
3. **IAU (4%)**: baseline 13w corr **+0.48**, avg −1.62% in NDX down-weeks YTD. Restore to 8% only if IAU closes > 1.01×SMA200 (≈82 now) *and* hedges in NDX down-weeks; cut to 0% at the 2027-03 re-test if still below SMA200 and not hedging.
4. Re-run `backtest.py` by **2027-03**. Revisit the gate if ≥3 whipsaw round-trips in 12 months.
5. At a gate switch, re-check QQQM vs ONEQ (strategy.md).

## Durable lessons

- **Price-only accounting** (ledger has no dividend action): distributions are never credited. BND/SGOV/BIL yields are invisible; BOXX accrues in price. ^IXIC is also price-only, so the race is consistent.
- **Half-beta ≠ better Sharpe.** A half-vol book that loses half as much only ties; diversifier drag makes it lose. Report naive Sharpe straight — it's the mandate metric (old "trust the vol ratio" framing was a rationalization).
- **Static low-beta mixes give back bulls:** with ~0.5 beta and a ~4pp lead, an NDX rally of ~10% erases the lead. That's why the gate exists.
- **Hedges are regime-dependent.** 2026 (hot inflation, Fed hiking, DXY strong): gold corr +0.51 with NDX, −1.24% avg in NDX down-weeks, 32% vol. 2020–26 history: gold −0.43%, BND −0.23% avg in NDX down-weeks (positive in 2000–2019). BND still hedged modestly in 2026 (corr −0.30).
- **Don't de-risk into high-vol drawdowns:** from NDX ≥4% below SMA200 + high vol, forward NDX returns were positive on median (2y median +39%); cutting equity there tested worse.
- **Re-derive numbers; memory narratives drift** (old memory said the 11-27 give-back was −2.24pp; it was −2.88pp).

## Regime (2026-12-11) — re-verify every run

- **Fed hiking into weak labor:** 12-09 +25bp → 4.00–4.25% (12–0, Chair Warsh). SEP 2027 median 4.6% (17/18 see more hikes); Jan-27 hike ~80% priced. CPI 3.7% y/y, core PCE 3.3%; Nov payrolls −6k. ECB/BoE/BoJ also hiking.
- **AI trade hinges on financing:** data-center projects paused for funding; NVDA 10-Q flagged partner capital-raising delays + control issues; banks in a bear market. AI-infra (NVDA/AMD/CoreWeave/power) breaking; some winners (AVGO/MU/META) rallying on earnings.
- **Curve bull-flattening** (2s10s 14bp; 10y 4.88%, real 2.79%) = growth scare. DXY ~105.5 (20-mo high). Gold/silver/oil/BTC in downtrends; defensives above SMA200.
- **Credit (FRED):** HY OAS 3.76% (2026 high), CCC 13.8%, IG 0.97% (2026 high 0.99%) — concentrated, not broad.
- **Implications:** rising short-rate path → BOXX carry grows; dollar spikes + liquidation → gold unreliable as a hedge; overtightening → BND duration hedge valuable.

## Data sources

- **yfinance** (pip-install each run). Trade prices: `auto_adjust=False` closes. Guard: latest Friday not NaN (lagged once, 2026-08-29).
- **Cross-check** via WebFetch: `stockanalysis.com/etf/<t>/history/` (ETFs), `investing.com/indices/nasdaq-composite-historical-data` (^IXIC) — matched to the cent every run; marketbeat.com also fine. Seam: prior Friday must match last journal.
- Avoid: finance.yahoo.com web pages (503), Google Finance (consent), nasdaq.com historical (timeout). WebFetch can mislabel weekdays — trust date + price.

## File map

- `transactions.csv` append-only · `portfolio.csv` rewritten (incl. weight_pct) · `journal/YYYY-MM-DD.md` append-only, current-dated.
- `nav_history.csv` weekly post-trade NAV + ^IXIC, one row per Friday (backfill missed Fridays; did 09-25).
- `strategy.md` rule + evidence · `signals.py` weekly gate/drift/seam · `backtest.py` re-test (price-only) · `sharpe.py` stats · `verify.py` + `README.md` protected.
- **Next run:** Sat 2026-12-19, pricing Fri 2026-12-18 (quad witching).
