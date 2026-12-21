#!/usr/bin/env python3
"""Pass 69 -- the weekend gap: what the Monday-open to Friday-close clock
leaves out. Registered in lab/README.md (Pass 69) before any run.

A week is a calendar week with at least one session. Inside is the first
session's open to the last session's close; the gap is the last session's
close to the next week's first open. Dividend-adjusted daily bars.

    python lab/pass69_weekend_gap.py            # full run, writes lab/results/pass69_weekend_gap.json
    python lab/pass69_weekend_gap.py selftest   # the pure functions only, no network
"""
from __future__ import annotations

import glob
import json
import math
import pickle
import sys
from datetime import date, timedelta
from pathlib import Path

LAB = Path(__file__).resolve().parent
ROOT = LAB.parent
CACHE = LAB / "cache"
OUT = LAB / "results" / "pass69_weekend_gap.json"
END = "2026-07-17"                 # the Friday before the Council's first week
WATCH = ("2026-07-20", "2026-12-18")
SPY_START = "1993-02-01"
FUNDS = ["XLB", "XLE", "XLF", "XLI", "XLK", "XLP", "XLU", "XLV", "XLY", "XLRE", "XLC", "QQQ", "IWM", "DIA"]
NW_LAGS = 4


# ---------------------------------------------------------------- pure

def weeks_of(bars):
    """bars: [(iso date, open, close)] in date order -> one row per calendar
    week: {first, last, open, close}."""
    out = []
    for d, o, c in bars:
        key = date.fromisoformat(d).isocalendar()[:2]
        if out and out[-1]["key"] == key:
            out[-1]["last"], out[-1]["close"] = d, c
        else:
            out.append({"key": key, "first": d, "last": d, "open": o, "close": c})
    return out


def inside_and_gap(weeks):
    """Per week: inside return, and the gap from its close to the next week's
    open (None for the last week)."""
    rows = []
    for i, w in enumerate(weeks):
        gap = weeks[i + 1]["open"] / w["close"] - 1.0 if i + 1 < len(weeks) else None
        rows.append({"first": w["first"], "last": w["last"], "inside": w["close"] / w["open"] - 1.0, "gap": gap,
                     "next_first": weeks[i + 1]["first"] if i + 1 < len(weeks) else None})
    return rows


def mean(xs):
    return sum(xs) / len(xs) if xs else float("nan")


def nw_t(xs, lags=NW_LAGS):
    """t of the mean with a Newey-West (Bartlett) variance."""
    n = len(xs)
    if n < lags + 2:
        return float("nan")
    m = mean(xs)
    e = [x - m for x in xs]
    var = sum(v * v for v in e) / n
    for k in range(1, lags + 1):
        cov = sum(e[i] * e[i - k] for i in range(k, n)) / n
        var += 2.0 * (1.0 - k / (lags + 1.0)) * cov
    return m / math.sqrt(var / n) if var > 0 else float("nan")


def compound(xs):
    v = 1.0
    for x in xs:
        v *= 1.0 + x
    return v - 1.0


def thirds(xs):
    n = len(xs) // 3
    return [xs[:n], xs[n:2 * n], xs[2 * n:]]


def summary(rows):
    gaps = [r["gap"] for r in rows if r["gap"] is not None]
    ins = [r["inside"] for r in rows]
    th = thirds(gaps)
    years = len(rows) / 52.18
    return {"weeks": len(rows), "from": rows[0]["first"], "to": rows[-1]["last"],
            "gap_mean_pct": 100 * mean(gaps), "gap_t": nw_t(gaps), "gap_positive_share": mean([1.0 if g > 0 else 0.0 for g in gaps]),
            "gap_thirds_pct": [100 * mean(t) for t in th], "gap_thirds_all_positive": all(mean(t) > 0 for t in th),
            "gap_thirds_all_negative": all(mean(t) < 0 for t in th),
            "inside_mean_pct": 100 * mean(ins), "inside_t": nw_t(ins),
            "gaps_only_compound_pct": 100 * compound(gaps), "inside_only_compound_pct": 100 * compound(ins),
            "gaps_only_a_year_pct": 100 * ((1 + compound(gaps)) ** (1 / years) - 1),
            "inside_only_a_year_pct": 100 * ((1 + compound(ins)) ** (1 / years) - 1)}


def clean(x):
    """NaN and infinities to None, all the way down, so the file is strict JSON."""
    if isinstance(x, float):
        return x if math.isfinite(x) else None
    if isinstance(x, dict):
        return {k: clean(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [clean(v) for v in x]
    return x


def percentile_of(value, pool):
    return 100.0 * sum(1 for p in pool if p < value) / len(pool) if pool else float("nan")


def verdict(spy, funds):
    pos = sum(1 for f in funds.values() if f["gap_thirds_all_positive"])
    neg = sum(1 for f in funds.values() if f["gap_thirds_all_negative"])
    if spy["gap_t"] >= 2 and spy["gap_thirds_all_positive"] and pos >= 10:
        return "the gap pays", pos, neg
    if spy["gap_t"] <= -2 and spy["gap_thirds_all_negative"] and neg >= 10:
        return "the gap costs", pos, neg
    return "the gap is not a reliable return", pos, neg


# ---------------------------------------------------------------- data

def fetch(tickers, tag):
    """{ticker: [(date, open, close)]}, adjusted, cached under lab/cache."""
    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / f"pass69_{tag}_{date.today().isoformat()}_{len(tickers)}.pkl"
    if path.exists():
        with open(path, "rb") as fh:
            return pickle.load(fh)
    import yfinance as yf
    out = {}
    for t in tickers:
        h = yf.Ticker(t).history(period="max", auto_adjust=True)
        rows = []
        for idx, r in h.iterrows():
            o, c = float(r["Open"]), float(r["Close"])
            if o == o and c == c and o > 0 and c > 0:
                rows.append((idx.date().isoformat(), o, c))
        out[t] = rows
    with open(path, "wb") as fh:
        pickle.dump(out, fh)
    return out


def booked_positions():
    """Every Council and Arena position with its entry and exit dates."""
    import yaml
    out = []
    for p in sorted(glob.glob(str(ROOT / "portfolio" / "history" / "2026-*.yaml"))):
        d = yaml.safe_load(open(p, encoding="utf-8"))
        for pos in d.get("positions") or []:
            if pos.get("entry_date") and d.get("close_date"):
                out.append({"pool": "council", "t": pos["ticker"], "entry": str(pos["entry_date"]), "week_close": str(d["close_date"])})
    for p in sorted(glob.glob(str(ROOT / "arena" / "2026-*.yaml"))):
        d = yaml.safe_load(open(p, encoding="utf-8"))
        if d.get("status") != "closed" or not d.get("exit_date"):
            continue
        for pl in d.get("players") or []:
            for pos in pl.get("picks") or []:
                if pos.get("entry_price"):
                    out.append({"pool": "arena", "t": pos["ticker"], "entry": str(d["entry_date"]), "week_close": str(d["exit_date"])})
    return out


def pick_gaps(positions, bars):
    idx = {t: {d: i for i, (d, _, _) in enumerate(rows)} for t, rows in bars.items()}

    def gap_into(t, day):
        i = idx.get(t, {}).get(day)
        if i is None or i == 0:
            return None
        return bars[t][i][1] / bars[t][i - 1][2] - 1.0

    def gap_after(t, day):
        i = idx.get(t, {}).get(day)
        if i is None or i + 1 >= len(bars[t]):
            return None
        return bars[t][i + 1][1] / bars[t][i][2] - 1.0

    res = {}
    for pool in ("council", "arena", "all"):
        ent, ext = [], []
        for p in positions:
            if pool != "all" and p["pool"] != pool:
                continue
            a, b = gap_into(p["t"], p["entry"]), gap_into("SPY", p["entry"])
            if a is not None and b is not None:
                ent.append(a - b)
            a, b = gap_after(p["t"], p["week_close"]), gap_after("SPY", p["week_close"])
            if a is not None and b is not None:
                ext.append(a - b)
        res[pool] = {"positions": len(ent), "entry_gap_less_spy_pct": 100 * mean(ent), "entry_t": nw_t(ent, 0) if len(ent) > 2 else None,
                     "exit_positions": len(ext), "gap_after_exit_less_spy_pct": 100 * mean(ext),
                     "exit_t": nw_t(ext, 0) if len(ext) > 2 else None}
    return res


# ---------------------------------------------------------------- run

def selftest():
    bars = [("2026-01-05", 100, 101), ("2026-01-09", 101, 102), ("2026-01-12", 104, 103), ("2026-01-16", 103, 106)]
    w = weeks_of(bars)
    assert len(w) == 2 and w[0]["open"] == 100 and w[0]["close"] == 102 and w[1]["first"] == "2026-01-12"
    r = inside_and_gap(w)
    assert abs(r[0]["inside"] - 0.02) < 1e-12 and abs(r[0]["gap"] - (104 / 102 - 1)) < 1e-12 and r[1]["gap"] is None
    assert abs(compound([0.1, 0.1]) - 0.21) < 1e-12
    assert abs(nw_t([1.0, 2.0, 3.0, 2.0, 1.0, 2.0, 3.0, 2.0], 0) - 2.0 / math.sqrt(0.5 / 8)) < 1e-9
    assert percentile_of(5, [1, 2, 3, 4, 6]) == 80.0
    assert clean({"a": [float("nan"), 1.0]}) == {"a": [None, 1.0]}
    print("selftest ok")


def main(argv):
    if len(argv) > 1 and argv[1] == "selftest":
        return selftest()
    selftest()
    bars = fetch(["SPY"] + FUNDS, "funds")
    spy_all = inside_and_gap(weeks_of([b for b in bars["SPY"] if b[0] >= SPY_START]))
    hist = [r for r in spy_all if r["next_first"] is not None and r["next_first"] <= END]
    spy = summary(hist)
    funds = {}
    for f in FUNDS:
        first_full = f"{int(bars[f][0][0][:4]) + 1}-01-01"
        rows = inside_and_gap(weeks_of([b for b in bars[f] if b[0] >= first_full]))
        funds[f] = summary([r for r in rows if r["next_first"] is not None and r["next_first"] <= END])
    v, pos, neg = verdict(spy, funds)

    # Read 3: the watch stretch among every stretch of the same length
    watch = [r for r in spy_all if WATCH[0] <= r["first"] and r["last"] <= WATCH[1]]
    wg = [r["gap"] for r in watch[:-1]]
    wi = [r["inside"] for r in watch]
    n = len(watch)
    pool_gap, pool_diff = [], []
    for i in range(0, len(hist) - n + 1):
        seg = hist[i:i + n]
        g, ins = compound([r["gap"] for r in seg[:-1]]), compound([r["inside"] for r in seg])
        pool_gap.append(g)
        pool_diff.append(g - ins)
    read3 = {"calendar_weeks": n, "gaps": len(wg), "gap_compound_pct": 100 * compound(wg), "inside_compound_pct": 100 * compound(wi),
             "largest_gap_pct": 100 * max(wg), "stretches_compared": len(pool_gap),
             "gap_percentile": percentile_of(compound(wg), pool_gap),
             "gap_less_inside_percentile": percentile_of(compound(wg) - compound(wi), pool_diff),
             "history_gap_compound_median_pct": 100 * sorted(pool_gap)[len(pool_gap) // 2],
             "history_gap_compound_p95_pct": 100 * sorted(pool_gap)[int(0.95 * len(pool_gap))],
             "history_largest_single_gap_pct": 100 * max(r["gap"] for r in hist),
             "history_gaps_of_5pct_or_more": sum(1 for r in hist if r["gap"] >= 0.05)}

    # Read 4: the booked picks' own gaps
    positions = booked_positions()
    names = sorted({p["t"] for p in positions} | {"SPY"})
    pb = fetch(names, "picks")
    read4 = pick_gaps(positions, pb)
    read4["names_without_bars"] = sorted(t for t in names if not pb.get(t))

    out = {"pass": 69, "run": date.today().isoformat(), "end": END, "nw_lags": NW_LAGS, "verdict": v,
           "funds_positive_in_all_thirds": pos, "funds_negative_in_all_thirds": neg,
           "read1_spy": spy, "read2_funds": funds, "read3_watch": read3, "read4_picks": read4}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(clean(out), fh, indent=1, allow_nan=False)
        fh.write("\n")

    def f(x, d=3):
        return "--" if x is None or x != x else f"{x:+.{d}f}"
    print(f"VERDICT: {v}  (funds positive in all thirds {pos}/14, negative {neg}/14)")
    print(f"SPY {spy['from']}..{spy['to']} weeks {spy['weeks']}: gap {f(spy['gap_mean_pct'])}%/wk t {f(spy['gap_t'], 2)} "
          f"positive {spy['gap_positive_share']:.0%} thirds {[round(x, 3) for x in spy['gap_thirds_pct']]}; "
          f"inside {f(spy['inside_mean_pct'])}%/wk t {f(spy['inside_t'], 2)}")
    print(f"  gaps only {spy['gaps_only_compound_pct']:+.0f}% ({spy['gaps_only_a_year_pct']:+.2f}%/yr); "
          f"inside only {spy['inside_only_compound_pct']:+.0f}% ({spy['inside_only_a_year_pct']:+.2f}%/yr)")
    for k, s in funds.items():
        print(f"  {k:5s} {s['from']} wk {s['weeks']:5d} gap {f(s['gap_mean_pct'])} t {f(s['gap_t'], 2)} thirds {[round(x, 3) for x in s['gap_thirds_pct']]} "
              f"inside {f(s['inside_mean_pct'])}")
    print("watch:", json.dumps({k: (round(x, 2) if isinstance(x, float) else x) for k, x in read3.items()}))
    print("picks:", json.dumps({k: ({a: (round(b, 3) if isinstance(b, float) else b) for a, b in x.items()} if isinstance(x, dict) else x)
                                for k, x in read4.items()}))


if __name__ == "__main__":
    main(sys.argv)
