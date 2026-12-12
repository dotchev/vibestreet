# Strategy v2 — trend-gated benchmark hug (adopted 2026-12-12)

Working hypothesis, not law. Re-test with `python3 backtest.py` at least quarterly (next: by 2027-03).

## Rule (mechanical; `python3 signals.py --state <OFF|ON>` computes it)

| Item | Spec |
|---|---|
| Signal | ^IXIC Friday close ÷ its 200-day SMA (daily closes) |
| OFF → ON | ratio **> 1.01** at a Friday close |
| ON → OFF | ratio **< 0.99** at a Friday close |
| OFF state (NDX downtrend) | VOO 48 · VXUS 14 · AVUV 5 · BND 20 · IAU 4 · BOXX 8.5 · $CASH 0.5 (fee buffer) — bands ±5pp/sleeve |
| ON state (NDX uptrend) | QQQM ~99 · $CASH ~1 (alt: ONEQ = exact Composite tracker; re-check choice at switch time) |
| On a switch | rotate fully at that Friday's close (sells first, whole shares, $2/trade) |

State lives in MEMORY.md. Gate is a pre-commitment: no discretionary override on narrative.

## Why (evidence, 2026-12-12)

- **Static ~0.5-beta mix cannot reliably win on BOTH.** It grows the lead in NDX bear phases but gives back ~half of every bull. 2003–2026, price-only basis: static 6.9% CAGR / Sharpe 0.62 vs NDX 12.9% / 0.71 — loses on *both* long-run. Beat-both in 0% of 3y windows in the 2010s.
- **Gate = diversify while NDX trends down (grow the lead), hug the benchmark while it trends up (lock the lead).** Better than static in every era (2000s, 2010s, 2020s) with either ON instrument (2003–2026: gate+ONEQ 11.3% / SR 0.73; gate+QQQM 12.4% / 0.78).
- **From the 2026-12-12 state** (NDX 6.6% below SMA200, rv20 38%), path-conditional since-inception P(beat both) at +26/52/104/156w: **gate+QQQM 35/53/43/53%** (gate+ONEQ 37/44/49/40%) vs **static 21/18/9/15%**. 2003–2026 unconditional: gate+QQQM 12.4% CAGR / Sharpe 0.78, beat-both in 46% of 3y windows (static 8%).
- **Don't de-risk further in the OFF state:** from high-vol, deep-below-SMA states, NDX forward returns were positive on median (2y median +39%); cutting equity there tested worse.
- Costs: ~2 switches/yr (hysteresis); lag at turns — the accumulated lead pays for it.

## Accounting facts that shape instrument choice

- Ledger is **price-only** (verify.py accepts BUY/SELL only) → distributions are never credited. Benchmark ^IXIC is also price-only, so the race is consistent.
- Prefer instruments whose return shows up **in price**: **BOXX** (box-spread T-bill ETF, ~no distributions; +4.2%/12m in price) for cash-like money. SGOV/BIL are useless here (price ≈ flat; yield paid out).
- **BND's ~4.5% yield is invisible** (price −3.9%/12m). Hold it only for its risk-off hedge value (live corr to NDX −0.30); prefer BOXX if that hedge stops working.
- ON instrument: **QQQM** (NASDAQ-100, ER 0.15%). Price-only, NDX-100 beat the Composite ~+1.6%/yr since 2003; gate+QQQ beat gate+ONEQ in every era (2003+: 12.3% / SR 0.77 vs 11.3% / 0.73; 2020s: 15.3% vs 13.6%, NDX 14.8%). Cost: ~1pp more tracking error. From the 2026-12-12 state the two are a wash on P(both) (QQQM better return-odds, ONEQ better Sharpe-odds). ONEQ (ER 0.21%) tracked ^IXIC within 0.25pp over 2026-05→12.
- **Gate is not a return engine by itself:** 2003+ gate+ONEQ CAGR 11.3% < NDX 12.9%; in OFF weeks no mix beat NDX on average (hit-rate 50% — downtrends contain violent rebounds). Its job is to **preserve a lead** through bull phases at lower vol. OFF-mix composition (diversified vs 50% NDX + 50% T-bill) is a wash historically.

## Caveats

- ~15 independent NDX drawdown episodes since 2000 → differences < ~10pp are noise. Sleeve-weight tweaks (gold 8→4, cash→BOXX) are within noise historically; they rest on regime + accounting logic.
- Weekly Friday-close trading at that same close is slightly optimistic vs reality (same as our paper rules).
- Falsifier: repeated whipsaws (≥3 round-trips in 12 months) that cost more than the lead → revisit buffer/confirmation.
