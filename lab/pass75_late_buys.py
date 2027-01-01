#!/usr/bin/env python3
"""Pass 75 -- refuse a buy that is already past its sell line, on Pass 61's
"cap of three" trend book. The screen lets a stock be 4.7 of its own weekly
swings under its 52-week high and the exit sells at 20% under, so a jumpy
stock can be bought when it is already due for sale.

Registered in lab/README.md (Pass 75) before any run.

    python lab/pass75_late_buys.py            # full run, writes lab/results/pass75_late_buys.json
    python lab/pass75_late_buys.py selftest   # the pure functions only, no price file
"""
from __future__ import annotations

import json
import pickle
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

LAB = Path(__file__).resolve().parent
sys.path.insert(0, str(LAB))
OUT = LAB / "results" / "pass75_late_buys.json"
PASS61 = LAB / "results" / "pass61_cap_and_cash.json"
ARRAYS = LAB / "cache" / "pass75_arrays.npz"           # this script's own scratch file, rewritten on every run
SLOTS, CAP, OFF_HIGH, SLIP, MEMBERS, W0 = 10, 3, 0.20, 0.001, 500, 110
COPIES, NUDGE, RESAMPLES, SEED, WORKERS = 200, 0.05, 10000, 20261275, 4
PERIODS = {"unseen: 1996-07 to 2006-10": ("1996-07", "2006-11-10"), "2006-11 to 2016-11": ("2006-11-10", "2016-11-11"),
           "2016-11 to 2026-11": ("2016-11-11", "9"), "everything": ("0", "9")}
SAME = {"Finance": "Financials", "Technology": "Information Technology", "Basic Materials": "Materials",
        "Telecommunications": "Communication Services", "": "Unlabelled", "Miscellaneous": "Unlabelled"}
#         name             refuse at  room
RULES = {"as is":         (None, False),
         "refuse at 20%": (0.20, False),
         "refuse at 15%": (0.15, False),
         "refuse at 25%": (0.25, False),
         "room":          (None, True)}


# ---------------------------------------------------------------- pure

def moves(C, O):
    """Friday to Friday; Monday's open to Friday; Friday to Monday's open."""
    with np.errstate(invalid="ignore", divide="ignore"):
        return C[1:] / C[:-1] - 1.0, C[1:] / O[1:] - 1.0, O[1:] / C[:-1] - 1.0


def sim(D, ranked, limit=None, room=False, log=None):
    """One book over every week, Pass 61's fill, exit and cash. ranked(i) is
    the screen of week i, best first. Returns the weekly returns; `log` gets
    (week decided, week sold, name, late?, return after costs)."""
    C, top, hold, enter, leave, cold, sector = (D[k] for k in ("C", "top", "hold", "enter", "leave", "cold", "sector"))
    cash, pos, rets = 1.0, {}, []                      # pos: j -> [high, value, cost, week decided, late]
    for i, w in enumerate(D["weeks"].tolist()):
        before = cash + sum(p[1] for p in pos.values())
        gone = []
        for j, p in pos.items():
            c = C[w, j]
            if c != c or hold[w, j] != hold[w, j]:
                gone.append(j)
                continue
            p[0] = max(p[0], c)
            if c / p[0] - 1.0 <= -OFF_HIGH:
                gone.append(j)
        for j in gone:
            p = pos.pop(j)
            out = leave[w, j]
            got = p[1] * (1.0 + (0.0 if out != out else out)) * (1.0 - SLIP)
            cash += got
            if log is not None:
                log.append((p[3], w, j, p[4], float(got / p[2] - 1.0)))
        for j, p in pos.items():
            p[1] *= 1.0 + hold[w, j]
        free = SLOTS - len(pos)
        if free > 0 and not cold[w]:
            count = {}
            for j in pos:
                count[sector[j]] = count.get(sector[j], 0) + 1
            new = []
            for j in ranked(i):
                if len(new) >= free:
                    break
                if j in pos or j in gone or enter[w, j] != enter[w, j]:
                    continue
                off = C[w, j] / top[w, j] - 1.0
                if limit is not None and off <= -limit:
                    continue
                if count.get(sector[j], 0) >= CAP:
                    continue
                new.append((j, bool(off <= -OFF_HIGH)))
                count[sector[j]] = count.get(sector[j], 0) + 1
            per = cash / free
            for j, late in new:
                cash -= per
                high = C[w, j] if room and late else max(top[w, j], C[w, j])
                pos[j] = [float(high), per * (1.0 - SLIP) * (1.0 + enter[w, j]), per, w, late]
        rets.append(float((cash + sum(p[1] for p in pos.values())) / before - 1.0))
    return np.array(rets)


def grown(R):
    """Compound return a year and largest drawdown of each row, as Pass 38's
    stats() has them, in percent."""
    cum = np.cumprod(1.0 + np.atleast_2d(R), axis=1)
    return 100 * (cum[:, -1] ** (52.0 / cum.shape[1]) - 1.0), 100 * (cum / np.maximum.accumulate(cum, axis=1) - 1.0).min(axis=1)


def compare(A, B, dates):
    """Rows of A (with the rule) against the same rows of B (without)."""
    out = {}
    for name, (lo, hi) in PERIODS.items():
        ix = np.array([i for i, d in enumerate(dates) if lo <= d < hi])
        (ca, da), (cb, db) = grown(A[:, ix]), grown(B[:, ix])
        out[name] = {"gain": float((ca - cb).mean()), "copies_ahead_pct": 100 * float((ca > cb).mean()), "gain_5_50_95": [float(x) for x in np.percentile(ca - cb, [5, 50, 95])],
                     "median_return": [float(np.median(ca)), float(np.median(cb))], "median_drawdown": [float(np.median(da)), float(np.median(db))],
                     "drawdown_shallower_by": float(np.median(da) - np.median(db))}
    years = sorted({d[:4] for d in dates})
    d = (np.log1p(A) - np.log1p(B)).mean(axis=0)
    per = np.array([[d[[i for i, x in enumerate(dates) if x[:4] == y]].sum(), sum(x[:4] == y for x in dates)] for y in years])
    pick = np.random.default_rng(SEED).multinomial(len(years), np.full(len(years), 1 / len(years)), size=RESAMPLES) @ per
    out["growth_a_year"] = 5200 * float(d.mean())
    out["growth_middle_90"] = [float(x) for x in np.percentile(5200 * pick[:, 0] / pick[:, 1], [5, 95])]
    out["growth_by_year"] = {y: 100 * float(v) for y, (v, _) in zip(years, per)}
    return out


def verdict(main, near):
    e, parts = main["everything"], [main[k] for k in list(PERIODS)[:3]]
    lo, hi = main["growth_middle_90"]
    adds = {"1 half a point": e["gain"] >= 0.5, "2 middle 90% above zero": lo > 0, "3 two of three periods": sum(p["gain"] > 0 for p in parts) >= 2,
            "4 at 15% and 25% too": all(n["everything"]["gain"] > 0 for n in near)}
    soft = {"1 three points shallower": e["drawdown_shallower_by"] >= 3.0, "2 in each period": all(p["drawdown_shallower_by"] > 0 for p in parts),
            "3 at 15% and 25% too": all(n["everything"]["drawdown_shallower_by"] > 0 for n in near), "4 gain no worse than minus half": e["gain"] >= -0.5}
    costs = e["gain"] <= -0.5 and hi < 0
    said = [t for t, ok in (("adds return", all(adds.values())), ("softens the falls", all(soft.values())), ("costs", costs)) if ok]
    return {"adds_return": adds, "softens_the_falls": soft, "costs": bool(costs), "verdict": " and ".join(said) or "no difference that can be seen"}


def trades(log, spy_open):
    """Late buys beside the others: how many, how long, what they made."""
    out = {}
    for name, flag in (("late", True), ("others", False)):
        rows = [r for r in log if r[3] == flag]
        if rows:
            net, held = np.array([r[4] for r in rows]), np.array([r[1] - r[0] for r in rows])
            spy = np.array([spy_open[r[1] + 1] / spy_open[r[0] + 1] - 1.0 for r in rows])
            out[name] = {"sold": len(rows), "sold_the_week_after": int((held == 1).sum()), "median_weeks": float(np.median(held)), "mean_net_pct": 100 * float(net.mean()),
                         "median_net_pct": 100 * float(np.median(net)), "at_a_profit_pct": 100 * float((net > 0).mean()), "mean_against_spy_pct": 100 * float((net - spy).mean())}
    return out


# ---------------------------------------------------------------- the screen, as Pass 61 had it

def has_channel(job):
    """For a group of names: a channel worth owning in each week asked about?"""
    import pass41_owner_channel as p41
    import pass48_screen_book as p48
    p41.MIN_AGE = 8
    lC, lH, lL, run, ask = job                         # one row a name
    ok = np.zeros(ask.shape, dtype=bool)
    for j in range(len(ask)):
        for w in np.flatnonzero(ask[j]):
            m = min(p41.LOOKBACK, int(run[j, w]))
            if m > p41.MIN_AGE:
                ch = p41.draw(lC[j, w - m + 1:w + 1], lH[j, w - m + 1:w + 1], lL[j, w - m + 1:w + 1])
                ok[j, w] = bool(ch) and ch["slope"] >= p48.FLOOR and ch["r2"] >= p48.R2_MIN
    return ok


def prepare(pool):
    import pandas as pd
    import pass43_channel_by_size as p43
    import pass48_screen_book as p48
    import pass52_ten_good_channels as p52
    import pass53_other_history as p53
    import pass57_way_back_book as p57
    assert (p57.OFF_HIGH, float(p43.TIERS[1][3])) == (OFF_HIGH, SLIP)
    uni = {r["ticker"]: r for r in p43.read_universe(p43.universe_file())}
    with open(p53.BARS, "rb") as fh:
        frames = pickle.load(fh)
    for f in frames.values():
        if len(f) and f.index[0].weekday() != 0:
            f.index = pd.DatetimeIndex([d + pd.Timedelta(days=(7 - d.weekday()) % 7) for d in f.index])
    names = sorted(t for t in frames if t in uni)
    idx = pd.DatetimeIndex([d for d in frames["SPY"].index if d.weekday() == 0])
    fridays = [(d + pd.Timedelta(days=4)).date().isoformat() for d in idx]
    nW, M = len(idx), {}
    for c in ("Open", "High", "Low", "Close", "Volume"):
        M[c] = np.full((nW, len(names)), np.nan)
    for j, t in enumerate(names):
        at = idx.get_indexer(frames[t].index)
        for c in M:
            M[c][at[at >= 0], j] = frames[t][c].to_numpy(dtype=float)[at >= 0]
    C = M["Close"]
    ref = np.full(len(names), np.nan)
    for j, t in enumerate(names):
        good = np.flatnonzero(~np.isnan(C[:, j]))
        if len(good):
            upto = [w for w in good if fridays[w] <= uni[t]["cap_date"]]
            ref[j] = C[upto[-1] if upto else good[0], j]
    with np.errstate(invalid="ignore", divide="ignore"):
        size = np.array([float(uni[t]["cap_m"]) for t in names])[None, :] * C / ref[None, :]
    member = np.zeros(C.shape, dtype=bool)
    for w in range(nW):
        ok = np.flatnonzero(~np.isnan(size[w]))
        member[w, ok[np.argsort(-size[w, ok])][:MEMBERS]] = True
    keep = np.flatnonzero(member[W0:].any(axis=0))     # the rest can never be on the screen
    names, member = [names[j] for j in keep], member[:, keep]
    M = {c: m[:, keep] for c, m in M.items()}
    C = M["Close"]
    with np.errstate(invalid="ignore", divide="ignore"):
        lC, lH, lL = np.log(C), np.log(M["High"]), np.log(M["Low"])
        wr = np.diff(lC, axis=0)
        top = pd.DataFrame(C).rolling(52, min_periods=1).max().to_numpy()
        traded = pd.DataFrame(C * M["Volume"]).rolling(52, min_periods=1).median().to_numpy()
        swing = np.full(C.shape, np.nan)
        for w in range(W0, nW):
            wn = wr[w - 104:w]
            sd = np.nanstd(np.where(np.isnan(wn).all(axis=0), 0.0, wn), axis=0)
            swing[w] = np.where((~np.isnan(wn)).sum(axis=0) >= 40, sd, np.nan)
        near = np.nan_to_num((lC - np.log(top)) / swing, nan=-99.0) >= -p48.SWINGS_MAX
    ask = member & near & (np.nan_to_num(traded) >= p43.DV_MIN) & (np.nan_to_num(swing) >= p48.SWING_MIN)
    ask[:W0] = False
    bad = np.isnan(lC) | np.isnan(lH) | np.isnan(lL)
    run = np.zeros(C.shape, dtype=int)
    for w in range(nW):
        run[w] = np.where(bad[w], 0, (run[w - 1] if w else 0) + 1)
    groups = np.array_split(np.arange(len(names)), WORKERS * 4)
    screen = np.concatenate(list(pool.map(has_channel, [tuple(np.ascontiguousarray(x[:, g].T) for x in (lC, lH, lL, run, ask)) for g in groups]))).T
    js, tr, at = [], [], [0]
    for w in range(W0, nW - 1):
        on = np.flatnonzero(screen[w])
        with np.errstate(invalid="ignore", divide="ignore"):
            t = sum(p52.ranks(np.nan_to_num(C[w, on] / C[w - k, on] - 1.0, nan=-9.0)) for k in (4, 13, 26, 52)) / 4.0 if len(on) > 1 else np.zeros(len(on))
        js.append(on)
        tr.append(t)
        at.append(at[-1] + len(on))
    spy = frames["SPY"]["Close"].reindex(idx).ffill().to_numpy(dtype=float)
    label = [SAME.get(uni[t]["sector"], uni[t]["sector"]) for t in names]
    hold, enter, leave = moves(C, M["Open"])
    D = {"C": C, "top": top, "hold": hold, "enter": enter, "leave": leave, "cold": np.array([w >= 39 and spy[w] < spy[w - 39:w + 1].mean() for w in range(nW)]),
         "sector": np.array([sorted(set(label)).index(x) for x in label]), "weeks": np.arange(W0, nW - 1), "js": np.concatenate(js), "tr": np.concatenate(tr), "at": np.array(at),
         "spy": spy, "spy_open": frames["SPY"]["Open"].reindex(idx).to_numpy(dtype=float), "names": np.array(names), "fridays": np.array(fridays)}
    np.savez(ARRAYS, **D)
    print(f"{nW} weeks {fridays[0]} .. {fridays[-1]}, {len(names)} names ever among the {MEMBERS} largest, {int(ask.sum())} channels drawn, {np.diff(at).mean():.0f} names on the screen on average", flush=True)
    return D


_LOADED = {}


def by_score(D, score):
    """The screen of each week ordered by a score, worked out when asked for."""
    done = {}

    def ranked(i):
        if i not in done:
            a, b = D["at"][i], D["at"][i + 1]
            done[i] = D["js"][a:b][np.argsort(-score[a:b], kind="stable")].tolist()
        return done[i]
    return ranked


def copies(job):
    """Some near-copies (or random books): their weekly returns by rule, and the late buys of the book as it is."""
    kind, which, rules = job
    if not _LOADED:
        with np.load(ARRAYS) as z:
            _LOADED.update({k: z[k] for k in z.files})
    D, R, late = _LOADED, {n: [] for n in rules}, []
    for r in which:
        z = np.random.default_rng([SEED, int(kind == "random"), r]).standard_normal(len(D["js"]))
        ranked = by_score(D, D["tr"] + NUDGE * z if kind == "near" else z)
        for n in rules:
            log = [] if n == "as is" else None
            R[n].append(sim(D, ranked, *RULES[n], log=log))
            if log is not None:
                late.append((len(log), sum(t[3] for t in log), sum(t[3] and t[1] - t[0] == 1 for t in log)))
    return {n: np.array(v) for n, v in R.items()}, late


# ---------------------------------------------------------------- run

def selftest():
    n, W = 13, 6
    C = np.full((W, n), 100.0)
    C[:, 0] = [100, 75, 76, 77, 78, 79]                # name 0 closes 25% under its high in week 1 and stays there
    C[3:, 5] = np.nan                                  # name 5 stops trading after week 2
    O = C.copy()
    O[2, 0], O[3, 0] = 74.0, 75.0
    hold, enter, leave = moves(C, O)
    D = {"C": C, "top": np.maximum.accumulate(C, axis=0), "hold": hold, "enter": enter, "leave": leave, "cold": np.zeros(W, bool), "sector": np.arange(n), "weeks": np.arange(1, W - 1)}

    def order(i):
        return list(range(n))
    log = []
    r = sim(D, order, log=log)
    assert log[0][:4] == (1, 2, 0, True) and abs(log[0][4] - (0.999 * 0.999 * 75 / 74 - 1)) < 1e-12     # bought at 74, sold a week later at 75
    assert (1, 2, 5, False) in [t[:4] for t in log]                                    # no bar next week: sold at its last close
    first = 0.1 * (0.999 * 76 / 74) + 0.9 * 0.999 - 1
    assert abs(r[0] - first) < 1e-12

    def sold(*rule):
        g = []
        sim(D, order, *rule, log=g)
        return {t[2] for t in g}
    assert 0 in sold() and 0 not in sold(0.20) and 0 not in sold(None, True)           # sold as is, refused, kept with room
    assert abs(sim(D, order, 0.20)[0] - (0.999 - 1)) < 1e-12                           # and the eleventh name has its slot
    assert sim(D, order, None, True)[1] > sim(D, order)[1]                             # room: it goes on earning
    assert np.array_equal(sim(D, order, 0.26), sim(D, order))                          # 25% under is not late at 26%
    capped = sim(dict(D, sector=np.zeros(n, int)), order, 0.20)
    assert abs(capped[0] - (0.3 * 0.999 + 0.7 - 1)) < 1e-12                            # three names of one sector, the rest in cash
    assert not sim(dict(D, cold=np.ones(W, bool)), order).any()
    later = C.copy()
    later[3:] *= 5                                                                     # nothing after a week may change what it did
    h2, e2, l2 = moves(later, O)
    assert np.array_equal(sim(dict(D, C=later, top=np.maximum.accumulate(later, axis=0), hold=h2, enter=e2, leave=l2), order)[:1], r[:1])
    g, d = grown(np.array([[0.1, -0.5, 0.2]]))
    assert abs(d[0] + 50) < 1e-9 and abs(g[0] - 100 * ((1.1 * 0.5 * 1.2) ** (52 / 3) - 1)) < 1e-9
    dates = [f"{y}-0{m}-01" for y in range(1997, 2027) for m in (1, 8)]
    A = np.full((2, len(dates)), 0.02)
    c = compare(A, A - 0.01, dates)
    assert c["everything"]["gain"] > 0 and c["everything"]["copies_ahead_pct"] == 100 and c["growth_middle_90"][0] > 0 and compare(A, A, dates)["growth_a_year"] == 0
    print("selftest ok", flush=True)


def main(argv):
    selftest()
    if len(argv) > 1 and argv[1] == "selftest":
        return
    with ProcessPoolExecutor(WORKERS) as pool:
        D = prepare(pool)
        dates = [str(D["fridays"][w + 1]) for w in D["weeks"]]
        exact, logs = {}, {}
        for n, rule in RULES.items():
            logs[n] = []
            exact[n] = sim(D, by_score(D, D["tr"]), *rule, log=logs[n])
        was = json.load(open(PASS61, encoding="utf-8"))["books"]["cap of three"]["periods"]
        for name, (lo, hi) in PERIODS.items():
            g, d = grown(exact["as is"][[i for i, x in enumerate(dates) if lo <= x < hi]])
            if abs(g[0] / 100 - was[name]["cagr"]) > 1e-9 or abs(d[0] / 100 - was[name]["max_drawdown"]) > 1e-9:
                raise SystemExit(f"the book as it is does not come out as in Pass 61 ({name}: {g[0]:.4f} / {d[0]:.4f} against {100 * was[name]['cagr']:.4f} / {100 * was[name]['max_drawdown']:.4f}); stopping")
        print("the book as it is comes out as in Pass 61, all four periods", flush=True)
        jobs = [("near", list(range(k, COPIES, 20)), list(RULES)) for k in range(20)] + [("random", list(range(k, COPIES, 20)), ["as is", "refuse at 20%"]) for k in range(20)]
        done = list(pool.map(copies, jobs))
    R = {}
    for kind, part in (("near", done[:20]), ("random", done[20:])):
        R[kind] = {n: np.concatenate([p[0][n] for p in part]) for n in part[0][0]}
    late = np.array([x for p in done[:20] for x in p[1]])
    near = {n: compare(R["near"][n], R["near"]["as is"], dates) for n in list(RULES)[1:]}
    rand = compare(R["random"]["refuse at 20%"], R["random"]["as is"], dates)
    v = verdict(near["refuse at 20%"], [near["refuse at 15%"], near["refuse at 25%"]])
    doc = {"pass": 75, "last_friday": str(D["fridays"][-1]), "weeks": len(dates), "copies": COPIES, "near_copies": near, "random_books": rand, **v,
           "late_buys_of_the_copies": {"buys_sold": int(late[:, 0].sum()), "late": int(late[:, 1].sum()), "late_sold_the_week_after": int(late[:, 2].sum())},
           "the_book_itself": {n: {"periods": {k: [float(x[0]) for x in grown(exact[n][[i for i, x in enumerate(dates) if lo <= x < hi]])] for k, (lo, hi) in PERIODS.items()}, "trades": trades(logs[n], D["spy_open"])} for n in RULES},
           "late_buys_of_the_book": [{"decided": str(D["fridays"][a]), "ticker": str(D["names"][j]), "under_its_high_pct": round(100 * float(D["C"][a, j] / D["top"][a, j] - 1), 1), "weeks": int(b - a), "net_pct": round(100 * x, 1)}
                                     for a, b, j, f, x in logs["as is"] if f]}
    for n, c in list(near.items()) + [("random books, 20%", rand)]:
        e = c["everything"]
        print(f"{n:18s} gain {e['gain']:+.2f} a year, ahead in {e['copies_ahead_pct']:.0f}% (5/50/95 {[round(x, 2) for x in e['gain_5_50_95']]}) growth {c['growth_a_year']:+.2f}, middle 90% {[round(x, 2) for x in c['growth_middle_90']]}"
              f" | periods {[round(c[k]['gain'], 2) for k in list(PERIODS)[:3]]} | median return {[round(x, 1) for x in e['median_return']]} drawdown {[round(x, 1) for x in e['median_drawdown']]} shallower by {[round(c[k]['drawdown_shallower_by'], 1) for k in PERIODS]}")
    print({k: doc[k] for k in ("adds_return", "softens_the_falls", "costs", "verdict", "late_buys_of_the_copies")})
    for n, b in doc["the_book_itself"].items():
        print(f"the book itself, {n:14s}", {k: [round(x, 1) for x in p] for k, p in b["periods"].items()}, "|", {k: {a: round(x, 1) for a, x in t.items()} for k, t in b["trades"].items()})
    print("late buys of the book:", [(x["decided"], x["ticker"], x["under_its_high_pct"], x["weeks"], x["net_pct"]) for x in doc["late_buys_of_the_book"]])
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(doc, fh, indent=1, allow_nan=False)
        fh.write("\n")


if __name__ == "__main__":
    main(sys.argv)
