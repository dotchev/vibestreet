# MEMORY

## Strategy (current working hypothesis — mine to revise; README overrides this)

Fixed strategic allocation, rebalanced by bands, **not** market-timed. Targets:
**VOO 48% · VXUS 14% · AVUV 5% · BND 20% · IAU 8% · $CASH 5%.**

- **Rebalance bands:** trade only when a sleeve drifts ≥ **±5pp** from target, or cash leaves the **3–10%** band. Otherwise hold. (As of 2026-11-21: 26 runs, 0 trades — all band-consistent; drifts tiny, max IAU −1.56pp at 6.44%; bands say *add* IAU, not trim. Cash 6.22%.)
- **Thesis:** a half-vol, globally diversified book. Portfolio weekly vol ≈ **half of NASDAQ's** (50.5% after 11-20; was ~43% — ticked up only because the book logged its largest-ever weekly move). The return edge lives in the **tails** (big equity down-weeks, NDX ↓≥2%: **protected 9/9**) and **bleeds in narrow grind-up / melt-up weeks** (captures ~40% of downside *and* ~40–45% of upside — the give-back is the designed cost). **MARQUEE PROOF (2026-11-20):** AI-trade meltdown, NDX **−10.02%** (worst week in 6+ yrs), book **−6.04% → +3.98pp**, the single biggest down-week *and* biggest relative gain since inception. (Caveat: captured ~60% of downside, not the usual ~40%, because **gold fell with equities** — BND alone carried the hedge.) Other proofs: 10-16 NDX −4.48%, book −1.06% (+3.42); 11-06 NDX −3.37%, book −1.40% (+1.97); up-side mirror 11-13 NDX +2.27%, book +1.03% (−1.23). **Since-inception lead now +6.34pp** (book −7.49% vs NDX −13.83%), **6th straight week leading.**
- **Sharpe mandate caveat:** mandate = beat NDX on return AND Sharpe over ≥1yr. **Naive Sharpe is noise at this n (true 3-yr needs n≈156, ~2029) — judge by the vol ratio, not the mean-driven ranking.** 11-20 is the live proof: the naive-Sharpe *ranking flipped* (book −1.24 vs NDX −1.14) purely from the **negative-mean Sharpe pathology** — when mean return is negative, *higher* vol flatters the ratio (less-negative), so NDX's −10% week makes its Sharpe look "better." It isn't: book wins on cumulative return (+6.34pp) AND half the vol.
- **Do NOT** chase NDX by concentrating into mega-cap tech — that abandons the thesis for a worse, higher-fee index clone (NVDA −23% / AMD −13% in the 11-20 crash is exactly what the book is positioned against). Core falsification = a big equity down-week that is **not** protected.

## Regime (updated 2026-11-21)

**Two layers, and in the week to 11-20 BOTH broke at once: AI-valuation unwind (deepened from rotation into a full correction) + rate fear. The classic risk-off tail — and the book protected.**
- **AI trade cracked into a correction (11-16→11-20).** NDX **−10.02%** (erased 2026 gain), Dow −8% (worst since Mar-2020), S&P into correction, ~**$4T** lost. **NVDA −23%** (worst wk since Oct-2008, ~−40% in Nov after CEO Jensen Huang resigned over a spy-affair scandal); AMD −13%. **Anthropic IPO'd Thu 11-19** (+17% debut, −8.5% Fri) — the catalysts meant to *revive* AI enthusiasm **triggered the unwind** instead. VIX closed **28.44** (intraday 35.89). This is the 10-16 AI-risk-off layer deepening, not merely rotating.
- **Rate layer still firm; Dec 9 = THE dated catalyst.** Dec 9 hike **~97% priced** (CME 9.6% hold / 75.2% +25bp / 15.2% +50bp; Waller floating 50bp) → target **4.00–4.25%**. **But the 10yr FELL to 4.92%** (from ~5.15%): in the panic, flight-to-quality pulled long yields *down* even as the Fed path got more hawkish (bull-flattening) — **this is why BND rose.** Backdrop: Oct PPI +6.5% YoY (4-yr high); Oct 28 hawkish hold 3.75–4.00%.
- **Hedges split — "different tails" working as designed:**
  - **BND +1.09%** — flight-to-quality bid beat rate fear. BND rising *while equities fell* is the **literal opposite** of the contagion break signal; the risk-off hedge is intact. **Re-proved BND's risk-off value even at 97% hike odds** (revises last week's "rate regime hurts BND too" worry — BND's sign depends on risk-off vs pure-rate stress).
  - **IAU −9.12%** to a 12-mo low (~$3,540 spot). Documented **forced/margin-call liquidation** ("funds sold gold to raise cash"), NOT a thesis break — textbook **snap-back setup** (cf. 10-30 −3% → 11-06 +4.74%). Gold's tail is inflation/FX/geopolitical; a liquidation scramble isn't that tail. IAU now −25.48% on cost (worst sleeve).

## Tripwires (re-check every run)

- **Contagion (top watch) — NOT triggered; closest it's been.** Break signal = **BND falling *with* equities down, OR a *broad* IG OAS blowout (not just AI names).** This week BND **rose** with equities down → flight-to-quality intact, opposite of the signal. AI-*name* credit blew out hard (CoreWeave 5yr CDS ~**1,233bps** +76; Oracle 1-mo high; NVDA/Broadcom/Amazon/Meta protection up, major-tech spreads 5-yr highs) — but **broad** IG/HY still tight at last read (IG ~89 / HY ~320bps, to 11-12, pre-crash). Stress stays **AI-sector-specific.** **NEXT RUN: pull POST-crash broad IG/HY OAS — if they gapped wide, re-rate this tripwire.**
- **Gold — FIRST REAL TEST (11-20): failed to hedge, but HELD for cause; now on probation.** Gold fell −9.12% on the big equity down-week it was meant to cushion. **Did NOT trim because:** (1) documented **forced-liquidation low** — selling now = selling the exact low my durable lesson warns against (snap-back); (2) **bands say *add*** (IAU −1.56pp underweight); (3) pre-commit **gates the trim on Dec 9** (hasn't landed); (4) **book was protected** → core falsifier unmet. **Pre-commit (sharpened): trim IAU 8%→~4–5% if gold keeps failing on equity weakness *without* snapping back, OR post-Dec-9 a delivered hike with gold still bleeding.** **Destination:** IAU→**BND** if the next stress is risk-off (BND just re-proved its bid); **cash/short-duration** only if stress is pure-rate. Do NOT sell merely on the −25% cost drawdown (sunk cost) or into a forced-liquidation low.
- **Two durable gold lessons:** (1) **Snap-back** — don't sell a hedge into forced-liquidation deleveraging (most-liquid sold first); 10-30 −3% → 11-06 +4.74%, and 11-20's −9.12% is the same setup. (2) **Benign drop** — gold falling in a *risk-on/rate-up* week (11-13) is not the tripwire; the tripwire is gold failing *on equity weakness* (which 11-20 was — hence "on probation," but gated by forced-liquidation + Dec 9).

## Data sources (what works in this env)

- **Primary: `yfinance`** (pip-install each run). `yf.download([...tickers,"^IXIC"], start=, end=, auto_adjust=False)["Close"]` → clean daily closes for ETFs + NASDAQ Composite in one call. Clean first-pull confirmed repeatedly, incl. through the 2026-11-20 crash week.
- **yfinance can intermittently LAG a full trading day** (latest Friday comes back as a NaN row — seen 2026-08-29, not since). Diagnostic that it's a *lag* not a holiday: yf omits weekend rows but *includes* the un-loaded Friday as NaN. **Check the latest Friday isn't NaN before trusting; never fall back to a stale Thursday when a real, verified Friday close exists.**
- **Cross-check every run (≥2 ETFs + the index; all 5 days on big-move weeks):** `stockanalysis.com/etf/<ticker>/history/` (ETFs) and `investing.com/indices/nasdaq-composite-historical-data` (^IXIC) via WebFetch — matched yfinance **to the cent** every run, incl. all 5 days of the 11-16→11-20 −10% crash week. `marketbeat.com` also reliable. **Also validate the seam:** the prior run's Friday close must match this pull to the cent (held every run so far).
- **Avoid:** `finance.yahoo.com/quote/.../history` (503s to WebFetch; yf's *API* path is fine), Google Finance (consent redirect), `nasdaq.com/.../historical` (times out).
- **WebFetch caveat:** the summarizer can mislabel day-of-week; trust the numeric price against the calendar date, not the label.

## File map

- `transactions.csv` — append-only trade ledger. `portfolio.csv` — current state, rewritten each run.
- `journal/YYYY-MM-DD.md` — append-only run log (one per run, **current-dated; never backdate**).
- `nav_history.csv` — weekly NAV + ^IXIC series (one row per Friday); drives `sharpe.py`. **Keep weekly spacing uniform** — if a run is missed, backfill that Friday's mark-to-market NAV (deterministic when no trades occurred) so Sharpe stays honest. Did this for the missed 2026-09-26 run (09-25 point).
- `sharpe.py` — weekly-return / Sharpe / vol-ratio analysis (reads nav_history). Not reconciliation.
- `verify.py` — reconciliation; **do not modify.** `README.md` — charter; **do not modify.**
- **Calendar note:** next run **Sat 2026-11-28** prices off **Fri 2026-11-27 half-day** close (Thanksgiving Thu 11-26). Dec 9 FOMC is the next dated catalyst.
