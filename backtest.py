#!/usr/bin/env python3
"""Re-test the strategy (strategy.md) vs the static mix, on the book's PRICE-ONLY accounting basis.

Why price-only: the ledger has no dividend action (verify.py accepts BUY/SELL only), so the book
earns price return only, as does the ^IXIC benchmark. Proxies: S&P 500 -> ^GSPC, VXUS -> VGTSX,
AVUV -> VISVX, BND -> VBMFX (unadjusted closes), gold -> GC=F spliced into GLD, BOXX -> T-bill
(^IRX) minus 0.19% ER, ONEQ -> ^IXIC minus 0.21% ER, QQQM -> QQQ price (+0.05% ER gap).
Weekly Friday decisions, trade at that close.

Prints (1) unconditional era stats + rolling "beat NDX on BOTH return and Sharpe" rates, and
(2) path-conditional odds: real since-inception history (nav_history.csv) + historical forward
paths from weeks whose NDX state resembled the latest one. ~15 distinct episodes -> treat
differences < ~10pp as noise.  Usage: python3 backtest.py   (needs yfinance, pandas, numpy)
"""
import numpy as np
import pandas as pd
import yfinance as yf

ENTER, EXIT = 1.01, 0.99
MIXES = {  # off-state candidates (weights; remainder = 0%-yield cash)
    "static_old": dict(SPX=.48, INTL=.14, SCV=.05, BND=.20, GOLD=.08),
    "static_new": dict(SPX=.48, INTL=.14, SCV=.05, BND=.20, GOLD=.04, TB=.085),
}


def load():
    t = ["^GSPC", "VGTSX", "VISVX", "VBMFX", "^IXIC", "GLD", "GC=F", "^IRX", "QQQ"]
    px = yf.download(t, start="1998-01-01", auto_adjust=False, progress=False)["Close"]
    g, gc = px["GLD"].copy(), px["GC=F"]
    f = g.first_valid_index()
    g = g.combine_first(gc * g.loc[f] / gc.loc[:f].dropna().iloc[-1])
    ix = px["^IXIC"].dropna()
    w = pd.DataFrame({"SPX": px["^GSPC"], "INTL": px["VGTSX"], "SCV": px["VISVX"], "BND": px["VBMFX"],
                      "GOLD": g, "NDX": px["^IXIC"]}).resample("W-FRI").last().loc["1999-12-31":]
    r = w.pct_change().iloc[1:].fillna(0.0)
    irx = px["^IRX"].ffill().resample("W-FRI").last()
    r["TB"] = (irx.shift(1) / 100 * 7 / 365 - 0.0019 / 52).reindex(r.index).fillna(0)
    r["ONEQ"] = r.NDX - 0.0021 / 52
    r["QQQM"] = px["QQQ"].resample("W-FRI").last().pct_change().reindex(r.index).fillna(0.0) + 0.0005 / 52
    st = pd.DataFrame({"rat": ix / ix.rolling(200).mean(),
                       "rv": ix.pct_change().rolling(20).std() * np.sqrt(252)}).resample("W-FRI").last()
    return r, st.rat.shift(1).reindex(r.index), st.rv.shift(1).reindex(r.index), st


def gate(rat, start=0.0):
    cur, out = start, []
    for x in rat:
        if not np.isnan(x):
            cur = 1.0 if (cur == 0.0 and x > ENTER) else 0.0 if (cur == 1.0 and x < EXIT) else cur
        out.append(cur)
    return np.array(out)


def main():
    r, rat, vol, st = load()
    mix = {k: sum(w * r[a] for a, w in v.items()) for k, v in MIXES.items()}
    on = gate(rat.values, 1.0)
    strat = {"NDX": r.NDX, **mix, **{f"gate_{k}": on * r.ONEQ + (1 - on) * m for k, m in mix.items()},
             "gateQQQM_static_new": on * r.QQQM + (1 - on) * mix["static_new"]}

    def both(x, b, n):
        wins = tot = 0
        for i in range(n, len(x) + 1, 4):
            xs, bs = x.iloc[i - n:i], b.iloc[i - n:i]
            tot += 1
            wins += ((1 + xs).prod() > (1 + bs).prod()) and (xs.mean() / xs.std() > bs.mean() / bs.std())
        return 100 * wins / tot

    for lo, hi in (("2003-03-14", None), ("2010-01-01", "2019-12-31"), ("2020-01-01", None)):
        print(f"\n{lo}..{hi or 'now'}  CAGR / vol / Sharpe(rf=0) / %1y-windows-beat-both / %3y")
        for k, s in strat.items():
            x, b = s.loc[lo:hi], r.NDX.loc[lo:hi]
            print(f"  {k:18} {((1+x).prod()**(52/len(x))-1)*100:6.2f}% {x.std()*52**.5*100:5.1f}% "
                  f"{x.mean()/x.std()*52**.5:5.2f}  {both(x,b,52):4.0f}% {both(x,b,156):4.0f}%")

    nav = pd.read_csv("nav_history.csv")
    bk, nd = nav.portfolio_value.values, nav.ndx.values
    hb, hn = bk[1:] / bk[:-1] - 1, nd[1:] / nd[:-1] - 1
    cb0, cn0 = bk[-1] / 1e5, nd[-1] / nd[0]
    now_rat, now_rv = st.rat.iloc[-1], st.rv.iloc[-1]
    cond = (rat.shift(-1) < now_rat + 0.03) & (rat.shift(-1) > now_rat - 0.03) & (vol.shift(-1) > now_rv * 0.7)
    starts = [i + 1 for i, c in enumerate(cond.values) if c]
    print(f"\nPath-conditional: now NDX/SMA200={now_rat:.3f}, rv20={now_rv:.2f}; similar weeks={len(starts)} "
          f"(years {sorted({r.index[min(i, len(r)-1)].year for i in starts})})")
    for H in (26, 52, 104, 156):
        res, n = {}, 0
        for j in starts:
            if j + H > len(r):
                continue
            n += 1
            g = gate(rat.iloc[j:j + H].values, 1.0 if now_rat > 1 else 0.0)
            fn = r.NDX.iloc[j:j + H].values
            na = np.concatenate([hn, fn])
            srn, cn = na.mean() / na.std(ddof=1), cn0 * np.prod(1 + fn)
            for k, m in mix.items():
                off = m.iloc[j:j + H].values
                for mode, fb in (("static", off), ("gate", g * r.ONEQ.iloc[j:j + H].values + (1 - g) * off),
                                 ("gateQQQM", g * r.QQQM.iloc[j:j + H].values + (1 - g) * off)):
                    ba = np.concatenate([hb, fb])
                    ok_r, ok_s = cb0 * np.prod(1 + fb) > cn, ba.mean() / ba.std(ddof=1) > srn
                    a = res.setdefault(f"{mode}|{k}", [0, 0, 0])
                    a[0] += ok_r; a[1] += ok_s; a[2] += ok_r and ok_s
        print(f"  +{H}w (n={n}) since-inception P(win) return / Sharpe / BOTH")
        for k, a in sorted(res.items()):
            print(f"    {k:20} {a[0]/n*100:4.0f}% {a[1]/n*100:5.0f}% {a[2]/n*100:5.0f}%")


if __name__ == "__main__":
    main()
