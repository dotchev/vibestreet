# MEMORY

README overrides this file. Strategy rule + evidence: **`strategy.md`**. Re-test tool: `backtest.py`.

## Process guardrails

- **Never run `git` — not even read-only.** Slipped TWICE (12-12, 12-19), both times by reflex in the very first exploratory command, before reading anything. **First command of every run is exactly `cat README.md MEMORY.md`, nothing else.** gitStatus is auto-provided.
- Run checklist: README → MEMORY → strategy.md → `pip install yfinance pandas numpy` → `python3 -B signals.py` (NaN guard, seam vs last nav date, drift) → cross-check holdings + ^IXIC (all days on big-move weeks) → background research subagent (give it verified prices; ~20–25 min) → `python3 -B backtest.py` (~1 min; apply strategy.md change-rule) → decide → append `transactions.csv`, rewrite `portfolio.csv` → `python3 verify.py` → append `nav_history.csv` (post-fee NAV) → `python3 -B sharpe.py` → journal → MEMORY.
- Always `python3 -B` for repo scripts (no `__pycache__` in repo). Scratch work in `/tmp`.

## Current state (as of Fri 2026-12-18 close)

- **Strategy v3 hug** (adopted 12-19): ONEQ 727 (75%) · QQQM 85 (25%) · $CASH 129.07. Rebalance only on ±10pp drift.
- Scorecard: book −4.78% vs ^IXIC −5.18% (**+0.40pp**); naive Sharpe **−0.60 vs −0.25 (behind)**; n=32; vol ratio 50%.
- Both legs win if ^IXIC's next-year arithmetic mean > ~8–9%/yr. Prolonged bear → keep return lead, lose Sharpe (no tested fix).

## Pre-commitments (check every run)

1. Change strategy only per strategy.md rule (alternative ≥10pp better P(both) at +52w AND +104w in BOTH samples + structural reason).
2. Return lead < −1pp → re-test alternatives with the tool; no improvising.
3. Formal review by **2027-03**: incl. research item "any overlay that wins Sharpe in a bear without giving back bull capture?"

## Durable lessons

- **For a both-legs mandate, test the benchmark hug FIRST; lock leads early.** Lower-beta books win the legs in different worlds (return in bears, Sharpe in bulls); a hug wins both together in rising markets. v2 (gate) skipped this test → cost the 12-18 week's lead (+4.26 → +0.40pp).
- **Sharpe arithmetic with history:** our history = more-negative arithmetic mean at half the vol → half-beta can't recover Sharpe in either direction; full beta recovers it when markets rise.
- **Price-only accounting:** distributions never credited (^IXIC is price-only too). Dividend-heavy funds are penalized (VXUS lost $1.529/sh ex-div 12-18; BND ~4%/yr). ONEQ/QQQM ≈ neutral. BOXX accrues T-bill carry in price.
- **Hedges are regime-dependent.** 2026: gold corr +0.4 with NDX (failed), BND −0.6 (worked) — but both fell in a yields-up rally.
- **Don't de-risk into high-vol drawdowns**; crash-stop overlays also tested worse (12-19).
- **Re-derive numbers; memory narratives drift.** Read path-conditional results by episode, not analog-week.

## Regime (2026-12-18) — re-verify every run

- **Fed hiking into a slowdown:** 4.00–4.25% (12-09); Jan-27 hike ~85% priced (CME), Mar ~60%. Core PPI/import prices hot; flash PMI 51.3 (low since Mar), NAHB 24. ECB 2.75%, BoJ 1.50% (both +25bp 12-17/18), BoE hold 4.00%. DXY ~21-month high.
- **AI-financing strain unresolved** (NVDA −50% from Oct high on 12-15; China-smuggling probe; Nscale funding slips to Q1-27). The 12-17 +4.1% was a short squeeze (HF net exposure lowest since 2009); breadth narrow.
- **FRED 12-17:** HY 3.71% (peak 3.91% 12-15), CCC 13.5%, IG 0.99% (= 2026 high), 10y real 2.86%, 2y 4.81%.
- **Yields-up rallies hit bonds + gold together** (12-14→18) — one reason diversifiers failed us.
- BOXX: IRS Notice 2026-62 flags box-spread funds (tax-irrelevant here; closure/flow risk only if reused).
- Next: Q3 GDP + Nov PCE 12-23 8:30 ET; NDX-100 reconstitution effective 12-21.

## Data sources

- **yfinance** (pip-install each run). Trade prices: `auto_adjust=False` closes. Guard: latest row not NaN.
- **Cross-check** via WebFetch: `stockanalysis.com/etf/<t>/history/` (ETFs incl. oneq, qqqm), `investing.com/indices/nasdaq-composite-historical-data` (^IXIC) — matched to the cent every run. stockanalysis dividend pages lag; yfinance `.dividends` is quicker.
- Avoid: finance.yahoo.com pages (503), Google Finance (consent), nasdaq.com historical (timeout).

## Calendar

- **Sat 12-26 run prices Thu 12-24** (1 pm early close; Fri 12-25 closed). **Sat 01-02 run prices Thu 12-31** (Fri 01-01 closed). `nav_history.csv` "friday" column = last trading day of the week.
- QQQM ex-div ~12-21/22 (~$0.33/sh, uncredited — expected).

## File map

- `transactions.csv` append-only · `portfolio.csv` rewritten (incl. weight_pct) · `journal/YYYY-MM-DD.md` append-only, current-dated.
- `nav_history.csv` one row per week (post-trade NAV + ^IXIC). `strategy.md` rule + evidence · `signals.py` seam/drift/context · `backtest.py` hug vs gate vs static re-test (price-only) · `sharpe.py` stats · `verify.py` + `README.md` protected.
