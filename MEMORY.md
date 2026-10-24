# MEMORY

## Strategy (current working hypothesis — mine to revise; README overrides this)

Fixed strategic allocation, rebalanced by bands, **not** market-timed. Targets:
**VOO 48% · VXUS 14% · AVUV 5% · BND 20% · IAU 8% · $CASH 5%.**

- **Rebalance bands:** trade only when a sleeve drifts ≥ **±5pp** from target, or cash leaves the **3–10%** band. Otherwise hold. (As of 2026-10-24: 22 runs, 0 trades — all band-consistent; drifts still tiny, max VOO +1.31pp; IAU drifted to 6.82% / −1.18pp after a −4% week, i.e. bands say *add* not trim.)
- **Thesis:** a half-vol, globally diversified book. Portfolio weekly vol ≈ **44% of NASDAQ's** (stable every week since inception — *the* durable signal). The return edge lives in the **tails** (big equity down-weeks: protected **6/6**) and **bleeds in narrow grind-up / melt-up weeks**. **Proof point 2026-10-16:** AI-led crash, NDX −4.48% (worst week since Apr-2025), book only −1.06% (+3.42pp, best week in series) — that single tail-week erased the entire 5-month since-inception gap (−3.56pp → ahead; **+0.29pp ahead as of 2026-10-24**, 2nd straight week leading). **Compounding proof (new 10-24):** NDX's *arithmetic* mean weekly return is now fractionally higher than the book's, yet the book's *compounded* since-inception return is better — NDX's 2.3× vol creates enough drag that lower-vol compounding wins. That's the half-vol thesis's mechanism, not luck. Mandate = beat NDX on return AND Sharpe over ≥1yr; naive Sharpe is noise at this n (true 3-yr needs n≈156, ~2029) and with tiny negative means its ranking inverts (lower vol makes a negative mean look worse) — judge by the vol ratio, not the mean-driven ranking.
- **Do NOT** chase NDX by concentrating into mega-cap tech — that abandons the thesis for a worse, higher-fee index clone. Core falsification = a big equity down-week that is **not** protected.

## Regime (updated 2026-10-24)

**Two layers persist: (1) rising-rate regime (named 2026-09-16) + (2) AI-valuation/debt risk-off (named 2026-10-16).**
- **Rate layer firmed with a dated catalyst.** Oct 28 FOMC = expected **hold** (~93% odds; funds 3.75–4.00% after Sept hike), but a **25bp hike is now firmly priced for Dec 9.** Regime intact, timing shifted to December. **Dec 9 = the dated catalyst for the gold tripwire below.**
- **Gold −4% week (worst since June), spot below $4,000 first time since mid-July.** Rate-driven: **Brent ~5-month high (Houthi attacks on Saudi)** → inflation fears → higher-for-longer → crushes non-yielding gold; plus tech-selloff margin calls forcing gold liquidation. IAU's known rate-sensitivity in the rising-rate tail — NOT a failure to protect an equity drawdown (NDX was only −0.71%).
- **AI overhang persists, didn't cascade.** Thu 10-22 another AI-spending-fear down day (NDX −2.6%); VIX >20 first time since June; IT+Comm −5%+ in Oct; Energy/Staples/small-cap-value lead the rotation. But week netted −0.71% — volatile grind, not a 10-16 repeat.
- **Hedge roles reconfirmed:** BND = deflation/growth-scare (took this week clean, **+0.54%**); IAU = inflation/currency/geopolitical (bled this week on the rate channel). Different tails — don't conflate into "one bet."

- **Contagion tripwire (top watch) — credit now repricing.** IG spreads to **~129bps on 10-23, widest since May-2025** (from ~86bps 10-01); CCC at multi-year highs. AI-debt stress reaching credit. **NOT triggered: BND rose +0.54%** — Treasury flight-to-quality > IG spread-widening. **Break signal = BND falling *with* equities (correlations → 1).**
- **Gold tripwire — SHARPENED 2026-10-24.** IAU is worst sleeve (−15.4% on cost) and the rate regime is a structural headwind — real multi-week evidence, taken seriously. But HOLD discipline held: band says *add* not trim (IAU 6.82% vs 8%), and selling at a 3-month low on a one-week narrative = the market-timing the strategy forbids. **Pre-commit: if the Dec 9 hike lands AND gold keeps bleeding into year-end contributing nothing on equity weakness → trim IAU 8% → ~4–5%, redeploy to BND (cleaner hedge this regime).** Still also fires on a genuine *unprotected* equity down-week (NDX ↓ >~2% **and** IAU down materially). Do **not** sell merely because it's down on cost.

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
