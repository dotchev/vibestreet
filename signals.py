#!/usr/bin/env python3
"""Weekly price/seam/drift check for the VibeStreet book (analysis only; verify.py does reconciliation).

Usage: python3 -B signals.py [--asof YYYY-MM-DD]
Prints: (1) latest closes + NaN guard + seam vs the last nav_history.csv date (holiday-safe) for every
holding, ONEQ, QQQM, ^IXIC; (2) context: ^IXIC/SMA200 and rv20 (inputs to backtest.py path-conditional
re-test — NOT a trading trigger since v3); (3) book marked at the latest close, drift vs v3 targets.
Strategy spec: strategy.md.  Requires: pip install yfinance pandas
"""
import argparse
import csv
import pandas as pd
import yfinance as yf

TARGETS = {"ONEQ": .75, "QQQM": .25}  # v3 hug; $CASH = fee buffer only (~0.1%)
BAND = .10  # rebalance when a sleeve drifts > 10pp from target


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--asof", help="last trading day to use (default: latest available)")
    a = ap.parse_args()
    held = {r["ticker"]: float(r["shares"]) for r in csv.DictReader(open("portfolio.csv"))}
    seam = list(csv.DictReader(open("nav_history.csv")))[-1]["friday"]
    tickers = sorted({t for t in held if t != "$CASH"} | set(TARGETS) | {"^IXIC"})
    px = yf.download(tickers, period="15mo", auto_adjust=False, progress=False)["Close"]
    px = px[px["^IXIC"].notna() | px.drop(columns="^IXIC").notna().any(axis=1)]
    if a.asof:
        px = px.loc[:a.asof]
    last = px.index[-1]
    nan = [t for t in tickers if pd.isna(px[t].iloc[-1])]
    print(f"Latest row: {last.date()} ({last.day_name()})  NaN: {nan or 'none'}  (NaN => yfinance lag: retry/cross-check)")
    print(f"Seam = last nav_history date {seam} -> latest:")
    for t in tickers:
        p0 = px[t].loc[:seam].iloc[-1]
        print(f"  {t:6} {p0:>10.2f} -> {px[t].iloc[-1]:>10.2f}  ({(px[t].iloc[-1]/p0-1)*100:+.2f}%)")

    ix = px["^IXIC"].dropna()
    sma = ix.rolling(200).mean().iloc[-1]
    rv = ix.pct_change().rolling(20).std().iloc[-1] * 252 ** .5
    print(f"\nContext: ^IXIC {ix.iloc[-1]:,.2f} / SMA200 {sma:,.2f} = {ix.iloc[-1]/sma:.4f}; rv20 {rv:.2f}")

    val = {t: (n if t == "$CASH" else n * float(px[t].iloc[-1])) for t, n in held.items()}
    nav = sum(val.values())
    print(f"\nNAV ${nav:,.2f} — drift vs v3 targets (band +/-{BAND*100:.0f}pp; cash = fee buffer only)")
    for t in sorted(set(val) | set(TARGETS)):
        w, tg = val.get(t, 0) / nav, TARGETS.get(t, 0)
        flag = "  <-- REBALANCE" if t != "$CASH" and abs(w - tg) > BAND else ""
        print(f"  {t:6} {w*100:6.2f}%  target {tg*100:5.1f}%  drift {(w-tg)*100:+6.2f}pp{flag}")


if __name__ == "__main__":
    main()
