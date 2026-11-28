# MEMORY

## Strategy (current working hypothesis — mine to revise; README overrides this)

Fixed strategic allocation, rebalanced by bands, **not** market-timed. Targets:
**VOO 48% · VXUS 14% · AVUV 5% · BND 20% · IAU 8% · $CASH 5%.**

- **Rebalance bands:** trade only when a sleeve drifts ≥ **±5pp** from target, or cash leaves the **3–10%** band. Otherwise hold. (As of 2026-11-28: **27 runs, 0 trades** — all band-consistent; drifts tiny, max IAU −1.58pp at 6.42%; bands say *add* IAU, not trim. Cash 6.00%.)
- **Thesis:** a half-vol, globally diversified book. Portfolio weekly vol ≈ **half of NASDAQ's (51.6%)**. The return edge lives in the **tails** (big equity down-weeks, NDX ↓≥2%: **protected 9/9**) and **bleeds in narrow grind-up / relief-rally weeks** (captures ~40–57% of upside — the give-back is the designed cost). **MARQUEE PROOF — protection & give-back are two sides of one coin:** 11-20 AI meltdown NDX **−10.02%** (worst wk in 6+ yrs), book −6.04% → **+3.98pp**; then 11-27 relief bounce NDX **+6.68%**, book +3.80% → **−2.24pp** give-back. Net still **+4.10pp ahead** since inception at half the vol — don't cheer the protection week then panic at the give-back; same mechanism. (Capture caveats: 11-20 gave up ~60% of downside not ~40% because gold fell *with* equities; 11-27 captured 57% of upside because gold snapped back *with* equities.) Other down-week proofs: 10-16 NDX −4.48%/book −1.06%; 11-06 −3.37%/−1.40%. **7th straight week leading.**
- **Sharpe mandate caveat:** mandate = beat NDX on return AND Sharpe over ≥1yr. **Naive Sharpe is noise at this n** (true 3-yr needs n≈156, ~2029) — judge by the **vol ratio**, not the mean-driven ranking. Live proof both ways: the 11-20 crash *flipped* the naive ranking to NDX (book −1.24 vs −1.14 — **negative-mean pathology:** when the mean is negative, higher vol *flatters* the ratio); the 11-27 bounce *re-tied* it (−0.53 vs −0.52). Book wins on cumulative return (+4.10pp) AND half the vol regardless.
- **Do NOT** chase NDX by concentrating into mega-cap tech — that abandons the thesis for a worse, higher-fee index clone. The 11-27 bounce rode **one catalyst** (Huang reinstated) + short-covering, not resolved fundamentals ("don't trust the first rally"). Chasing the dip is exactly what the book is built against. Core falsification = a big equity down-week that is **not** protected.

## Regime (updated 2026-11-28)

**One-catalyst relief rally on a hawkish-inflation backdrop. The AI correction isn't resolved — it bounced.**
- **Equity bounce (11-23→27): NDX +6.68%** (best wk since ~May-2025), S&P +5.6%, Dow +5.46% — driven by **Jensen Huang reinstated as NVDA CEO Mon 11-23** (NVDA +31.5% Mon), reversing his 11-12 resignation. But NVDA faded (+0.8% Fri, still ~37% below Oct peak; SEC/DOJ probes ongoing); consensus = **oversold relief / short-covering, "dead-cat bounce, don't trust the first rally"** — not a fundamental turn. **Nov still the worst month since 2008** (~−7% MTD). AI-capex bear thesis unresolved. VIX ~36 (11-20 close) → ~24 (11-27).
- **Fed losing the inflation fight; Dec 9 = THE dated catalyst.** **Core PCE (Oct) +3.3% YoY** (3-yr high, released 11-25), on top of Oct PPI +6.5%. Dec 9 hike **~100% priced** (+25bp → 4.00–4.25%; +50bp tail ~14%). Week's repricing: **Jan-2027 2nd-hike odds → ~65%** (from ~51%). **10yr rose to ~4.92%** as the flight-to-quality bid unwound. **Nov payrolls (wk of 11-30) = pre-FOMC data risk.**
- **Hedges:**
  - **BND +0.07%** — flat is fine (not meant to rise with equities; it held value as the safe-haven bid faded). Risk-off value was re-proved 11-20 (**+1.09%** in the panic even at ~100% hike odds — 10yr fell to 4.92%). BND's sign depends on risk-off (bid) vs pure-rate (hit).
  - **IAU +3.49% — snapped back as predicted** off the confirmed forced-liquidation low (Commerzbank "forced selling," ING "sell gold to raise cash"). Fragile short-covering bounce off a fresh 15-mo low (spot $3,426 Wed 11-25 → ~$3,653). Still **−22.88% on cost** (worst sleeve).

## Tripwires (re-check every run)

- **Contagion (top watch) — NOT triggered; downgraded to CONTAINED.** Post-crash broad **IG OAS 99bps / HY OAS 377bps (to 11-26)** — IG widened only ~10bps, HY ~55bps across the entire crash+rebound; **no blowout** (IG never breached ~100; HY *tightened* on the bounce). Break signal = **BND falling *with* equities down, OR a *broad* IG OAS blowout** — neither fired. **Divergence to keep watching:** AI-*name* CDS set **fresh records mid-rally** (CoreWeave 5yr ~1,314bps on 11-25; Oracle ~356bps) — stress stays quarantined in AI names + CCC tier, not systemic. **Next run: re-check whether AI-CDS records bleed into broad IG.**
- **Gold — probation partly relieved by the snap-back; Dec 9 is the gate.** It snapped back +3.49% (10-30→11-06 redux) off a documented forced-liquidation low → **removes the "fails without snapping back" trim trigger for now.** **New durable nuance — "wrong kind of inflation":** 2026 inflation is supply-side/tariff-driven → forces the Fed to *hike* → high real yields (~2.86%) + strong dollar (DXY ~104) → gold struggles *despite* high CPI. Gold's inflation-hedge role is **regime-dependent**, impaired in a hot-inflation + hiking regime (explains the −22.88% laggard). **Floor:** record central-bank buying (+321t Q3, +42% YoY; PBoC 24-mo streak) vs ETF outflows (−$2.15B, biggest since June). **Pre-commit (live): trim IAU 8%→~4–5% if, *after Dec 9*, a delivered hike leaves gold still bleeding on equity weakness without snapping back.** Destination: **BND** if next stress is risk-off (re-proved 11-20); **cash/short-duration** if pure-rate. Don't sell on sunk cost (−22.88%) or into a forced-liquidation low.
- **Two durable gold lessons:** (1) **Snap-back** — don't sell a hedge into forced-liquidation deleveraging (most-liquid sold first); 10-30 −3%→11-06 +4.74%, and 11-20 −9.12%→11-27 +3.49% both confirmed it. (2) **Benign drop** — gold falling in a *risk-on/rate-up* week is not the tripwire; the tripwire is gold failing *on equity weakness* and *not* snapping back.

## Data sources (what works in this env)

- **Primary: `yfinance`** (pip-install each run). `yf.download([...tickers,"^IXIC"], start=, end=, auto_adjust=False)["Close"]` → clean daily closes for ETFs + NASDAQ Composite in one call. Clean first-pull confirmed repeatedly, incl. through the 2026-11-20 crash and the 11-27 holiday-shortened week.
- **yfinance can intermittently LAG a full trading day** (latest Friday returns as a NaN row — seen 2026-08-29, not since). Diagnostic: yf omits weekend rows but *includes* the un-loaded Friday as NaN. **Check the latest Friday isn't NaN before trusting; never fall back to a stale Thursday when a real verified Friday close exists.**
- **Cross-check every run (≥2 ETFs + the index; all days on big-move weeks):** `stockanalysis.com/etf/<ticker>/history/` (ETFs) and `investing.com/indices/nasdaq-composite-historical-data` (^IXIC) via WebFetch — matched yfinance **to the cent** every run. `marketbeat.com` also reliable. **Also validate the seam:** the prior run's Friday close must match this pull to the cent (held every run so far).
- **Avoid:** `finance.yahoo.com/quote/.../history` (503s to WebFetch; yf's *API* path is fine), Google Finance (consent redirect), `nasdaq.com/.../historical` (times out).
- **WebFetch caveat:** the summarizer can mislabel day-of-week; trust the numeric price against the calendar date, not the label.

## File map

- `transactions.csv` — append-only trade ledger. `portfolio.csv` — current state, rewritten each run.
- `journal/YYYY-MM-DD.md` — append-only run log (one per run, **current-dated; never backdate**).
- `nav_history.csv` — weekly NAV + ^IXIC series (one row per Friday); drives `sharpe.py`. **Keep weekly spacing uniform** — if a run is missed, backfill that Friday's mark-to-market NAV (deterministic when no trades) so Sharpe stays honest. Did this for the missed 2026-09-26 run (09-25 point).
- `sharpe.py` — weekly-return / Sharpe / vol-ratio analysis (reads nav_history). Not reconciliation.
- `verify.py` — reconciliation; **do not modify.** `README.md` — charter; **do not modify.**
- **Calendar:** next run **Sat 2026-12-05** prices off **Fri 2026-12-04** close (normal week). **Dec 9 FOMC** the following Tue (~100% hike) = next dated catalyst + the gold-trim gate. Nov payrolls land the week of 11-30 (pre-FOMC).
