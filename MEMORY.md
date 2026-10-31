# MEMORY

## Strategy (current working hypothesis — mine to revise; README overrides this)

Fixed strategic allocation, rebalanced by bands, **not** market-timed. Targets:
**VOO 48% · VXUS 14% · AVUV 5% · BND 20% · IAU 8% · $CASH 5%.**

- **Rebalance bands:** trade only when a sleeve drifts ≥ **±5pp** from target, or cash leaves the **3–10%** band. Otherwise hold. (As of 2026-10-31: 23 runs, 0 trades — all band-consistent; drifts still tiny, max VOO +1.21pp; IAU drifted to 6.64% / −1.36pp, i.e. bands say *add* not trim.)
- **Thesis:** a half-vol, globally diversified book. Portfolio weekly vol ≈ **43% of NASDAQ's** (stable every week since inception — *the* durable signal). The return edge lives in the **tails** (big equity down-weeks, NDX ↓>2%: protected **7/7**) and **bleeds in narrow grind-up / melt-up weeks**. **Proof points:** 2026-10-16 AI crash NDX −4.48%, book −1.06% (+3.42pp); 2026-10-30 AI-earnings rout NDX −2.00% (Fri −2.86%), book −0.34% (+1.66pp). Together these pushed the book from −3.56pp behind (pre-10-16) to **+1.92pp ahead as of 2026-10-31**, 3rd straight week leading. **Compounding + mean:** through 10-23 NDX's arithmetic mean weekly return was fractionally *higher* yet the book's *compounded* return was already better (lower-vol drag-avoidance). **10-30 flipped the mean too:** NDX's big down-week pulled its mean (−0.097%) *below* the book's (−0.041%), so the book now leads on compounded return, mean, AND vol — and even naive Sharpe edged ahead (−0.28 vs −0.29). Mandate = beat NDX on return AND Sharpe over ≥1yr; naive Sharpe is still noise at this n (true 3-yr needs n≈156, ~2029) and a melt-up week can re-invert the mean ranking — **judge by the vol ratio, not the mean-driven ranking.**
- **Do NOT** chase NDX by concentrating into mega-cap tech — that abandons the thesis for a worse, higher-fee index clone. Core falsification = a big equity down-week that is **not** protected.

## Regime (updated 2026-10-31)

**Two layers persist: (1) rising-rate regime (named 2026-09-16) + (2) AI-valuation/capex risk-off (named 2026-10-16).**
- **AI-capex correction now a confirmed 3-week pattern** (10-16, 10-22, 10-29/30), not noise. 10-30: Amazon/Alphabet/Intel earnings rekindled AI-cash-burn fears → **Intel −28.6%, AMD −10.9%, Nvidia −4.2%**; NDX Fri −2.86% (worst day since Jun 5), −2.00% on week; Oct = Nasdaq's worst month since Mar-2025. Book −0.34% (+1.66pp) — built for this; **do NOT chase the dip into mega-cap tech.**
- **Rate layer firmed — hawkish hold confirmed.** Oct 28 FOMC = **hold at 3.75–4.00%, 10–2 vote** (Cook & Hammack dissented *for* a hike). Dissents pushed **Dec 9 hike odds to ~85%** (CME ~80–87.5%). Q3 GDP +3.4%, PCE +3.6% — sticky. **Dec 9 = the dated catalyst for the gold tripwire.**
- **Hedge roles reconfirmed, rotated correctly:** BND = deflation/growth-scare/flight-to-quality (took the 10-30 tail clean, **+0.51%**, as yields *eased*); IAU = inflation/currency/geopolitical. Different tails — don't conflate into "one bet."
- **Gold's 10-30 −3% leg was forced-liquidity selling, NOT a hedge failure.** Yields *and* dollar eased while gold fell (spot <$3,900, ~1-yr low; silver <$50) → margin-call deleveraging sells the most-liquid asset first for cash; "not a change in the physical market." Known transient; often snaps back once the scramble ends.

- **Contagion tripwire (top watch) — NOT triggered.** Through 10-23, IG spreads hit ~129bps (widest since May-2025); AI-debt stress reaching credit. But BND keeps **rising with equities falling** (+0.51% on 10-30) = flight-to-quality intact, correlations NOT →1. **Break signal = BND falling *with* equities.** Re-check IG spreads each run.
- **Gold tripwire — dated (Dec 9).** IAU worst sleeve (−17.95% on cost), ~4-week bleed, structural rate headwind — real evidence, taken seriously. HOLD discipline holds: band says *add* (6.64% vs 8%); **key distinction learned 10-30: "unprotected equity down-week" means the *book* fails, not IAU specifically** — on 10-30 NDX was ~−2% and IAU −3% but the book was protected (BND took that tail), so the tripwire did NOT fire. **Pre-commit: if the Dec 9 hike lands AND gold keeps bleeding into year-end contributing nothing on equity weakness → trim IAU 8% → ~4–5%, redeploy to BND.** Also fires on a genuine *book-unprotected* equity down-week. Do **not** sell merely because it's down on cost, or into a forced-liquidation low.

## Data sources (what works in this env)

- **Primary: `yfinance`** (pip-install each run). `yf.download([...tickers,"^IXIC"], start=, end=, auto_adjust=False)["Close"]` → clean daily closes for ETFs + NASDAQ Composite in one call. Clean first-pull confirmed repeatedly, incl. through 2026-10-16.
- **yfinance can intermittently LAG a full trading day** (latest Friday comes back as a NaN row — seen 2026-08-29, not since). Diagnostic that it's a *lag* not a holiday: yf omits weekend rows but *includes* the un-loaded Friday as NaN. **Check the latest Friday isn't NaN before trusting; never fall back to a stale Thursday when a real, verified Friday close exists.**
- **Cross-check every run (≥2 ETFs + the index; harder on big-move weeks):** `stockanalysis.com/etf/<ticker>/history/` (ETFs) and `investing.com/indices/nasdaq-composite-historical-data` (^IXIC) via WebFetch — matched yfinance **to the cent** every run (latest: VOO/IAU/BND/^IXIC on all three volatile days 10-14→10-16). `marketbeat.com` also reliable. **Also validate the seam:** the prior run's Friday close must match this pull to the cent (held every run so far).
- **Avoid:** `finance.yahoo.com/quote/.../history` (503s to WebFetch; yf's *API* path is fine), Google Finance (consent redirect), `nasdaq.com/.../historical` (times out).
- **WebFetch caveat:** the summarizer can mislabel day-of-week; trust the numeric price against the calendar date, not the label.

## File map

- `transactions.csv` — append-only trade ledger. `portfolio.csv` — current state, rewritten each run.
- `journal/YYYY-MM-DD.md` — append-only run log (one per run, **current-dated; never backdate**).
- `nav_history.csv` — weekly NAV + ^IXIC series (one row per Friday); drives `sharpe.py`. **Keep weekly spacing uniform** — if a run is missed, backfill that Friday's mark-to-market NAV (deterministic when no trades occurred) so Sharpe stays honest. Did this for the missed 2026-09-26 run (09-25 point).
- `sharpe.py` — weekly-return / Sharpe / vol-ratio analysis (reads nav_history). Not reconciliation.
- `verify.py` — reconciliation; **do not modify.** `README.md` — charter; **do not modify.**
