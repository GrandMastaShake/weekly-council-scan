#!/usr/bin/env python3
"""Pass 73 -- the exposure dial: three graded risk dials on SPY against the
same cash held steadily. Registered in lab/README.md (Pass 73) before any run.

    python lab/pass73_exposure_dial.py            # full run, writes lab/results/pass73_exposure_dial.json
    python lab/pass73_exposure_dial.py selftest   # the pure functions only, no network
"""
from __future__ import annotations

import glob
import json
import pickle
import sys
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

LAB = Path(__file__).resolve().parent
CACHE = LAB / "cache"
OUT = LAB / "results" / "pass73_exposure_dial.json"
END = "2026-07-17"
COST, BAND, NW_LAGS, MIN_SHIFT, WEEKS_YEAR = 0.001, 0.05, 4, 26, 52.18

VOL = {"kind": "vol", "target": 0.15, "days": 20}
CURVE = {"kind": "curve", "lo": 0.90, "hi": 1.00, "floor": 0.50}
TREND = {"kind": "trend", "months": 10}
PRIMARY = {"vol target": VOL, "vix curve": CURVE, "ten-month trend": TREND}
NEIGHBORS = {
    "vol target": [dict(VOL, target=0.12), dict(VOL, target=0.18), dict(VOL, days=10), dict(VOL, days=60)],
    "vix curve": [dict(CURVE, lo=0.85, hi=0.95), dict(CURVE, lo=0.95, hi=1.05), dict(CURVE, floor=0.25), dict(CURVE, floor=0.75)],
    "ten-month trend": [dict(TREND, months=m) for m in (8, 9, 11, 12)]}


# ---------------------------------------------------------------- pure

def grid(index):
    """[(read day, entry day)]: a week's last session, the next week's first."""
    out = []
    for a, b in zip(index[:-1], index[1:]):
        if a.isocalendar()[:2] != b.isocalendar()[:2]:
            out.append((a, b))
    return out


def targets(spec, g, spy, vix, vix3m):
    """The exposure each read asks for, on data through the read day; NaN
    before the dial has its history."""
    if spec["kind"] == "vol":
        v = spy.pct_change().rolling(spec["days"]).std() * 252 ** 0.5
        return np.array([min(1.0, spec["target"] / v[a]) if v[a] == v[a] else np.nan for a, _ in g])
    if spec["kind"] == "curve":
        r = (vix / vix3m).dropna()
        out = []
        for a, _ in g:
            x = r.get(a, np.nan)
            out.append(np.nan if x != x else float(np.interp(x, [spec["lo"], spec["hi"]], [1.0, spec["floor"]])))
        return np.array(out)
    m = spy.groupby(spy.index.to_period("M")).last()
    on = (m > m.rolling(spec["months"]).mean()).where(m.rolling(spec["months"]).mean().notna())
    # the last month that is over before the entry day
    return np.array([float(on.get(b.to_period("M") - 1, np.nan)) for _, b in g])


def held(want, band):
    """What is held: the target is taken only when it is `band` or more away."""
    out, h = [], None
    for w in want:
        if h is None or abs(w - h) >= band - 1e-12:
            h = w
        out.append(h)
    return np.array(out)


def dial_returns(e, r, c):
    moved = np.abs(np.diff(e, prepend=e[0]))
    return e * r + (1 - e) * c - COST * moved


def mix_returns(x, r, c):
    return x * r + (1 - x) * c


def drawdown(x):
    v = np.concatenate([[1.0], np.cumprod(1 + x)])
    return 100 * float((v / np.maximum.accumulate(v) - 1).min())


def a_year(x):
    return 100 * float(np.prod(1 + x) ** (WEEKS_YEAR / len(x)) - 1)


def nw_t(d):
    n, e = len(d), d - d.mean()
    var = (e @ e) / n
    for k in range(1, NW_LAGS + 1):
        var += 2 * (1 - k / (NW_LAGS + 1)) * (e[k:] @ e[:-k]) / n
    return float(d.mean() / (var / n) ** 0.5) if var > 0 else float("nan")


def matched(sd, r, c):
    """The steady SPY share whose weekly deviation is `sd`."""
    lo, hi = 0.0, 1.5
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if mix_returns(mid, r, c).std() < sd else (lo, mid)
    return (lo + hi) / 2


def stats(x):
    return {"a_year_pct": a_year(x), "weekly_sd_pct": 100 * float(x.std()), "largest_drawdown_pct": drawdown(x)}


def judge(e, r, c):
    x, h = dial_returns(e, r, c), len(r) // 2
    avg = float(e.mean())
    a = mix_returns(avg, r, c)
    share = matched(x.std(), r, c)
    b = mix_returns(share, r, c)
    d, t = x - b, nw_t(x - b)
    shifts = [drawdown(dial_returns(np.roll(e, k), r, c)) for k in range(MIN_SHIFT, len(e) - MIN_SHIFT + 1)]
    beat = float(np.mean([drawdown(x) > s for s in shifts]))
    halves = [(drawdown(x[s]), drawdown(b[s])) for s in (slice(0, h), slice(h, None))]
    earns = t >= 2.4 and d[:h].mean() > 0 and d[h:].mean() > 0
    clauses = {"six_points_shallower_than_mix_a": drawdown(x) - drawdown(a) >= 6.0,
               "return_within_a_point_of_mix_a": a_year(x) >= a_year(a) - 1.0,
               "shallower_than_mix_b_each_half": all(p > q for p, q in halves),
               "shallower_than_95pct_of_shifts": beat >= 0.95}
    protects = all(clauses.values())
    return {"weeks": len(r), "average_exposure": avg, "turnover_a_year": float(np.abs(np.diff(e)).sum() * WEEKS_YEAR / len(e)),
            "dial": stats(x), "mix_a_same_cash": stats(a), "mix_b_share": share, "mix_b_same_deviation": stats(b),
            "spy": stats(r), "vs_mix_b_weekly_pct": 100 * float(d.mean()), "t": t,
            "vs_mix_b_halves_pct": [100 * float(d[:h].mean()), 100 * float(d[h:].mean())],
            "half_drawdowns_dial_mix_b": halves, "share_of_shifts_beaten_on_drawdown": beat,
            "earns": bool(earns), "protects": bool(protects), "clauses": {k: bool(v) for k, v in clauses.items()},
            "verdict": " and ".join(n for n, ok in (("earns", earns), ("protects", protects)) if ok) or "does not hold"}


# ---------------------------------------------------------------- data

def fetch():
    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / f"pass73_{date.today().isoformat()}.pkl"
    if path.exists():
        return pickle.loads(path.read_bytes())
    import yfinance as yf
    out = {}
    for t in ("SPY", "^VIX", "^VIX3M", "^IRX"):
        d = yf.Ticker(t).history(period="max", auto_adjust=True)
        d.index = pd.DatetimeIndex([i.date() for i in d.index])
        out[t] = d[d["Close"] > 0][["Open", "Close"]]
    path.write_bytes(pickle.dumps(out))
    return out


def table(bars):
    """Every completed week: read day, entry day, SPY's open-to-open return
    and the bill's return over the same days."""
    spy, irx = bars["SPY"], bars["^IRX"]["Close"]
    g = grid(spy.index)
    r = np.array([spy["Open"][g[i + 1][1]] / spy["Open"][g[i][1]] - 1 for i in range(len(g) - 1)])
    y = np.array([float(irx[:a].iloc[-1]) / 100 for a, _ in g[:-1]])
    days = np.array([(g[i + 1][1] - g[i][1]).days for i in range(len(g) - 1)])
    return g, r, y * days / 365.0


def window(spec, bars, g, r, c, since=None):
    n = len(r)
    want = targets(spec, g[:n], bars["SPY"]["Close"], bars["^VIX"]["Close"], bars["^VIX3M"]["Close"])
    entry = np.array([b.date().isoformat() for _, b in g[:n]])
    ok = (entry <= END) & (entry >= (since or "0"))
    first = int(np.argmax(ok & ~np.isnan(want)))
    ok[:first] = False
    w = pd.Series(want).ffill().to_numpy()[ok]           # a missing print keeps the last read
    return held(w, 0.0 if spec["kind"] == "trend" else BAND), r[ok], c[ok], entry[ok], int(np.isnan(want[ok]).sum())


def council(bars, g):
    import yaml
    entry = {b.date().isoformat(): i for i, (_, b) in enumerate(g)}
    hist = []
    for p in sorted(glob.glob(str(LAB.parent / "portfolio" / "history" / "2026-*.yaml"))):
        with open(p, encoding="utf-8") as fh:
            d = yaml.safe_load(fh)
        if str(d["week"]) in entry:
            hist.append((entry[str(d["week"])], d["weighted_return"]))
    out = {"weeks": len(hist), "book_sum_pct": sum(x for _, x in hist)}
    for name, spec in PRIMARY.items():
        w = targets(spec, g, bars["SPY"]["Close"], bars["^VIX"]["Close"], bars["^VIX3M"]["Close"])
        e = held(pd.Series(w).ffill().dropna().to_numpy(), 0.0 if spec["kind"] == "trend" else BAND)
        e = np.concatenate([np.full(len(w) - len(e), np.nan), e])
        ex = np.array([e[i] for i, _ in hist])
        b = np.array([x for _, x in hist])
        out[name] = {"average_exposure": float(ex.mean()), "dialled_sum_pct": float((ex * b).sum()),
                     "same_cash_sum_pct": float((ex.mean() * b).sum())}
    return out


# ---------------------------------------------------------------- run

def selftest():
    ix = pd.DatetimeIndex(["2026-12-17", "2026-12-18", "2026-12-21", "2026-12-24", "2026-12-28"])
    assert [(a.day, b.day) for a, b in grid(ix)] == [(18, 21), (24, 28)]
    assert held(np.array([1.0, 0.97, 0.95, 0.93, 0.5]), 0.05).tolist() == [1.0, 1.0, 0.95, 0.95, 0.5]
    x = dial_returns(np.array([1.0, 0.5]), np.array([0.1, -0.1]), np.array([0.0, 0.01]))
    assert abs(x[0] - 0.1) < 1e-12 and abs(x[1] - (-0.05 + 0.005 - 0.0005)) < 1e-12
    assert abs(drawdown(np.array([0.1, -0.5, 0.1])) + 50) < 1e-9
    rng = np.random.default_rng(1)
    r, c = rng.normal(0.002, 0.02, 400), np.zeros(400)
    assert abs(matched(0.6 * r.std(), r, c) - 0.6) < 1e-6
    days = pd.bdate_range("2024-01-01", "2025-03-31")
    up = pd.Series(np.arange(1.0, len(days) + 1), index=days)
    g = grid(days)
    w = targets(TREND, g, up, None, None)
    assert np.isnan(w[0]) and w[-1] == 1.0
    # nothing after the read day may move a target
    late = up.copy()
    late[late.index > g[50][0]] *= 5
    for spec in (VOL, TREND):
        p, q = targets(spec, g[:51], up, None, None), targets(spec, g[:51], late, None, None)
        assert np.array_equal(p, q, equal_nan=True)
    v3 = pd.Series(20.0, index=days)
    assert abs(targets(CURVE, g[:1], up, v3 * 0.95, v3)[0] - 0.75) < 1e-9
    print("selftest ok")


def main(argv):
    selftest()
    if len(argv) > 1 and argv[1] == "selftest":
        return
    bars = fetch()
    g, r, c = table(bars)
    out = {"pass": 73, "run": date.today().isoformat(), "end": END, "primary": {}, "neighbors": {}, "common_window": {}, "cash_at_zero": {}, "episodes": {}}

    def line(name, j):
        d, a, b = j["dial"], j["mix_a_same_cash"], j["mix_b_same_deviation"]
        print(f"{name:34s} n {j['weeks']} exp {j['average_exposure']:.2f} turn {j['turnover_a_year']:.1f} | dial {d['a_year_pct']:.2f} sd {d['weekly_sd_pct']:.2f} dd {d['largest_drawdown_pct']:.1f}"
              f" | a {a['a_year_pct']:.2f} {a['largest_drawdown_pct']:.1f} | b({j['mix_b_share']:.2f}) {b['a_year_pct']:.2f} {b['largest_drawdown_pct']:.1f} | d {j['vs_mix_b_weekly_pct']:+.3f} t {j['t']:+.2f}"
              f" halves {[round(x, 3) for x in j['vs_mix_b_halves_pct']]} dd halves {[(round(p, 1), round(q, 1)) for p, q in j['half_drawdowns_dial_mix_b']]} shifts {j['share_of_shifts_beaten_on_drawdown']:.1%} -> {j['verdict']}")

    for name, spec in PRIMARY.items():
        e, rr, cc, entry, gaps = window(spec, bars, g, r, c)
        j = judge(e, rr, cc)
        j.update({"from": entry[0], "to": entry[-1], "weeks_with_no_print": gaps})
        nb = []
        for s in NEIGHBORS[name]:
            q = judge(*window(s, bars, g, r, c)[:3])
            q["setting"] = s
            nb.append(q)
        for k in ("earns", "protects"):
            j[k + "_solid"] = bool(j[k] and sum(q[k] for q in nb) >= 3)
        out["primary"][name], out["neighbors"][name] = j, nb
        print(name, entry[0], entry[-1], "gaps", gaps, "SPY", {k: round(v, 2) for k, v in j["spy"].items()}, "solid", j["earns_solid"], j["protects_solid"], j["clauses"])
        line(name, j)
        for q in nb:
            line("   " + " ".join(str(v) for k, v in q["setting"].items() if k != "kind"), q)
        out["cash_at_zero"][name] = judge(e, rr, np.zeros(len(cc)))
        line("   cash at zero", out["cash_at_zero"][name])
        out["common_window"][name] = judge(*window(spec, bars, g, r, c, since="2006-07-24")[:3])
        line("   from 2006-07-24", out["common_window"][name])
        x, a = dial_returns(e, rr, cc), mix_returns(float(e.mean()), rr, cc)
        for lab, lo, hi in (("2008", "2007-10-08", "2009-03-09"), ("2020", "2020-02-17", "2020-08-17"), ("2022", "2022-01-03", "2022-12-26")):
            m = (entry >= lo) & (entry <= hi)
            if m.any():
                ep = {k: 100 * float(np.prod(1 + v[m]) - 1) for k, v in (("dial", x), ("mix_a", a), ("spy", rr))}
                out["episodes"].setdefault(name, {})[lab] = ep
                print("   ", lab, {k: round(v, 1) for k, v in ep.items()})
    out["council_weeks_seen"] = council(bars, g)
    print(out["council_weeks_seen"])
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, allow_nan=False)
        fh.write("\n")


if __name__ == "__main__":
    main(sys.argv)
