#!/usr/bin/env python3
"""Weekly signal + drift check for the VibeStreet book (analysis only; verify.py does reconciliation).

Usage: python3 signals.py [--friday YYYY-MM-DD] [--state OFF|ON]
  --state = trend state recorded in MEMORY.md from the previous run (hysteresis needs it).

Prints: (1) latest closes, NaN guard, and the prior-Friday seam for every holding + ^IXIC;
(2) the NDX trend-gate (Friday close vs 200-day SMA, +/-1% hysteresis); (3) the portfolio
marked at the latest close, with drift vs the target weights of the active state.
Strategy spec and evidence: strategy.md.  Requires: pip install yfinance pandas
"""
import argparse
import csv
import yfinance as yf

# Target weights by trend state (see strategy.md). $CASH = fee buffer.
TARGETS = {
    "OFF": {"VOO": .48, "VXUS": .14, "AVUV": .05, "BND": .20, "IAU": .04, "BOXX": .085, "$CASH": .005},
    "ON":  {"QQQM": .99, "$CASH": .01},
}
ENTER, EXIT = 1.01, 0.99  # hysteresis around the 200-day SMA


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--friday", help="last trading day to use (default: latest available)")
    ap.add_argument("--state", default="OFF", choices=["OFF", "ON"])
    ap.add_argument("--portfolio", default="portfolio.csv")
    a = ap.parse_args()

    rows = list(csv.DictReader(open(a.portfolio)))
    held = {r["ticker"]: float(r["shares"]) for r in rows}
    tickers = sorted({t for t in held if t != "$CASH"} | {"QQQM", "BOXX", "^IXIC"})
    px = yf.download(tickers, period="15mo", auto_adjust=False, progress=False)["Close"]
    if a.friday:
        px = px.loc[:a.friday]
    last = px.index[-1]
    nan = [t for t in tickers if px[t].isna().iloc[-1]]
    print(f"Latest row: {last.date()}  NaN: {nan or 'none'}  (if NaN: yfinance lag — retry/cross-check)")
    print(f"Prior-week seam ({px.index[-6].date()}) vs latest:")
    for t in tickers:
        print(f"  {t:6} {px[t].iloc[-6]:>10.2f} -> {px[t].iloc[-1]:>10.2f}  ({(px[t].iloc[-1]/px[t].iloc[-6]-1)*100:+.2f}%)")

    ix = px["^IXIC"].dropna()
    sma = ix.rolling(200).mean().iloc[-1]
    ratio = ix.iloc[-1] / sma
    new = a.state
    if a.state == "OFF" and ratio > ENTER:
        new = "ON"
    elif a.state == "ON" and ratio < EXIT:
        new = "OFF"
    print(f"\nNDX trend gate: close {ix.iloc[-1]:,.2f} / SMA200 {sma:,.2f} = {ratio:.4f}"
          f"  | enter>{ENTER} ({sma*ENTER:,.0f}) exit<{EXIT} ({sma*EXIT:,.0f})")
    print(f"State: {a.state} -> {new}" + ("   *** SWITCH — rotate to the new state's targets ***" if new != a.state else ""))

    val = {t: (n if t == "$CASH" else n * float(px[t].iloc[-1])) for t, n in held.items()}
    nav = sum(val.values())
    tgt = TARGETS[new]
    print(f"\nNAV ${nav:,.2f} — drift vs {new} targets (band: +/-5pp per sleeve; cash = fee buffer only)")
    for t in sorted(set(val) | set(tgt)):
        w = val.get(t, 0) / nav
        print(f"  {t:6} {w*100:6.2f}%  target {tgt.get(t, 0)*100:5.1f}%  drift {(w-tgt.get(t, 0))*100:+6.2f}pp")


if __name__ == "__main__":
    main()
