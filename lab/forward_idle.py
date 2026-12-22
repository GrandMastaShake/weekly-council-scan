#!/usr/bin/env python3
"""Pass 71, Read B -- idle money on the official book: three lines, forward.

For each closed week in portfolio/history/ from the week of 2026-12-28:

    as booked               weighted_return
    cash in SPY             as booked plus cash_weight times spy_return
    cash and stops in SPY   that, plus, for each position whose exit_reason is
                            stop_loss, its weight times (1 + its pnl_pct) times
                            SPY's return from the close of its exit_date to the
                            week's last close

The page is rewritten from the official files and SPY's daily bars on every
run: nothing is logged before the open, so a late run scores the same and
there is no ledger. Nothing in any book changes and no desk reads this.

Registered in lab/README.md (Pass 71) before its first scored week.

    python lab/forward_idle.py           # rewrite lab/IDLE.md
    python lab/forward_idle.py seen      # the same page over the closed weeks before the first scored week, printed only
"""
from __future__ import annotations

import bisect
import statistics
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import engine_lab as lab  # noqa: E402
import forward_sector as fsec  # noqa: E402
import pass69_weekend_gap as p69  # noqa: E402

PAGE = lab.LAB / "IDLE.md"
FIRST_SCORED = fsec.FIRST_SCORED
READ_WEEKS = 40
MIN_SD = 0.01          # one point of cash share
T_LINE = 2.0
LINES = (("booked", "As booked"), ("cash_spy", "Cash in SPY"), ("cash_stops_spy", "Cash and stops in SPY"))


# ------------------------------------------------------------------------------------------------ one week
def spy_after(spy, exit_date, last_day):
    """SPY from the close of `exit_date` to the last close on or before `last_day`: zero when the stop filled on the
    week's last session, None when `exit_date` has no bar or lies after `last_day`."""
    i = bisect.bisect_left(spy.dates, exit_date)
    j = bisect.bisect_right(spy.dates, last_day) - 1
    if i >= len(spy.dates) or spy.dates[i] != exit_date or j < i:
        return None
    return spy.rows[j]["close"] / spy.rows[i]["close"] - 1.0


def week_lines(doc, after):
    """One closed week's three lines, as fractions. `after(exit_date)` is SPY's return from that close to the week's
    last close, or None when it cannot be priced; the third line is then None for the week."""
    spy = float(doc["spy_return"]) / 100.0
    booked = float(doc["weighted_return"]) / 100.0
    positions = doc.get("positions") or []
    cash = doc.get("cash_weight")
    cash = float(cash) if cash is not None else max(0.0, 1.0 - sum(float(p["weight"]) for p in positions))
    stops, unpriced, add = [], [], 0.0
    for p in positions:
        if p.get("exit_reason") != "stop_loss":
            continue
        g = after(str(p["exit_date"]))
        if g is None:
            unpriced.append(p["ticker"])
            continue
        kept = float(p["weight"]) * (1.0 + float(p["pnl_pct"]) / 100.0)
        stops.append({"t": p["ticker"], "exit_date": str(p["exit_date"]), "kept": kept, "spy_after": g})
        add += kept * g
    return {"W": str(doc["week"]), "spy": spy, "cash": cash, "booked": booked, "cash_spy": booked + cash * spy,
            "cash_stops_spy": None if unpriced else booked + cash * spy + add, "stops": stops, "unpriced": unpriced}


# ------------------------------------------------------------------------------------------------ the lines
def track(xs):
    """(cumulative return, largest drawdown) of weekly returns, compounded."""
    v, peak, dd = 1.0, 1.0, 0.0
    for x in xs:
        v *= 1.0 + x
        peak = max(peak, v)
        dd = min(dd, v / peak - 1.0)
    return v - 1.0, dd


def line_summary(weeks, key):
    rows = [w for w in weeks if w[key] is not None]
    cum, dd = track([w[key] for w in rows])
    up, down = [w for w in rows if w["spy"] > 0], [w for w in rows if w["spy"] <= 0]
    return {"weeks": len(rows), "cum": cum, "drawdown": dd,
            "mean_vs_spy": statistics.fmean(w[key] - w["spy"] for w in rows) if rows else None,
            "up": len(up), "beat_up": sum(1 for w in up if w[key] > w["spy"]),
            "down": len(down), "beat_down": sum(1 for w in down if w[key] > w["spy"])}


def timing(weeks, read_weeks=READ_WEEKS):
    """The registered read, taken once on the first `read_weeks` scored weeks: T = (mean cash - cash) x SPY's week,
    what the changing sleeve earned over a sleeve of the same average size that never changed."""
    use = weeks[:read_weeks]
    out = {"weeks": len(use), "mean_cash": None, "sd_cash": None, "mean": None, "nw_t": None}
    if use:
        cbar = statistics.fmean(w["cash"] for w in use)
        ts = [(cbar - w["cash"]) * w["spy"] for w in use]
        t = p69.nw_t(ts)
        out.update(mean_cash=cbar, sd_cash=statistics.stdev(w["cash"] for w in use) if len(use) > 1 else 0.0,
                   mean=statistics.fmean(ts), nw_t=None if t != t else t)
    if len(weeks) < read_weeks:
        out["status"] = f"too early ({len(weeks)} of {read_weeks} scored weeks)"
    elif out["sd_cash"] < MIN_SD:
        out["status"] = "cannot be read (the sleeve moved by less than one point)"
    elif out["mean"] > 0 and out["nw_t"] is not None and out["nw_t"] >= T_LINE:
        out["status"] = "THE SLEEVE TIMES THE MARKET"
    else:
        out["status"] = "the sleeve does not time the market"
    return out


def build(docs, spy):
    weeks = []
    for d in docs:
        last = lab._plus(fsec.monday_of(d["week"]), 4)
        weeks.append(week_lines(d, lambda day, last=last: spy_after(spy, day, last) if spy else None))
    stops = [dict(s, W=w["W"]) for w in weeks for s in w["stops"]]
    return {"weeks": weeks, "lines": {k: line_summary(weeks, k) for k, _ in LINES}, "timing": timing(weeks),
            "spy": line_summary(weeks, "spy"), "stops": stops}


# ------------------------------------------------------------------------------------------------ the page
def write_page(res, generated, seen=False):
    P = lambda x, d=2: "--" if x is None else f"{100 * x:+.{d}f}%"  # noqa: E731
    T = lambda x: "--" if x is None else f"{x:+.2f}"  # noqa: E731
    S = lambda x, unit: "--" if x is None else f"{100 * x:.1f}{unit}"  # noqa: E731
    n, tm = len(res["weeks"]), res["timing"]
    out = ["# Idle money: the cash sleeve and the stops' proceeds, in SPY", "",
           "The official book beside the same book with its idle money in SPY, scored after each week closes (lab Pass 71, Read B).",
           "Lab only: no book changes, no desk reads this, and it is not advice. `lab/forward_idle.py` rewrites this page from",
           "the closed weeks in `portfolio/history/` and SPY's daily bars; there is no ledger, and edits by hand are overwritten.", ""]
    if seen:
        out += ["**Seen data: the closed weeks before the first scored week. None of it is scored.**", ""]
    count = f"Closed weeks before {FIRST_SCORED}: **{n}**" if seen else f"Scored weeks, from the week of {FIRST_SCORED}: **{n}**"
    out += [f"Last run: {generated}. {count}.", "",
            f"Nothing is read before {READ_WEEKS} scored weeks. Until then the numbers below show direction, not proof.", "",
            "## The three lines", "",
            "| Line | Weeks | Cumulative | Largest drawdown | Mean week against SPY | Beat SPY when it rose | Beat SPY when it fell |",
            "|---|---|---|---|---|---|---|"]
    for key, label in LINES:
        r = res["lines"][key]
        out.append(f"| {label} | {r['weeks']} | {P(r['cum'])} | {P(r['drawdown'])} | {P(r['mean_vs_spy'])} | "
                   f"{r['beat_up']} of {r['up']} | {r['beat_down']} of {r['down']} |")
    s = res["spy"]
    out += [f"| SPY | {s['weeks']} | {P(s['cum'])} | {P(s['drawdown'])} | | | |", "",
            "Cash earns zero in the first line. The second puts the week's cash share in SPY for the week. The third also puts",
            "what a fired stop left into SPY, from the close of the day it fired to the week's last close.", "",
            "## The registered read: the sleeve's timing", "",
            "| Weeks | Mean cash share | Its standard deviation | Mean of T per week | Newey-West t | Status |", "|---|---|---|---|---|---|",
            f"| {tm['weeks']} | {S(tm['mean_cash'], '%')} | {S(tm['sd_cash'], ' points')} | {P(tm['mean'], 3)} | {T(tm['nw_t'])} | {tm['status']} |", "",
            "T is (the mean cash share less the week's) times SPY's week: what the changing sleeve earned over a sleeve of the same",
            f"average size that never changed. The sleeve times the market at a mean above zero with a t of {T_LINE:.0f} or more; a sleeve",
            "that moved by less than one point cannot be read.", "",
            "## Shown, not judged", ""]
    b, c, k = res["lines"]["booked"], res["lines"]["cash_spy"], res["lines"]["cash_stops_spy"]
    out.append(f"- The sleeve itself: cash in SPY less as booked is {P(None if not n else c['cum'] - b['cum'])} cumulative. Its sign is the market's.")
    st = res["stops"]
    if st:
        out.append(f"- The Council's own stops: {len(st)} fired; SPY from the stop's close to the week's last close averaged "
                   f"{P(statistics.fmean(x['spy_after'] for x in st))}, above zero in {sum(1 for x in st if x['spy_after'] > 0)}; "
                   f"cash and stops in SPY less cash in SPY is {P(k['cum'] - c['cum'])} cumulative.")
    else:
        out.append("- The Council's own stops: none fired in the scored weeks.")
    out.append("")
    if res["weeks"]:
        out += ["## The weeks", "", "| Week | Cash | SPY | As booked | Cash in SPY | Cash and stops in SPY | Stops (SPY after) |", "|---|---|---|---|---|---|---|"]
        for w in res["weeks"]:
            stops = ", ".join(f"{x['t']} {x['exit_date'][5:]} {P(x['spy_after'])}" for x in w["stops"])
            if w["unpriced"]:
                stops = (stops + "; " if stops else "") + "no SPY bar for " + ", ".join(w["unpriced"])
            out.append(f"| {w['W']} | {100 * w['cash']:.1f}% | {P(w['spy'])} | {P(w['booked'])} | {P(w['cash_spy'])} | "
                       f"{P(w['cash_stops_spy'])} | {stops} |")
        out.append("")
    return "\n".join(out)


def main(argv):
    mode = argv[1] if len(argv) > 1 else "run"
    seen = mode == "seen"
    docs = [d for d in fsec.closed_weeks() if (str(d["week"]) < FIRST_SCORED) == seen]
    spy = fsec.fund_bars(docs[0]["week"], docs[-1]["week"])["SPY"] if docs else None
    res = build(docs, spy)
    text = write_page(res, datetime.now().astimezone().strftime("%Y-%m-%d %H:%M"), seen)
    print(text)
    if not seen:
        with open(PAGE, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
