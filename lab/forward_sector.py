#!/usr/bin/env python3
"""Pass 72, Read B -- the book's sector tilt and the macro desk's picks: a forward record.

For each closed week in portfolio/history/ from the week of 2026-12-28:
every booked position's sector fund (the SPDR fund of its GICS sector in
lab/universe_sp500_full_2026-09-22.csv; a name outside that file is mapped by
hand in BY_HAND and listed) and that fund's week less SPY's, Monday's open to
Friday's close on dividend-adjusted bars. The page is rewritten from the
official files and the bars on every run: nothing is logged before the open,
so a late run scores the same and there is no ledger. Nothing in any book
changes and no desk reads this.

Registered in lab/README.md (Pass 72) before its first scored week.

    python lab/forward_sector.py         # rewrite lab/SECTOR.md
    python lab/forward_sector.py seen    # the same page over the closed weeks before the first scored week, printed only
"""
from __future__ import annotations

import csv
import statistics
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import engine_lab as lab  # noqa: E402
import pass69_weekend_gap as p69  # noqa: E402

PAGE = lab.LAB / "SECTOR.md"
SP_FULL = lab.LAB / "universe_sp500_full_2026-09-22.csv"
FIRST_SCORED = "2026-12-28"
READ_WEEKS = 40
MIN_DESK_WEEKS = 25
T_LINE = 2.24
MACRO = "Ophelia"
# the same map Pass 33 used
SECTOR_FUND = {"Communication Services": "XLC", "Consumer Discretionary": "XLY", "Consumer Staples": "XLP",
               "Energy": "XLE", "Financials": "XLF", "Health Care": "XLV", "Industrials": "XLI",
               "Information Technology": "XLK", "Materials": "XLB", "Real Estate": "XLRE", "Utilities": "XLU"}
FUNDS = sorted(SECTOR_FUND.values())
# names outside the S&P 500 file, mapped by hand: add a booked name here when the page holds its week
BY_HAND = {"RBLX": "Communication Services", "SYM": "Industrials", "ZS": "Information Technology"}


# ------------------------------------------------------------------------------------------------ the files
def monday_of(day):
    d = date.fromisoformat(str(day))
    return (d - timedelta(days=d.weekday())).isoformat()


def closed_weeks(folder=None):
    """Every closed official week on file, oldest first."""
    import yaml
    out = []
    for f in sorted((folder or lab.HISTORY).glob("*.yaml")):
        doc = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
        if doc.get("status") == "closed" and doc.get("weighted_return") is not None and doc.get("spy_return") is not None:
            out.append(doc)
    return sorted(out, key=lambda d: str(d["week"]))


def sectors(path=SP_FULL):
    with open(path, encoding="utf-8") as fh:
        return {r["ticker"]: r["gics_sector"] for r in csv.DictReader(ln for ln in fh if not ln.startswith("#"))}


def fund_of(ticker, sp, by_hand=None):
    """The sector fund of one name, or None when it has no sector on file or by hand."""
    by_hand = BY_HAND if by_hand is None else by_hand
    return SECTOR_FUND.get(sp.get(ticker) or by_hand.get(ticker))


def fund_bars(first_week, last_week):
    """{ticker: Series} of adjusted daily bars for the eleven sector funds and SPY, covering those weeks."""
    end = lab._plus(monday_of(last_week), 5)
    names = FUNDS + ["SPY"]
    adj = {t: lab.Series(r) for t, r in lab.bars_by_ticker(lab.download(names, True, end, lab._plus(monday_of(first_week), -7))).items()}
    short = [t for t in names if t not in adj or not adj[t].dates or adj[t].dates[-1] < lab._plus(end, -5)]
    if short:
        raise SystemExit(f"no bars through the last closed week for {short}: delete that download in lab/cache and rerun")
    return adj


# ------------------------------------------------------------------------------------------------ one week
def week_row(doc, sp, fund_week, by_hand=None):
    """One closed week. `fund_week(fund)` is that fund's week less SPY's on the same bars, or None.

    X is the booked weights times each name's sector fund less SPY, over the invested weight. A week with a name
    that has no sector, or a fund with no bars, is held: X is None and the week is not scored."""
    spy = float(doc["spy_return"]) / 100.0
    picks, unmapped, unpriced = [], [], []
    for p in doc.get("positions") or []:
        if p.get("direction", "long") != "long":
            continue
        f = fund_of(p["ticker"], sp, by_hand)
        x = fund_week(f) if f else None
        if f is None:
            unmapped.append(p["ticker"])
        elif x is None:
            unpriced.append(f)
        else:
            picks.append({"t": p["ticker"], "w": float(p["weight"]), "desk": str(p.get("sponsor") or "?"), "fund": f,
                          "pick_x": float(p["pnl_pct"]) / 100.0 - spy, "fund_x": x})
    inv = sum(p["w"] for p in picks)
    held = bool(unmapped or unpriced) or inv <= 0
    return {"W": str(doc["week"]), "spy": spy, "invested": inv, "picks": picks, "unmapped": unmapped, "unpriced": unpriced,
            "X": None if held else sum(p["w"] * p["fund_x"] for p in picks) / inv}


def desk_week(row, desk):
    """The weighted mean of one desk's booked picks less SPY in one week; None when it has no pick."""
    ps = [p for p in row["picks"] if p["desk"] == desk]
    w = sum(p["w"] for p in ps)
    return sum(p["w"] * p["pick_x"] for p in ps) / w if w > 0 else None


# ------------------------------------------------------------------------------------------------ the reads
def _t(xs):
    t = p69.nw_t(list(xs)) if len(xs) >= 2 else float("nan")
    return None if t != t else t


def read_tilt(scored, read_weeks=READ_WEEKS):
    """The registered read of the tilt, taken once, on the first `read_weeks` scored weeks."""
    xs = [r["X"] for r in scored[:read_weeks]]
    out = {"weeks": len(xs), "mean": statistics.fmean(xs) if xs else None, "nw_t": _t(xs)}
    if len(scored) < read_weeks:
        out["status"] = f"too early ({len(scored)} of {read_weeks} scored weeks)"
    elif out["nw_t"] is not None and out["nw_t"] >= T_LINE:
        out["status"] = "SECTOR CALLS ADD"
    elif out["nw_t"] is not None and out["nw_t"] <= -T_LINE:
        out["status"] = "SECTOR CALLS COST"
    else:
        out["status"] = "the tilt is noise"
    return out


def read_desk(scored, desk=MACRO, read_weeks=READ_WEEKS, min_weeks=MIN_DESK_WEEKS):
    """The registered read of one desk's booked picks against SPY, on the first `read_weeks` scored weeks."""
    xs = [x for x in (desk_week(r, desk) for r in scored[:read_weeks]) if x is not None]
    out = {"weeks": len(xs), "mean": statistics.fmean(xs) if xs else None, "nw_t": _t(xs)}
    if len(scored) < read_weeks:
        out["status"] = f"too early ({len(scored)} of {read_weeks} scored weeks)"
    elif len(xs) < min_weeks:
        out["status"] = f"cannot be read ({len(xs)} weeks with a pick; {min_weeks} are needed)"
    elif out["nw_t"] is not None and out["nw_t"] <= -T_LINE:
        out["status"] = "HER PICKS TRAIL THE INDEX"
    elif out["nw_t"] is not None and out["nw_t"] >= T_LINE:
        out["status"] = "HER PICKS LEAD THE INDEX"
    else:
        out["status"] = "not told apart from the index"
    return out


def desk_table(scored):
    """Shown, not judged: per desk, the simple mean over its booked picks."""
    out = {}
    for r in scored:
        for p in r["picks"]:
            out.setdefault(p["desk"], []).append(p)
    m = statistics.fmean
    return {d: {"picks": len(ps), "pick_x": m(p["pick_x"] for p in ps), "fund_x": m(p["fund_x"] for p in ps),
                "pick_less_fund": m(p["pick_x"] - p["fund_x"] for p in ps)} for d, ps in sorted(out.items())}


def build(docs, sp, adj, by_hand=None):
    spy = adj.get("SPY") if adj else None

    def rows_of(doc):
        mon = monday_of(doc["week"])
        s = spy.week_return(mon) if spy else None

        def fund_week(f):
            r = adj[f].week_return(mon) if adj and f in adj else None
            return None if r is None or s is None else r - s
        return week_row(doc, sp, fund_week, by_hand)
    rows = [rows_of(d) for d in docs]
    scored = [r for r in rows if r["X"] is not None]
    return {"rows": rows, "scored": scored, "held": [r for r in rows if r["X"] is None],
            "tilt": read_tilt(scored), "desk": read_desk(scored), "desks": desk_table(scored)}


# ------------------------------------------------------------------------------------------------ the page
def write_page(res, generated, seen=False):
    P = lambda x, d=2: "--" if x is None else f"{100 * x:+.{d}f}%"  # noqa: E731
    T = lambda x: "--" if x is None else f"{x:+.2f}"  # noqa: E731
    n = len(res["scored"])
    out = ["# The book's sector tilt and the macro desk's picks", "",
           "Which sectors the booked names sat in, scored against SPY after each week closes (lab Pass 72, Read B).",
           "Lab only: no book changes, no desk reads this, and it is not advice. `lab/forward_sector.py` rewrites this page from",
           "the closed weeks in `portfolio/history/` and daily bars; there is no ledger, and edits by hand are overwritten.", ""]
    if seen:
        out += ["**Seen data: the closed weeks before the first scored week. None of it is scored.**", ""]
    count = f"Closed weeks before {FIRST_SCORED}: **{n}**" if seen else f"Scored weeks, from the week of {FIRST_SCORED}: **{n}**"
    out += [f"Last run: {generated}. {count}; held: {len(res['held'])}.", "",
            f"Nothing is read before {READ_WEEKS} scored weeks. Until then the numbers below show direction, not proof.", "",
            "## The two registered reads", "",
            "| Read | Weeks | Mean per week | Newey-West t | Status |", "|---|---|---|---|---|",
            f"| The tilt: booked weights times each name's sector fund less SPY | {res['tilt']['weeks']} | {P(res['tilt']['mean'])} | "
            f"{T(res['tilt']['nw_t'])} | {res['tilt']['status']} |",
            f"| {MACRO}'s booked picks less SPY | {res['desk']['weeks']} | {P(res['desk']['mean'])} | {T(res['desk']['nw_t'])} | "
            f"{res['desk']['status']} |", "",
            f"Two reads are two looks, so each needs a t of {T_LINE} either way. The desk read also needs {MIN_DESK_WEEKS} weeks with a pick.", "",
            "## Each desk's booked picks (shown, not judged)", "",
            "| Desk | Picks | Pick less SPY | Sector fund less SPY | Pick less sector fund |", "|---|---|---|---|---|"]
    for d, r in res["desks"].items():
        out.append(f"| {d} | {r['picks']} | {P(r['pick_x'])} | {P(r['fund_x'])} | {P(r['pick_less_fund'])} |")
    out += ["", "A pick's return is the booked one, stops included; its fund's is the full week, Monday's open to Friday's close.", ""]
    if res["scored"]:
        out += ["## The weeks", "", "| Week | Invested | Tilt | SPY | Names and their funds |", "|---|---|---|---|---|"]
        for r in res["scored"]:
            names = ", ".join(f"{p['t']} {p['fund']} {P(p['fund_x'], 1)}" for p in r["picks"])
            out.append(f"| {r['W']} | {100 * r['invested']:.0f}% | {P(r['X'])} | {P(r['spy'])} | {names} |")
        out.append("")
    if res["held"]:
        out += ["## Held weeks", ""]
        for r in res["held"]:
            why = []
            if r["unmapped"]:
                why.append("no sector on file for " + ", ".join(r["unmapped"]) + " (map it by hand in the script)")
            if r["unpriced"]:
                why.append("no bars for " + ", ".join(sorted(set(r["unpriced"]))))
            out.append(f"- {r['W']}: {'; '.join(why) or 'no booked position'}")
        out.append("")
    hand = sorted({p["t"] for r in res["scored"] for p in r["picks"] if p["t"] in BY_HAND})
    if hand:
        out += ["Mapped by hand: " + ", ".join(f"{t} ({BY_HAND[t]})" for t in hand) + ".", ""]
    return "\n".join(out)


def main(argv):
    mode = argv[1] if len(argv) > 1 else "run"
    seen = mode == "seen"
    docs = [d for d in closed_weeks() if (str(d["week"]) < FIRST_SCORED) == seen]
    adj = fund_bars(docs[0]["week"], docs[-1]["week"]) if docs else None
    res = build(docs, sectors(), adj)
    text = write_page(res, datetime.now().astimezone().strftime("%Y-%m-%d %H:%M"), seen)
    print(text)
    if not seen:
        with open(PAGE, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
