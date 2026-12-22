#!/usr/bin/env python3
"""Pass 71, Read A -- a stop's proceeds: cash to Friday, or SPY to Friday.

Pass 32's random fives exactly (the same bars, weeks, eligibility, draws and
seed, and the tracker's -5% rule as Pass 32 coded it), with one more arm: the
proceeds of a stop that fills on session d buy SPY at that session's close and
are sold at the week's last close. The cash arm must reproduce Pass 32's -5%
row or the run stops. Prices only: no LLM, no engine.

Registered in lab/README.md (Pass 71) before any run.

    python lab/pass71_idle_money.py
    python lab/pass71_idle_money.py smoke
    python lab/pass71_idle_money.py selftest
"""
from __future__ import annotations

import bisect
import json
import sys
from datetime import date, timedelta
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import engine_lab as lab  # noqa: E402
import pass32_stop_random as p32  # noqa: E402
import pass69_weekend_gap as p69  # noqa: E402

STOP = -0.05
COST = 0.0010
ARMS = ("plain", "cash", "SPY", "SPY next open", "SPY less 0.10%")
PLAIN, CASH, SPY = 0, 1, 2
OUT = lab.RESULTS / "pass71_idle_money.json"
# Pass 32's -5% row as its results print it: (value in percent, decimals shown)
P32_ROW = {"mean_week": (0.209, 3), "sd": (2.56, 2), "tail5": (-4.66, 2), "fire_rate": (15.6, 1)}
P32_WEEKS = 1037


def week_arms(o, l, c, so, sc, stop=STOP, cost=COST):
    """One week. o, l, c are sessions x names (Open, Low, Close); so and sc are SPY's Open and Close per session.

    Returns (rets, fired, day, g). rets is arms x names in ARMS order. fired marks the stopped names, day is the
    session index the stop filled on (-1 when it did not fire), and g is SPY's return from that session's close to
    the week's last close (nan when it did not fire, zero on the last session)."""
    sessions, n = o.shape
    entry = o[0]
    plain = c[-1] / entry - 1.0
    level = entry * (1.0 + stop)
    alive = np.ones(n, dtype=bool)
    r = plain.copy()
    day = np.full(n, -1)
    for di in range(sessions):                       # the fill rule is Pass 32's, line for line
        hit = alive & (l[di] <= level)
        if not hit.any():
            continue
        f = np.where(o[di] <= level, o[di], level)
        r[hit] = f[hit] / entry[hit] - 1.0
        day[hit] = di
        alive &= ~hit
    fired = ~alive
    d = np.where(fired, day, sessions - 1)
    g = sc[-1] / sc[d] - 1.0
    nxt = np.minimum(d + 1, sessions - 1)
    g_open = np.where(d < sessions - 1, sc[-1] / so[nxt] - 1.0, 0.0)
    buys = fired & (d < sessions - 1)
    spy = np.where(fired, (1.0 + r) * (1.0 + g) - 1.0, plain)
    spy_open = np.where(fired, (1.0 + r) * (1.0 + g_open) - 1.0, plain)
    spy_cost = np.where(buys, (1.0 + r) * (1.0 - cost) * (1.0 + g) - 1.0, spy)
    return np.stack([plain, r, spy, spy_open, spy_cost]), fired, day, np.where(fired, g, np.nan)


def arm_verdict(d_ret, t, h1, h2, tail_ok):
    """Pass 32's registered rule, as its script applies it."""
    same = (h1 >= 0) == (h2 >= 0)
    if (d_ret >= 0 and same) or (tail_ok and t > -2):
        return "earns its place"
    if d_ret < 0 and t <= -2 and same and not tail_ok:
        return "fails"
    return "a cash dial"


def comparison_verdict(spy_tail_ok, mean, nw, h1, h2):
    """The registered order: the tail first, then the paired difference."""
    if not spy_tail_ok:
        return "SPY gives the stop's tail back"
    if mean > 0 and nw == nw and nw >= 2 and h1 > 0 and h2 > 0:
        return "SPY is the better home for the proceeds"
    return "no difference worth a rule"


def check_pass32(cash, weeks):
    """The cash arm against Pass 32's saved -5% row. Returns (ok, lines)."""
    lines, ok = [], True
    if weeks != P32_WEEKS:
        ok = False
        lines.append(f"weeks {weeks} against Pass 32's {P32_WEEKS}")
    for key, (shown, nd) in P32_ROW.items():
        got = round(100 * cash[key], nd)
        if got != shown:
            ok = False
        lines.append(f"{key}: {got:+.{nd}f}% against Pass 32's {shown:+.{nd}f}%")
    if p32.OUT.exists():
        with open(p32.OUT, encoding="utf-8") as fh:
            saved = json.load(fh)["arms"]["-5%"]
        worst = max(abs(cash[k] - saved[k]) for k in P32_ROW)
        lines.append(f"largest gap to Pass 32's saved numbers: {worst:.2e}")
    return ok, lines


def main(smoke=False):
    added = p32.members()
    tickers = sorted(added)
    df = lab.download(tickers + ["SPY"], True, p32.DATA_END, start=p32.DATA_START)
    dates = [x.strftime("%Y-%m-%d") for x in df.index]
    have = set(df.columns.get_level_values(1))
    names = [t for t in tickers if t in have]
    O = df["Open"][names].to_numpy(dtype=float)
    L = df["Low"][names].to_numpy(dtype=float)
    C = df["Close"][names].to_numpy(dtype=float)
    spy_o = df["Open"]["SPY"].to_numpy(dtype=float)
    spy_c = df["Close"]["SPY"].to_numpy(dtype=float)
    sess = [i for i, v in enumerate(spy_c) if v == v]
    sess_dates = [dates[i] for i in sess]
    added_arr = np.array([added[t] or "0000-00-00" for t in names])

    mondays = []
    d = date.fromisoformat(p32.FIRST_MONDAY)
    while d.isoformat() <= p32.LAST_MONDAY:
        mondays.append(d)
        d += timedelta(days=7)
    if smoke:
        mondays = mondays[:6] + mondays[-6:]
    draws = 20 if smoke else p32.DRAWS

    rng = np.random.default_rng(p32.SEED)
    weeks, spy_ret, wk_mean, books = [], [], [], []
    name_weeks = fires = 0
    ev = {k: {"n": 0, "sum": 0.0, "pos": 0} for k in ("all", "spy_up", "spy_down", 0, 1, 2, 3, 4)}

    for mon in mondays:                              # eligibility and draw order are Pass 32's, line for line
        lo = bisect.bisect_left(sess_dates, mon.isoformat())
        hi = bisect.bisect_right(sess_dates, (mon + timedelta(days=4)).isoformat())
        if hi - lo < 2:
            continue
        idx = sess[lo:hi]
        if lo < p32.VOL_WINDOW + 1:
            continue
        pre = sess[lo - p32.VOL_WINDOW - 1:lo]
        wk = np.array(idx)
        ok = (added_arr < mon.isoformat())
        ok &= np.isfinite(O[wk]).all(axis=0) & np.isfinite(L[wk]).all(axis=0) & np.isfinite(C[wk]).all(axis=0)
        ok &= (O[wk] > 0).all(axis=0)
        ok &= np.isfinite(C[np.array(pre)]).all(axis=0)
        cols = np.where(ok)[0]
        if len(cols) < 50:
            continue
        rets, fired, day, g = week_arms(O[wk][:, cols], L[wk][:, cols], C[wk][:, cols], spy_o[wk], spy_c[wk])
        week_spy = spy_c[idx[-1]] / spy_o[idx[0]] - 1.0
        name_weeks += len(cols)
        fires += int(fired.sum())
        for key, mask in (("all", fired), ("spy_up" if week_spy > 0 else "spy_down", fired),
                          *((k, fired & (day == k)) for k in range(5))):
            if mask.any():
                ev[key]["n"] += int(mask.sum())
                ev[key]["sum"] += float(g[mask].sum())
                ev[key]["pos"] += int((g[mask] > 0).sum())

        pick = np.stack([rng.choice(len(cols), p32.BOOK, replace=False) for _ in range(draws)])
        b = rets[:, pick].mean(axis=2).T             # draws x arms
        books.append(b)
        wk_mean.append(b.mean(axis=0))
        weeks.append(mon.isoformat())
        spy_ret.append(week_spy)

    wk_mean = np.array(wk_mean)
    books = np.array(books)                          # weeks x draws x arms
    spy_ret = np.array(spy_ret)
    W = len(weeks)
    half = W // 2
    up = spy_ret > 0
    crisis = np.array([(p32.CRISIS[0] <= w <= p32.CRISIS[1]) for w in weeks])
    sd_plain = float(books[:, :, PLAIN].std(ddof=1))
    tail_plain = p32.tail5(books[:, :, PLAIN])

    def pct(x, nd=3):
        return f"{100 * x:+.{nd}f}%"

    out = {"weeks": W, "first": weeks[0], "last": weeks[-1], "draws": draws, "names": len(names),
           "name_weeks": name_weeks, "fire_rate": fires / name_weeks, "spy_mean_week": float(spy_ret.mean()), "arms": {}}
    print(f"Pass 71 Read A: {W} weeks {weeks[0]}..{weeks[-1]}, {draws} random fives a week, {len(names)} names")
    print(" | ".join(("arm", "mean/wk", "vs plain", "SD", "worst 5%", "worst", "D_ret", "t", "halves", "D_tail", "tail clause", "verdict")))
    for ai, name in enumerate(ARMS):
        allb = books[:, :, ai]
        sd = float(allb.std(ddof=1))
        t5 = p32.tail5(allb)
        c = sd / sd_plain
        dser = wk_mean[:, ai] - c * wk_mean[:, PLAIN]
        diff = wk_mean[:, ai] - wk_mean[:, PLAIN]
        d_tail = t5 - c * tail_plain
        tail_ok = bool(d_tail > 0.1 * abs(c * tail_plain))
        rec = {"mean_week": float(wk_mean[:, ai].mean()), "vs_plain": float(diff.mean()), "vs_plain_t": p32.tstat(diff),
               "sd": sd, "tail5": t5, "worst": float(allb.min()), "c": c,
               "D_ret": float(dser.mean()), "D_ret_t": p32.tstat(dser),
               "D_ret_first_half": float(dser[:half].mean()), "D_ret_second_half": float(dser[half:].mean()),
               "D_tail": d_tail, "tail_cash_matched": c * tail_plain, "tail_clause": tail_ok,
               "vs_plain_spy_up": float(diff[up].mean()), "vs_plain_spy_down": float(diff[~up].mean()),
               "vs_plain_crisis": float(diff[crisis].mean()) if crisis.any() else None}
        if name == "cash":
            rec["fire_rate"] = fires / name_weeks
        rec["verdict"] = "--" if ai == PLAIN else arm_verdict(rec["D_ret"], rec["D_ret_t"], rec["D_ret_first_half"],
                                                                rec["D_ret_second_half"], tail_ok)
        out["arms"][name] = rec
        print(" | ".join([name, pct(rec["mean_week"]), pct(rec["vs_plain"]), pct(sd, 2), pct(t5, 2), pct(rec["worst"], 1),
                          pct(rec["D_ret"]), f"{rec['D_ret_t']:.2f}",
                          f"{pct(rec['D_ret_first_half'])} / {pct(rec['D_ret_second_half'])}", pct(d_tail, 2),
                          "yes" if tail_ok else "no", rec["verdict"]]))

    comp = {}
    for label, ai in (("SPY", SPY), ("SPY next open", 3), ("SPY less 0.10%", 4)):
        dd = wk_mean[:, ai] - wk_mean[:, CASH]
        comp[label] = {"mean": float(dd.mean()), "nw_t": p69.nw_t(list(dd)), "t": p32.tstat(dd),
                       "first_half": float(dd[:half].mean()), "second_half": float(dd[half:].mean()),
                       "spy_up": float(dd[up].mean()), "spy_down": float(dd[~up].mean()),
                       "crisis": float(dd[crisis].mean()) if crisis.any() else None,
                       "weeks_above": int((dd > 0).sum()), "weeks_below": int((dd < 0).sum())}
    out["spy_less_cash"] = comp
    m = comp["SPY"]
    out["comparison_verdict"] = comparison_verdict(out["arms"]["SPY"]["tail_clause"], m["mean"], m["nw_t"],
                                                   m["first_half"], m["second_half"])
    print("\nSPY arm less cash arm, per week:")
    for label, r in comp.items():
        print(f"  {label}: mean {pct(r['mean'])} (NW t {r['nw_t']:.2f}), halves {pct(r['first_half'])} / {pct(r['second_half'])}, "
              f"SPY up {pct(r['spy_up'])}, SPY down {pct(r['spy_down'])}, 2008-09..2009-03 "
              f"{pct(r['crisis']) if r['crisis'] is not None else '--'}; weeks above {r['weeks_above']}, below {r['weeks_below']}")
    print(f"  -> {out['comparison_verdict']}")

    out["after_a_stop"] = {}
    print("\nSPY from the stop session's close to the week's last close, every fired stop:")
    for key, label in (("all", "all"), ("spy_up", "weeks SPY rose"), ("spy_down", "weeks SPY fell"),
                       (0, "session 1"), (1, "session 2"), (2, "session 3"), (3, "session 4"), (4, "session 5")):
        e = ev[key]
        rec = {"stops": e["n"], "mean": e["sum"] / e["n"] if e["n"] else None, "share_up": e["pos"] / e["n"] if e["n"] else None}
        out["after_a_stop"][label] = rec
        if e["n"]:
            print(f"  {label}: {e['n']} stops, mean {pct(rec['mean'])}, above zero {100 * rec['share_up']:.0f}%")

    if smoke:
        print("\nsmoke: nothing written, Pass 32 not checked")
        return
    ok, lines = check_pass32(out["arms"]["cash"], W)
    out["pass32_check"] = {"reproduced": ok, "lines": lines}
    print("\ncash arm against Pass 32's -5% row: " + ("reproduced" if ok else "NOT reproduced"))
    for ln in lines:
        print("  " + ln)
    if not ok:
        raise SystemExit("the cash arm does not reproduce Pass 32's -5% row; nothing written")
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, default=float)
        fh.write("\n")
    print(f"\nwrote {OUT.relative_to(lab.ROOT)}")


def selftest():
    # four names, five sessions: A never stops; B stops at the level on session 2; C gaps through on session 3;
    # D stops on the last session
    o = np.array([[100.0, 100.0, 100.0, 100.0], [101, 99, 98, 100], [102, 96, 90, 100], [103, 97, 91, 100], [104, 98, 92, 99]])
    l = np.array([[99.0, 98.0, 97.0, 99.0], [100, 94, 96, 99], [101, 93, 88, 99], [102, 95, 90, 99], [103, 96, 91, 94]])
    c = np.array([[101.0, 99.0, 98.0, 100.0], [102, 95, 97, 100], [103, 96, 89, 100], [104, 97, 91, 100], [105, 98, 93, 96]])
    so = np.array([100.0, 100.0, 101.0, 103.0, 105.0])
    sc = np.array([100.0, 100.0, 102.0, 104.0, 110.0])
    rets, fired, day, g = week_arms(o, l, c, so, sc)
    assert list(fired) == [False, True, True, True], fired
    assert list(day) == [-1, 1, 2, 4], day
    close = lambda a, b: abs(a - b) < 1e-12
    assert close(rets[PLAIN][0], 0.05) and close(rets[CASH][0], 0.05) and close(rets[SPY][0], 0.05)
    assert close(rets[CASH][1], -0.05) and close(rets[SPY][1], 0.95 * 1.10 - 1)          # level fill, SPY 100 -> 110
    assert close(rets[3][1], 0.95 * (110 / 101) - 1)                                       # next open 101
    assert close(rets[4][1], 0.95 * 0.999 * 1.10 - 1)
    assert close(rets[CASH][2], -0.10) and close(rets[SPY][2], 0.90 * (110 / 102) - 1)    # gap fill at the open, 90
    assert close(rets[3][2], 0.90 * (110 / 103) - 1)
    assert close(rets[CASH][3], -0.05) and close(rets[SPY][3], -0.05) and close(rets[3][3], -0.05) and close(rets[4][3], -0.05)
    assert g[0] != g[0] and close(g[1], 0.10) and close(g[3], 0.0)
    assert arm_verdict(0.001, 0.5, 0.001, 0.002, False) == "earns its place"
    assert arm_verdict(-0.001, -0.5, -0.001, 0.002, True) == "earns its place"
    assert arm_verdict(-0.001, -2.5, -0.001, -0.002, False) == "fails"
    assert arm_verdict(-0.001, -0.5, -0.001, 0.002, False) == "a cash dial"
    assert comparison_verdict(False, 0.01, 5.0, 0.01, 0.01) == "SPY gives the stop's tail back"
    assert comparison_verdict(True, 0.01, 2.0, 0.01, 0.01) == "SPY is the better home for the proceeds"
    assert comparison_verdict(True, 0.01, 1.9, 0.01, 0.01) == "no difference worth a rule"
    assert comparison_verdict(True, 0.01, 3.0, 0.01, -0.01) == "no difference worth a rule"
    print("selftest ok")


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if arg == "selftest":
        selftest()
    else:
        main(smoke=arg == "smoke")
