#!/usr/bin/env python3
"""Pass 72, Read A -- the fired sector line as a block, on 27 years of sector funds.

The stand-in for the desk's line: a fund fires on the first close under its
50-day average after a close at or over it; the line is that day's average,
held fixed; the fund is blocked from the next Monday; the block ends at the
first close back over the line, and a new block needs a new fire. Each week,
the blocked funds' Monday-open to Friday-close return less SPY's is set
against the unblocked funds'. Shown beside it: the 20-, 100- and 200-day
lines, the plain state under the moving 50-day average, and the S&P 500 names
in blocked sectors against the names in unblocked ones (Pass 32's bars).
Prices only: no LLM, no engine.

Registered in lab/README.md (Pass 72) before any run.

    python lab/pass72_sector_block.py
    python lab/pass72_sector_block.py smoke
    python lab/pass72_sector_block.py selftest
"""
from __future__ import annotations

import bisect
import csv
import json
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import engine_lab as lab  # noqa: E402
import pass32_stop_random as p32  # noqa: E402
import pass33_attribution as p33  # noqa: E402
import pass69_weekend_gap as p69  # noqa: E402

ETFS = ["XLB", "XLE", "XLF", "XLI", "XLK", "XLP", "XLU", "XLV", "XLY", "XLRE", "XLC"]
START = "1998-12-01"
END = "2026-12-19"                       # exclusive: bars through 2026-12-18
FIRST_MONDAY = "1999-03-15"
LAST_MONDAY = "2026-12-14"
MAIN = 50
LINES = (20, 50, 100, 200)
ERAS = {"1999-2008": (1999, 2008), "2009-2017": (2009, 2017), "2018-2026": (2018, 2026)}
BUCKETS = (("week 1", 1, 1), ("week 2", 2, 2), ("weeks 3-4", 3, 4), ("weeks 5-8", 5, 8), ("weeks 9-13", 9, 13),
           ("week 14 on", 14, None))
EDGE = 0.0010                            # 0.10 points a week
SP_FULL = lab.LAB / "universe_sp500_full_2026-09-22.csv"
OUT = lab.RESULTS / "pass72_sector_block.json"


# ------------------------------------------------------------------------------------------------ the line
def rolling_mean(xs, n):
    """Mean of the last n values at each index; None before there are n."""
    out, s = [None] * len(xs), 0.0
    for i, x in enumerate(xs):
        s += x
        if i >= n:
            s -= xs[i - n]
        if i >= n - 1:
            out[i] = s / n
    return out


def blocks(closes, n):
    """Every block on one fund's closes: {'fire': index of the firing close, 'line': the average that day,
    'end': index of the first close back over the line, or None if it is still on at the last bar}."""
    ma = rolling_mean(closes, n)
    out, on = [], None
    for i in range(n, len(closes)):
        if on is not None:
            if closes[i] > on["line"]:
                on["end"] = i
                out.append(on)
                on = None
            continue
        if closes[i] < ma[i] and closes[i - 1] >= ma[i - 1]:
            on = {"fire": i, "line": ma[i], "end": None}
    if on is not None:
        out.append(on)
    return out


def block_at(blks, n_bars):
    """For each bar index, the number of the block in force at that close (None when not blocked)."""
    state = [None] * n_bars
    for k, b in enumerate(blks):
        for i in range(b["fire"], b["end"] if b["end"] is not None else n_bars):
            state[i] = k
    return state


def under_state(closes, n):
    """For each bar index: True when the close is under the moving n-day average, None before there are n closes."""
    ma = rolling_mean(closes, n)
    return [None if m is None else c < m for c, m in zip(closes, ma)]


# ------------------------------------------------------------------------------------------------ the weeks
def mondays(first, last):
    out, d = [], first
    while d <= last:
        out.append(d)
        d = lab._plus(d, 7)
    return out


def stat(xs, years=None):
    """Mean, Newey-West t and halves of a weekly series; with `years` (one per value), the mean in each era."""
    if len(xs) < 6:
        return {"weeks": len(xs)}
    half = len(xs) // 2
    out = {"weeks": len(xs), "mean": statistics.fmean(xs), "nw_t": p69.nw_t(list(xs)),
           "halves": [statistics.fmean(xs[:half]), statistics.fmean(xs[half:])]}
    if years is not None:
        out["eras"] = {}
        for name, (a, b) in ERAS.items():
            sel = [x for x, y in zip(xs, years) if a <= y <= b]
            out["eras"][name] = {"weeks": len(sel), "mean": statistics.fmean(sel) if sel else None,
                                 "nw_t": p69.nw_t(sel) if len(sel) >= 6 else None}
    return out


def verdict(mean, nw, era_means):
    if mean <= -EDGE and nw <= -2 and all(m is not None and m < 0 for m in era_means):
        return "the block reads the sector"
    if mean >= EDGE and nw >= 2:
        return "the block is backwards"
    return "the block does not read the sector"


def fund_rows(adj, n, weeks):
    """Per fund and week: target (week less SPY's), the block number in force and the week's place in that block."""
    spy = adj["SPY"]
    rows, all_blocks = {}, {}
    for t in ETFS:
        s = adj[t]
        closes = [r["close"] for r in s.rows]
        blks = blocks(closes, n)
        state = block_at(blks, len(closes))
        all_blocks[t] = blks
        seen = {}
        for W in weeks:
            j = bisect.bisect_left(s.dates, W) - 1
            if j < n:
                continue
            fr, sr = s.week_return(W), spy.week_return(W)
            if fr is None or sr is None:
                continue
            k = state[j]
            if k is not None:
                seen[k] = seen.get(k, 0) + 1
                blks[k].setdefault("first_monday", W)
                blks[k]["mondays"] = seen[k]
            rows[(t, W)] = {"target": fr - sr, "block": k, "week_in_block": seen.get(k) if k is not None else None}
    return rows, all_blocks


def by_week(rows):
    out = {}
    for (t, W), r in rows.items():
        out.setdefault(W, {})[t] = r
    return out


def block_report(adj, all_blocks):
    """Lengths in blocked Mondays, and each finished block's return less SPY's from its first blocked Monday's open
    to the close that ends it."""
    spy = adj["SPY"]
    lengths, open_lengths, whole, none = [], [], [], 0
    longest = None
    for t, blks in all_blocks.items():
        s = adj[t]
        for b in blks:
            m = b.get("mondays", 0)
            if m == 0:
                none += 1
                continue
            if b["end"] is None:
                open_lengths.append(m)
            else:
                lengths.append(m)
                lo = bisect.bisect_left(s.dates, b["first_monday"])
                end_date = s.dates[b["end"]]
                slo = bisect.bisect_left(spy.dates, b["first_monday"])
                shi = bisect.bisect_right(spy.dates, end_date) - 1
                if lo <= b["end"] and slo <= shi:
                    fund = s.rows[b["end"]]["close"] / s.rows[lo]["open"] - 1.0
                    mkt = spy.rows[shi]["close"] / spy.rows[slo]["open"] - 1.0
                    whole.append(fund - mkt)
            if longest is None or m > longest["weeks"]:
                longest = {"fund": t, "weeks": m, "first_monday": b["first_monday"],
                           "ended": s.dates[b["end"]] if b["end"] is not None else None}
    every = lengths + open_lengths
    share = lambda k: sum(1 for x in every if x > k) / len(every) if every else None  # noqa: E731
    return {"blocks": len(every), "never_reached_a_monday": none, "still_on": len(open_lengths),
            "median_weeks": statistics.median(every) if every else None,
            "mean_weeks": statistics.fmean(every) if every else None,
            "share_over_4": share(4), "share_over_8": share(8), "share_over_13": share(13), "share_over_52": share(52),
            "longest": longest,
            "whole_block": {"n": len(whole), "mean": statistics.fmean(whole) if whole else None,
                            "median": statistics.median(whole) if whole else None,
                            "share_negative": sum(1 for x in whole if x < 0) / len(whole) if whole else None}}


def line_read(adj, n, weeks):
    rows, all_blocks = fund_rows(adj, n, weeks)
    wk = by_week(rows)
    order = [W for W in weeks if W in wk]
    xs, ys, blocked_all, free_all = [], [], [], []
    for W in order:
        b = [r["target"] for r in wk[W].values() if r["block"] is not None]
        f = [r["target"] for r in wk[W].values() if r["block"] is None]
        blocked_all += b
        free_all += f
        if b and f:
            xs.append(statistics.fmean(b) - statistics.fmean(f))
            ys.append(int(W[:4]))
    res = stat(xs, ys)
    res.update({"fund_weeks": len(blocked_all) + len(free_all),
                "share_blocked": len(blocked_all) / (len(blocked_all) + len(free_all)),
                "blocked_mean_target": statistics.fmean(blocked_all) if blocked_all else None,
                "unblocked_mean_target": statistics.fmean(free_all) if free_all else None,
                "blocks": block_report(adj, all_blocks)})
    res["by_week_in_block"] = {}
    for label, a, z in BUCKETS:
        bx = []
        for W in order:
            b = [r["target"] for r in wk[W].values()
                 if r["block"] is not None and r["week_in_block"] >= a and (z is None or r["week_in_block"] <= z)]
            f = [r["target"] for r in wk[W].values() if r["block"] is None]
            if b and f:
                bx.append(statistics.fmean(b) - statistics.fmean(f))
        res["by_week_in_block"][label] = stat(bx)
    if "mean" in res:
        res["verdict"] = verdict(res["mean"], res["nw_t"], [e["mean"] for e in res["eras"].values()])
    return res, rows


def state_read(adj, n, weeks):
    """The plain state: under the moving n-day average on the last close before the Monday."""
    spy = adj["SPY"]
    per = {}
    for t in ETFS:
        s = adj[t]
        st = under_state([r["close"] for r in s.rows], n)
        for W in weeks:
            j = bisect.bisect_left(s.dates, W) - 1
            if j < n or st[j] is None:
                continue
            fr, sr = s.week_return(W), spy.week_return(W)
            if fr is None or sr is None:
                continue
            per.setdefault(W, []).append((st[j], fr - sr))
    xs, ys = [], []
    for W in weeks:
        under = [x for u, x in per.get(W, []) if u]
        over = [x for u, x in per.get(W, []) if not u]
        if under and over:
            xs.append(statistics.fmean(under) - statistics.fmean(over))
            ys.append(int(W[:4]))
    res = stat(xs, ys)
    n_all = sum(len(v) for v in per.values())
    res["share_under"] = sum(1 for v in per.values() for u, _ in v if u) / n_all if n_all else None
    return res


# ------------------------------------------------------------------------------------------------ the names
def names_read(rows):
    """S&P 500 names in blocked sectors against names in unblocked ones, on Pass 32's bars (2007 on)."""
    import numpy as np
    with open(SP_FULL, encoding="utf-8") as fh:
        sector = {r["ticker"]: r["gics_sector"] for r in csv.DictReader(ln for ln in fh if not ln.startswith("#"))}
    added = p32.members()
    tickers = sorted(added)
    df = lab.download(tickers + ["SPY"], True, p32.DATA_END, start=p32.DATA_START)
    dates = [x.strftime("%Y-%m-%d") for x in df.index]
    have = set(df.columns.get_level_values(1))
    names = [t for t in tickers if t in have and sector.get(t) in p33.SECTOR_FUND]
    O = df["Open"][names].to_numpy(dtype=float)
    C = df["Close"][names].to_numpy(dtype=float)
    spy_o = df["Open"]["SPY"].to_numpy(dtype=float)
    spy_c = df["Close"]["SPY"].to_numpy(dtype=float)
    sess = [i for i, v in enumerate(spy_c) if v == v]
    sess_dates = [dates[i] for i in sess]
    fund = [p33.SECTOR_FUND[sector[t]] for t in names]
    added_arr = np.array([added[t] or "0000-00-00" for t in names])
    xs, n_blocked, n_free = [], 0, 0
    for W in mondays(p32.FIRST_MONDAY, p32.LAST_MONDAY):
        lo = bisect.bisect_left(sess_dates, W)
        hi = bisect.bisect_right(sess_dates, lab._plus(W, 4))
        if hi - lo < 2:
            continue
        wk = np.array(sess[lo:hi])
        ok = (added_arr < W) & np.isfinite(O[wk]).all(axis=0) & np.isfinite(C[wk]).all(axis=0) & (O[wk] > 0).all(axis=0)
        week_spy = spy_c[wk[-1]] / spy_o[wk[0]] - 1.0
        ex = C[wk[-1]] / O[wk[0]] - 1.0 - week_spy
        b, f = [], []
        for i in np.where(ok)[0]:
            r = rows.get((fund[i], W))
            if r is None:
                continue
            (b if r["block"] is not None else f).append(float(ex[i]))
        if b and f:
            xs.append(statistics.fmean(b) - statistics.fmean(f))
            n_blocked += len(b)
            n_free += len(f)
    res = stat(xs)
    res.update({"names": len(names), "name_weeks_blocked": n_blocked, "name_weeks_unblocked": n_free})
    return res


# ------------------------------------------------------------------------------------------------ the run
def main(smoke=False):
    adj = {t: lab.Series(r) for t, r in lab.bars_by_ticker(lab.download(ETFS + ["SPY"], True, END, START)).items()}
    empty = [t for t in ETFS + ["SPY"] if t not in adj or len(adj[t].dates) < 1000]
    if empty:
        raise SystemExit(f"no bars for {empty}: delete the cached download in lab/cache and rerun")
    print("first bar per fund: " + ", ".join(f"{t} {adj[t].dates[0]}" for t in ETFS) + f"; last bar {adj['SPY'].dates[-1]}")
    weeks = mondays("2018-01-01" if smoke else FIRST_MONDAY, LAST_MONDAY)

    def pct(x, nd=3):
        return "--" if x is None else f"{100 * x:+.{nd}f}%"

    out = {"first_monday": weeks[0], "last_monday": weeks[-1], "last_bar": adj["SPY"].dates[-1], "lines": {}}
    main_rows = None
    for n in LINES:
        res, rows = line_read(adj, n, weeks)
        out["lines"][str(n)] = res
        if n == MAIN:
            main_rows = rows
        b = res["blocks"]
        print(f"\n{n}-day line{' (decisive)' if n == MAIN else ' (shown)'}: {res['weeks']} weeks with both kinds, "
              f"{100 * res['share_blocked']:.1f}% of {res['fund_weeks']} fund-weeks blocked")
        print(f"  blocked less unblocked: {pct(res['mean'])} a week (NW t {res['nw_t']:+.2f}), halves {pct(res['halves'][0])} / "
              f"{pct(res['halves'][1])}; blocked funds {pct(res['blocked_mean_target'])} against SPY, unblocked "
              f"{pct(res['unblocked_mean_target'])}")
        print("  eras: " + "; ".join(f"{k} {pct(v['mean'])} (t {v['nw_t']:+.2f}, {v['weeks']} wk)" for k, v in res["eras"].items()
                                     if v["mean"] is not None and v["nw_t"] is not None))
        print("  by week in block: " + "; ".join(f"{k} {pct(v.get('mean'))} (t {v['nw_t']:+.2f}, {v['weeks']} wk)"
                                                 for k, v in res["by_week_in_block"].items() if "mean" in v))
        print(f"  blocks: {b['blocks']} (and {b['never_reached_a_monday']} that ended before a Monday; {b['still_on']} still on), "
              f"median {b['median_weeks']} weeks, mean {b['mean_weeks']:.1f}; longer than 4 wk {100 * b['share_over_4']:.0f}%, "
              f"8 wk {100 * b['share_over_8']:.0f}%, 13 wk {100 * b['share_over_13']:.0f}%, 52 wk {100 * b['share_over_52']:.0f}%")
        lg, wb = b["longest"], b["whole_block"]
        print(f"  longest: {lg['fund']} {lg['weeks']} weeks from {lg['first_monday']} to {lg['ended'] or 'still on'}; "
              f"whole block less SPY: mean {pct(wb['mean'], 2)}, median {pct(wb['median'], 2)}, "
              f"negative in {100 * wb['share_negative']:.0f}% of {wb['n']}")
        print(f"  -> {res['verdict']}")

    out["verdict"] = out["lines"][str(MAIN)]["verdict"]
    out["state_50"] = state_read(adj, MAIN, weeks)
    s = out["state_50"]
    print(f"\nplain state, under the moving 50-day average (shown): {pct(s['mean'])} a week (NW t {s['nw_t']:+.2f}) over "
          f"{s['weeks']} weeks, halves {pct(s['halves'][0])} / {pct(s['halves'][1])}; {100 * s['share_under']:.1f}% of fund-weeks under")
    if smoke:
        print("\nsmoke: names read skipped, nothing written")
        return
    out["names"] = names_read(main_rows)
    nm = out["names"]
    print(f"\nnames in blocked sectors less names in unblocked ones (shown, {nm['names']} names, 2007 on): {pct(nm['mean'])} a week "
          f"(NW t {nm['nw_t']:+.2f}) over {nm['weeks']} weeks, halves {pct(nm['halves'][0])} / {pct(nm['halves'][1])}")
    print(f"\nverdict on the 50-day block: {out['verdict']}")
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, default=float)
        fh.write("\n")
    print(f"wrote {OUT.relative_to(lab.ROOT)}")


def selftest():
    assert rolling_mean([1, 2, 3, 4], 2) == [None, 1.5, 2.5, 3.5]
    # flat at 10, a drop to 9 fires; the line is that day's 5-day average (9.8); 9.9 ends it; a second drop fires again
    closes = [10.0] * 6 + [9.0, 9.0, 9.5, 9.9, 9.9, 9.9, 9.9, 9.9, 9.0, 9.0]
    blks = blocks(closes, 5)
    assert len(blks) == 2, blks
    assert blks[0]["fire"] == 6 and abs(blks[0]["line"] - 9.8) < 1e-12 and blks[0]["end"] == 9, blks[0]
    assert blks[1]["fire"] == 14 and blks[1]["end"] is None, blks[1]
    st = block_at(blks, len(closes))
    assert st[5] is None and st[6] == 0 and st[8] == 0 and st[9] is None and st[13] is None and st[14] == 1 and st[15] == 1
    # no fire without a close at or over the average first: a series that starts under its average and stays there
    assert blocks([10.0, 10, 10, 10, 10, 9, 8, 7, 6, 5], 5)[0]["fire"] == 5
    assert len(blocks([10.0, 9, 8, 7, 6, 5, 4, 3, 2, 1], 5)) == 0
    assert under_state([1.0, 2, 3, 1], 2) == [None, False, False, True]
    assert verdict(-0.0012, -2.5, [-0.001, -0.002, -0.0005]) == "the block reads the sector"
    assert verdict(-0.0012, -2.5, [-0.001, 0.002, -0.0005]) == "the block does not read the sector"
    assert verdict(-0.0008, -3.0, [-0.001, -0.002, -0.0005]) == "the block does not read the sector"
    assert verdict(0.0012, 2.1, [0.001, -0.002, 0.0005]) == "the block is backwards"
    assert verdict(0.0002, 0.4, [0.001, -0.002, 0.0005]) == "the block does not read the sector"
    assert mondays("2026-12-07", "2026-12-21") == ["2026-12-07", "2026-12-14", "2026-12-21"]
    print("selftest ok")


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if arg == "selftest":
        selftest()
    else:
        main(smoke=arg == "smoke")
