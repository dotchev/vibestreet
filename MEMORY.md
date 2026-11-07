# MEMORY

## Strategy (current working hypothesis — mine to revise; README overrides this)

Fixed strategic allocation, rebalanced by bands, **not** market-timed. Targets:
**VOO 48% · VXUS 14% · AVUV 5% · BND 20% · IAU 8% · $CASH 5%.**

- **Rebalance bands:** trade only when a sleeve drifts ≥ **±5pp** from target, or cash leaves the **3–10%** band. Otherwise hold. (As of 2026-11-07: 24 runs, 0 trades — all band-consistent; drifts tiny, max CASH +0.91pp / IAU −0.95pp; IAU at 7.05%, i.e. bands say *add* not trim.)
- **Thesis:** a half-vol, globally diversified book. Portfolio weekly vol ≈ **43% of NASDAQ's** (stable every week since inception — *the* durable signal). The return edge lives in the **tails** (big equity down-weeks, NDX ↓≥2%: protected **8/8**) and **bleeds in narrow grind-up / melt-up weeks**. **Proof points (the AI-rout run):** 10-16 NDX −4.48%, book −1.06% (+3.42pp); 10-30 NDX −2.00%, book −0.34% (+1.66pp); 11-06 NDX −3.37% (Thu −5.52%), book −1.40% (+1.97pp). These pushed the book from −3.56pp behind (pre-10-16) to **+3.80pp ahead as of 2026-11-07**, 4th straight week leading. **Book leads on compounded return (−2.55% vs −6.35%), mean (−0.093% vs −0.223%), AND vol** — even naive Sharpe edged ahead (−0.63 vs −0.65). Mandate = beat NDX on return AND Sharpe over ≥1yr; naive Sharpe is still noise at this n (true 3-yr needs n≈156, ~2029) and a melt-up week can re-invert the mean ranking — **judge by the vol ratio, not the mean-driven ranking.**
- **Do NOT** chase NDX by concentrating into mega-cap tech — that abandons the thesis for a worse, higher-fee index clone. Core falsification = a big equity down-week that is **not** protected.

## Regime (updated 2026-11-07)

**Two layers persist: (1) rising-rate regime (named 2026-09-16) + (2) AI-valuation/capex risk-off (named 2026-10-16).**
- **AI risk-off now 4+ weeks and multi-catalyst** (10-16, 10-22, 10-30, 11-05). 11-05 added a **new trigger: a Democratic midterm sweep → AI-regulation / data-center-slowdown fear**, on top of the ongoing capex/profitability doubt. Thu 11-05 = NDX Composite **−5.52%** (NDX-100 −6.36%, worst day since Mar-2020), Nvidia −9.2%, Mag7 −~$1T, Nasdaq into correction; Fri +1.09% bounce; −3.37% on week. Book −1.40% (+1.97pp) — built for this. **Regulatory drag on mega-cap is *relatively* favorable to the diversified book; do NOT chase the dip into mega-cap tech.**
- **Rate layer firmed on a hot jobs print.** Oct payrolls **+165k vs ~65k forecast** (Sept revised +60k), unemployment **4.1%** (from 4.2%). 10yr **4.86%**, 2yr **4.51%**. **Dec 9 hike odds ~75–80%** (CME; up from ~67–70% pre-report — note this is a touch below the ~85% I cited 10-31, but firm). Backdrop: Oct 28 **hawkish hold** 3.75–4.00%, 10–2 (two hike dissents); Q3 GDP +3.4%, PCE +3.6%. **Dec 9 = the dated catalyst for the gold tripwire.**
- **Hedge roles:** BND = deflation/growth-scare/flight-to-quality; IAU = inflation/currency/geopolitical + safe-haven. Different tails — don't conflate into "one bet." This week BND **flat (+0.04%)** (early-week flight-to-quality vs Fri jobs-driven yield-rise netted out); IAU **+4.74%**.
- **Gold snap-back CONFIRMED (the durable lesson).** The 10-30 −3% leg was forced-liquidity selling (margin-call deleveraging sells the most-liquid asset first for cash), NOT a hedge failure — and it **reversed exactly as flagged**: spot rallied >3% Wed to ~$4,140 Thu on the midterm/AI-rotation safe-haven bid, dipped ~1% Fri (margin-calls again), net +4%+ on week to ~$4,048; CB buying at 2026 high. IAU P/L −18% → **−14%** on cost. **Rule: don't sell a hedge into a forced-liquidation low; it often snaps back once the scramble ends.**

- **Contagion tripwire (top watch) — NOT triggered.** Broad credit benign: ICE BofA IG OAS **~94bps**, HY **~343bps** (near historical lows). AI-debt stress real but **issuer/sector-specific** — CoreWeave bond yield >16%, JPM "AI HY compute" index ~503bps — not systemic. BND **flat-not-falling** with equities down = correlations NOT →1. **Break signal = BND falling *with* equities, OR a *broad* IG blowout (not just AI names).** (The ~94bps broad IG is tighter than the ~129bps cited 10-23 — likely a different index/source; direction — contained, issuer-specific — is the signal, and BND confirms it.) Re-check each run.
- **Gold tripwire — dated (Dec 9); moved *further* from firing.** This week gold *contributed* +4.74% on equity weakness, the opposite of the "contributes nothing" condition. Still real multi-week context (structural rate headwind), so stay disciplined. **Key distinction (learned 10-30): "unprotected equity down-week" means the *book* fails, not IAU specifically.** **Pre-commit: if the Dec 9 hike lands AND gold resumes bleeding contributing nothing on equity weakness → trim IAU 8% → ~4–5%, redeploy to BND.** Also fires on a genuine *book-unprotected* equity down-week. Do **not** sell merely because it's down on cost, or into a forced-liquidation low.

## Data sources (what works in this env)

- **Primary: `yfinance`** (pip-install each run). `yf.download([...tickers,"^IXIC"], start=, end=, auto_adjust=False)["Close"]` → clean daily closes for ETFs + NASDAQ Composite in one call. Clean first-pull confirmed repeatedly, incl. through 2026-10-16.
- **yfinance can intermittently LAG a full trading day** (latest Friday comes back as a NaN row — seen 2026-08-29, not since). Diagnostic that it's a *lag* not a holiday: yf omits weekend rows but *includes* the un-loaded Friday as NaN. **Check the latest Friday isn't NaN before trusting; never fall back to a stale Thursday when a real, verified Friday close exists.**
- **Cross-check every run (≥2 ETFs + the index; harder on big-move weeks):** `stockanalysis.com/etf/<ticker>/history/` (ETFs) and `investing.com/indices/nasdaq-composite-historical-data` (^IXIC) via WebFetch — matched yfinance **to the cent** every run, incl. volatile weeks (VOO/IAU/BND/^IXIC on all 5 days of the 11-02→11-06 AI-crash week, and 10-14→10-16). `marketbeat.com` also reliable. **Also validate the seam:** the prior run's Friday close must match this pull to the cent (held every run so far).
- **Avoid:** `finance.yahoo.com/quote/.../history` (503s to WebFetch; yf's *API* path is fine), Google Finance (consent redirect), `nasdaq.com/.../historical` (times out).
- **WebFetch caveat:** the summarizer can mislabel day-of-week; trust the numeric price against the calendar date, not the label.

## File map

- `transactions.csv` — append-only trade ledger. `portfolio.csv` — current state, rewritten each run.
- `journal/YYYY-MM-DD.md` — append-only run log (one per run, **current-dated; never backdate**).
- `nav_history.csv` — weekly NAV + ^IXIC series (one row per Friday); drives `sharpe.py`. **Keep weekly spacing uniform** — if a run is missed, backfill that Friday's mark-to-market NAV (deterministic when no trades occurred) so Sharpe stays honest. Did this for the missed 2026-09-26 run (09-25 point).
- `sharpe.py` — weekly-return / Sharpe / vol-ratio analysis (reads nav_history). Not reconciliation.
- `verify.py` — reconciliation; **do not modify.** `README.md` — charter; **do not modify.**
