#!/usr/bin/env python3
"""Pass 70 -- the defensive call: does the regime flag count say anything
about the week that follows? Registered in lab/README.md (Pass 70) before
any run.

Four of the board's eight flags are market prices and are rebuilt here
from daily closes, on the board's wording as of the week ended 2026-12-18:
VIX > 22 (any close over 22 in the week; a full week under clears it),
10Y > 5.00%, WTI > $100 and DXY < 100 on the week's last close.

    python lab/pass70_defensive_call.py            # full run, writes lab/results/pass70_defensive_call.json
    python lab/pass70_defensive_call.py selftest   # the pure functions only, no network
"""
from __future__ import annotations

import glob
import json
import pickle
import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pass69_weekend_gap as p69  # noqa: E402

LAB = Path(__file__).resolve().parent
ROOT = LAB.parent
CACHE = LAB / "cache"
OUT = LAB / "results" / "pass70_defensive_call.json"
END = "2026-07-17"
SERIES = {"vix": "^VIX", "ten": "^TNX", "oil": "CL=F", "dxy": "DX-Y.NYB"}
FLAGS = ["vix", "ten", "oil", "dxy"]
COST = 0.001

# Read A: the regime issues and the count each states. A week with no
# regime issue carries the last count (issue None).
RECORD = [("2026-07-31", 2, 24), ("2026-08-07", 3, 35), ("2026-08-14", 3, None), ("2026-08-21", 3, 62),
          ("2026-08-28", 3, None), ("2026-09-04", 3, 87), ("2026-09-11", 3, None), ("2026-09-18", 2, 106),
          ("2026-09-25", 2, 113), ("2026-10-02", 3, 127), ("2026-10-09", 3, 159), ("2026-10-16", 3, 171),
          ("2026-10-23", 2, 179), ("2026-10-30", 3, 190), ("2026-11-06", 2, 201), ("2026-11-13", 2, 208),
          ("2026-11-20", 2, 223), ("2026-11-27", 2, 240), ("2026-12-04", 3, 251), ("2026-12-11", 2, 269),
          ("2026-12-18", 3, 279)]


# ---------------------------------------------------------------- pure

def flags_for_week(closes):
    """closes: {series: [closes in the week]} -> {flag: bool}, or None when a
    series has no close in the week."""
    if any(not closes.get(k) for k in FLAGS):
        return None
    return {"vix": max(closes["vix"]) > 22.0, "ten": closes["ten"][-1] > 5.0,
            "oil": closes["oil"][-1] > 100.0, "dxy": closes["dxy"][-1] < 100.0}


def split(calls, nxt):
    """Mean following week after defensive weeks and after the rest."""
    d = [r for c, r in zip(calls, nxt) if c]
    o = [r for c, r in zip(calls, nxt) if not c]
    return d, o


def diff_t(calls, nxt):
    """Difference in mean following week (defensive less the rest) and its
    Newey-West t, from the regression of the return on the call."""
    n = len(nxt)
    d, o = split(calls, nxt)
    if len(d) < 5 or len(o) < 5:
        return float("nan"), float("nan")
    p = len(d) / n
    md, mo = p69.mean(d), p69.mean(o)
    # influence terms of (md - mo)
    infl = [((r - md) / p) if c else (-(r - mo) / (1 - p)) for c, r in zip(calls, nxt)]
    var = sum(v * v for v in infl) / n
    for k in range(1, p69.NW_LAGS + 1):
        cov = sum(infl[i] * infl[i - k] for i in range(k, n)) / n
        var += 2.0 * (1.0 - k / (p69.NW_LAGS + 1.0)) * cov
    se = (var / n) ** 0.5
    return md - mo, (md - mo) / se if se > 0 else float("nan")


def curve_stats(rets, years):
    v, peak, dd = 1.0, 1.0, 0.0
    for r in rets:
        v *= 1.0 + r
        peak = max(peak, v)
        dd = min(dd, v / peak - 1.0)
    return {"a_year_pct": 100 * (v ** (1 / years) - 1), "largest_drawdown_pct": 100 * dd, "end_value": v}


def switch_line(calls, nxt):
    """SPY after a trending call, cash after a defensive one; COST on each change."""
    out, prev = [], None
    for c, r in zip(calls, nxt):
        held = not c
        x = r if held else 0.0
        if prev is not None and held != prev:
            x -= COST
        out.append(x)
        prev = held
    return out


def read(calls, nxt, years):
    n = len(nxt)
    d, o = split(calls, nxt)
    diff, t = diff_t(calls, nxt)
    h = n // 2
    d1, _ = diff_t(calls[:h], nxt[:h])
    d2, _ = diff_t(calls[h:], nxt[h:])
    cut = sorted(nxt)[n // 10]
    worst = [c for c, r in zip(calls, nxt) if r <= cut]
    share = len(d) / n
    exposure = 1.0 - share
    sw = curve_stats(switch_line(calls, nxt), years)
    mix = curve_stats([exposure * r for r in nxt], years)
    spy = curve_stats(nxt, years)
    res = {"weeks": n, "defensive_share": share, "after_defensive_pct": 100 * p69.mean(d) if d else None,
           "after_the_rest_pct": 100 * p69.mean(o) if o else None, "difference_pct": 100 * diff, "t": t,
           "halves_difference_pct": [100 * d1, 100 * d2],
           "worst_tenth_share_after_defensive": p69.mean([1.0 if c else 0.0 for c in worst]),
           "switch": sw, "constant_mix": mix, "spy": spy, "average_exposure": exposure,
           "switches": sum(1 for a, b in zip(calls, calls[1:]) if a != b)}
    if share < 0.05:
        res["verdict"] = "cannot be read"
    else:
        reads = diff <= -0.0015 and t <= -2 and d1 < 0 and d2 < 0
        protects = (sw["largest_drawdown_pct"] - mix["largest_drawdown_pct"] >= 6.0
                    and sw["a_year_pct"] >= mix["a_year_pct"] - 1.0)
        res["reads_the_market"], res["protects"] = bool(reads), bool(protects)
        res["verdict"] = " and ".join(x for x, ok in (("reads the market", reads), ("protects", protects)) if ok) or "does not hold"
    return res


# ---------------------------------------------------------------- data

def fetch_closes():
    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / f"pass70_closes_{date.today().isoformat()}.pkl"
    if path.exists():
        with open(path, "rb") as fh:
            return pickle.load(fh)
    import yfinance as yf
    out = {}
    for k, sym in SERIES.items():
        h = yf.Ticker(sym).history(period="max", auto_adjust=True)
        out[k] = [(i.date().isoformat(), float(r["Close"])) for i, r in h.iterrows() if r["Close"] == r["Close"] and r["Close"] > 0]
    with open(path, "wb") as fh:
        pickle.dump(out, fh)
    return out


def build(spy_bars, closes):
    """One row per SPY calendar week with all four flags and the following
    week's close-to-close return."""
    weeks = p69.weeks_of(spy_bars)
    by = {k: {} for k in FLAGS}
    for k in FLAGS:
        for d, c in closes[k]:
            by[k].setdefault(date.fromisoformat(d).isocalendar()[:2], []).append(c)
    rows = []
    for i, w in enumerate(weeks[:-1]):
        fl = flags_for_week({k: by[k].get(w["key"]) for k in FLAGS})
        if fl is None:
            continue
        rows.append({"last": w["last"], "next_last": weeks[i + 1]["last"], "flags": fl, "n": sum(fl.values()),
                     "next": weeks[i + 1]["close"] / w["close"] - 1.0,
                     "next_inside": weeks[i + 1]["close"] / weeks[i + 1]["open"] - 1.0})
    return rows


def record(rows_by_last):
    import yaml
    hist = {}
    for p in sorted(glob.glob(str(ROOT / "portfolio" / "history" / "2026-*.yaml"))):
        d = yaml.safe_load(open(p, encoding="utf-8"))
        hist[str(d["week"])] = d
    out = []
    for friday, n, issue in RECORD:
        f = date.fromisoformat(friday)
        wk = next((hist[(f + timedelta(days=k)).isoformat()] for k in range(1, 8) if (f + timedelta(days=k)).isoformat() in hist), None)
        r = rows_by_last.get(friday)
        if r and date.fromisoformat(r["next_last"]).weekday() != 4:
            r = dict(r, next=None, next_inside=None)      # the following week has not closed: no number
        out.append({"friday": friday, "flags_up": n, "issue": issue, "carried": issue is None, "call": "defensive" if n >= 2 else "trending",
                    "price_flags_up": r["n"] if r else None,
                    "spy_next_close_to_close_pct": 100 * r["next"] if r and r["next"] is not None else None,
                    "spy_next_open_to_close_pct": 100 * r["next_inside"] if r and r["next_inside"] is not None else None,
                    "council_invested": wk.get("total_weight") if wk else None, "council_alpha_pct": wk.get("alpha") if wk else None})
    inv = [(h.get("total_weight"), h.get("spy_return")) for h in hist.values() if h.get("total_weight") is not None and h.get("spy_return") is not None]
    mx, my = p69.mean([a for a, _ in inv]), p69.mean([b for _, b in inv])
    sxy = sum((a - mx) * (b - my) for a, b in inv)
    sxx, syy = sum((a - mx) ** 2 for a, _ in inv), sum((b - my) ** 2 for _, b in inv)
    return out, {"weeks": len(inv), "invested_vs_spy_week_correlation": sxy / (sxx * syy) ** 0.5}


# ---------------------------------------------------------------- run

def selftest():
    assert flags_for_week({"vix": [20, 23, 19], "ten": [4.9, 5.01], "oil": [99.0], "dxy": [100.5]}) == \
        {"vix": True, "ten": True, "oil": False, "dxy": False}
    assert flags_for_week({"vix": [20], "ten": [4.9], "oil": [], "dxy": [99]}) is None
    calls, nxt = [True, False, False, True], [0.05, 0.01, -0.02, 0.03]
    sw = switch_line(calls, nxt)
    assert sw[0] == 0.0 and abs(sw[1] - (0.01 - COST)) < 1e-12 and sw[2] == -0.02 and abs(sw[3] + COST) < 1e-12
    c = curve_stats([0.1, -0.5, 0.1], 1.0)
    assert abs(c["largest_drawdown_pct"] + 50.0) < 1e-9
    d, t = diff_t([True] * 6 + [False] * 6, [0.01] * 3 + [0.03] * 3 + [0.0] * 3 + [0.02] * 3)
    assert abs(d - 0.01) < 1e-12
    print("selftest ok")


def main(argv):
    if len(argv) > 1 and argv[1] == "selftest":
        return selftest()
    selftest()
    p69.selftest()
    spy_bars = p69.fetch(["SPY"], "spy")["SPY"]
    closes = fetch_closes()
    rows_all = build(spy_bars, closes)
    rows = [r for r in rows_all if r["next_last"] <= END]
    years = len(rows) / 52.18
    nxt = [r["next"] for r in rows]
    two = read([r["n"] >= 2 for r in rows], nxt, years)
    one = read([r["n"] >= 1 for r in rows], nxt, years)
    each = {k: read([r["flags"][k] for r in rows], nxt, years) for k in FLAGS}
    final = two if two["verdict"] != "cannot be read" else one
    rec, corr = record({r["last"]: r for r in rows_all})
    counts = {str(n): sum(1 for r in rows if r["n"] == n) for n in range(5)}
    out = {"pass": 70, "run": date.today().isoformat(), "from": rows[0]["last"], "to": rows[-1]["next_last"], "weeks": len(rows),
           "weeks_by_flags_up": counts, "verdict": final["verdict"], "verdict_from": "two or more" if final is two else "one or more",
           "readB_two_or_more": two, "readB_one_or_more": one, "readD_each_flag": each, "readA_record": rec, "readA_exposure": corr}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(p69.clean(out), fh, indent=1, allow_nan=False)
        fh.write("\n")

    def line(name, r):
        a = r["after_defensive_pct"]
        print(f"{name:12s} share {r['defensive_share']:.1%} after def {a if a is None else round(a, 3)} rest {round(r['after_the_rest_pct'], 3)} "
              f"diff {r['difference_pct']:+.3f} t {r['t']:+.2f} halves {[round(x, 3) for x in r['halves_difference_pct']]} "
              f"worst10 {r['worst_tenth_share_after_defensive']:.1%} | switch {r['switch']['a_year_pct']:+.2f}%/yr dd {r['switch']['largest_drawdown_pct']:.1f} "
              f"| mix {r['constant_mix']['a_year_pct']:+.2f} dd {r['constant_mix']['largest_drawdown_pct']:.1f} | switches {r['switches']} -> {r['verdict']}")
    print(f"VERDICT: {out['verdict']} (from the call at {out['verdict_from']}); {out['from']}..{out['to']}, {len(rows)} weeks; flags up: {counts}")
    print(f"SPY {two['spy']['a_year_pct']:+.2f}%/yr dd {two['spy']['largest_drawdown_pct']:.1f}")
    line(">=2", two)
    line(">=1", one)
    for k in FLAGS:
        line(k, each[k])
    print("record:")
    for r in rec:
        print("  ", r)
    print(corr)


if __name__ == "__main__":
    main(sys.argv)
