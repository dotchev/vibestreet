#!/usr/bin/env python3
"""Re-test the strategy (strategy.md) on the book's PRICE-ONLY basis: hug vs old gate vs static mix.

Why price-only: the ledger has no dividend action (verify.py: BUY/SELL only); ^IXIC is a price index too.
Proxies: ONEQ = actual ONEQ price (2003-10+), before that ^IXIC - 0.21%/yr ER; QQQM = QQQ price + 0.05%/yr;
static mix: ^GSPC, VGTSX, VISVX, VBMFX (unadjusted), gold (GC=F spliced into GLD), T-bill (^IRX - 0.19% ER).
Weekly Friday decisions, trade at that close.

Prints (1) unconditional era stats + % of rolling 1y/3y windows beating ^IXIC on BOTH return and Sharpe;
(2) path-conditional odds: real since-inception history (nav_history.csv) + historical forward paths from
weeks whose ^IXIC state (ratio to SMA200 +/-0.03, rv20 > 0.7x) resembles the latest row. Full sample and
2004+ (actual ONEQ). ~10-15 independent episodes -> treat differences < ~10pp as noise; weigh by episode.
Usage: python3 -B backtest.py   (needs yfinance, pandas, numpy; ~1 min)
"""
import numpy as np
import pandas as pd
import yfinance as yf

STATIC = dict(SPX=.48, INTL=.14, SCV=.05, BND=.20, GOLD=.04, TB=.085)  # retired v2 OFF mix (comparator)
SPLITS = (1.0, .75, .5, 0.0)  # ONEQ share of the hug (rest QQQM); live = .75


def load():
    t = ["^GSPC", "VGTSX", "VISVX", "VBMFX", "^IXIC", "GLD", "GC=F", "^IRX", "QQQ", "ONEQ"]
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
    oq = px["ONEQ"].resample("W-FRI").last().pct_change().reindex(r.index)
    r["ONEQ"] = oq.where(oq.notna(), r.NDX - 0.0021 / 52)
    r["QQQM"] = px["QQQ"].resample("W-FRI").last().pct_change().reindex(r.index).fillna(0.0) + 0.0005 / 52
    r["STATIC"] = sum(wt * r[a] for a, wt in STATIC.items())
    st = pd.DataFrame({"rat": ix / ix.rolling(200).mean(),
                       "rv": ix.pct_change().rolling(20).std() * np.sqrt(252)}).resample("W-FRI").last()
    return r, st.rat.shift(1).reindex(r.index), st.rv.shift(1).reindex(r.index), st


def gate(rat, start=0.0, enter=1.01, exit_=0.99):
    cur, out = start, []
    for x in rat:
        if not np.isnan(x):
            cur = 1.0 if (cur == 0.0 and x > enter) else 0.0 if (cur == 1.0 and x < exit_) else cur
        out.append(cur)
    return np.array(out)


def cands(r, rat, j, H, start):
    Q, O, S = (r[c].iloc[j:j + H].values for c in ("QQQM", "ONEQ", "STATIC"))
    g = gate(rat.iloc[j:j + H].values, start)
    out = {f"hug O{int(w * 100)}/Q{int(100 - w * 100)}": w * O + (1 - w) * Q for w in SPLITS}
    out["old gate|static"] = g * Q + (1 - g) * S
    out["static"] = S
    return out


def main():
    r, rat, vol, st = load()
    on = gate(rat.values, 1.0)
    strat = {"NDX": r.NDX, "QQQM100": r.QQQM, "ONEQ100": r.ONEQ, "hug O75/Q25": .75 * r.ONEQ + .25 * r.QQQM,
             "old gate|static": on * r.QQQM + (1 - on) * r.STATIC, "static": r.STATIC}

    def both(x, b, n):
        wins = tot = 0
        for i in range(n, len(x) + 1, 4):
            xs, bs = x.iloc[i - n:i], b.iloc[i - n:i]
            tot += 1
            wins += ((1 + xs).prod() > (1 + bs).prod()) and (xs.mean() / xs.std() > bs.mean() / bs.std())
        return 100 * wins / tot

    for lo, hi in (("2000-01-07", None), ("2003-03-14", None), ("2010-01-01", "2019-12-31"), ("2020-01-01", None)):
        print(f"\n{lo}..{hi or 'now'}  CAGR / vol / Sharpe(rf=0) / %1y-windows-beat-both / %3y")
        for k, s in strat.items():
            x, b = s.loc[lo:hi], r.NDX.loc[lo:hi]
            print(f"  {k:16} {((1+x).prod()**(52/len(x))-1)*100:6.2f}% {x.std()*52**.5*100:5.1f}% "
                  f"{x.mean()/x.std()*52**.5:5.2f}  {both(x,b,52):4.0f}% {both(x,b,156):4.0f}%")

    nav = pd.read_csv("nav_history.csv")
    bk, nd = nav.portfolio_value.values, nav.ndx.values
    hb, hn = bk[1:] / bk[:-1] - 1, nd[1:] / nd[:-1] - 1
    cb0, cn0 = bk[-1] / 1e5, nd[-1] / nd[0]
    asof = pd.Timestamp(nav.friday.iloc[-1])
    now_rat, now_rv = st.rat.loc[:asof].iloc[-1], st.rv.loc[:asof].iloc[-1]
    cond = (rat.shift(-1) < now_rat + 0.03) & (rat.shift(-1) > now_rat - 0.03) & (vol.shift(-1) > now_rv * 0.7)
    allst = [i + 1 for i, c in enumerate(cond.values) if c]
    print(f"\nPath-conditional as of {asof.date()}: ^IXIC/SMA200={now_rat:.3f}, rv20={now_rv:.2f}; "
          f"history n={len(hb)} weeks; book {cb0-1:+.2%} vs NDX {cn0-1:+.2%}")
    for label, starts in (("FULL 2000+", allst), ("2004+ (actual ONEQ)", [j for j in allst if j < len(r) and r.index[j].year >= 2004])):
        print(f"\n {label}: {len(starts)} analog weeks, years {sorted({r.index[min(j, len(r)-1)].year for j in starts})}")
        for H in (26, 52, 104, 156):
            res, n = {}, 0
            for j in starts:
                if j + H > len(r):
                    continue
                n += 1
                fn = r.NDX.iloc[j:j + H].values
                na = np.concatenate([hn, fn])
                srn, cn = na.mean() / na.std(ddof=1), cn0 * np.prod(1 + fn)
                for k, fb in cands(r, rat, j, H, 1.0 if now_rat > 1.01 else 0.0).items():
                    ba = np.concatenate([hb, fb])
                    ok_r, ok_s = cb0 * np.prod(1 + fb) > cn, ba.mean() / ba.std(ddof=1) > srn
                    a = res.setdefault(k, [0, 0, 0])
                    a[0] += ok_r; a[1] += ok_s; a[2] += ok_r and ok_s
            if n:
                print(f"  +{H:3}w (n={n:2}) P(BOTH) [P(return)/P(Sharpe)]:  " +
                      "  ".join(f"{k} {a[2]/n*100:3.0f}% [{a[0]/n*100:.0f}/{a[1]/n*100:.0f}]" for k, a in res.items()))


if __name__ == "__main__":
    main()
