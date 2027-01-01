#!/usr/bin/env python3
"""Pass 76 -- the Butterfly Net, scored: do its nightly lists beat a random
small cap, and SPY? The lists as committed in screen/reports, night by night,
and beside them the same screen replayed on the two years before the first.

Registered in lab/README.md (Pass 76), and amended there, before any run.

    python lab/pass76_butterfly_net.py            # full run, writes lab/results/pass76_butterfly_net.json
    python lab/pass76_butterfly_net.py selftest   # the pure functions only, no price file
"""
from __future__ import annotations

import csv
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from datetime import date
from pathlib import Path

import numpy as np

LAB = Path(__file__).resolve().parent
sys.path[:0] = [str(LAB), str(LAB.parent / "screen")]
import daily_screen as ds  # noqa: E402

REPORTS = LAB.parent / "screen" / "reports"
LISTING = LAB / "universe_smid_2026-09-23.csv"
OUT = LAB / "results" / "pass76_butterfly_net.json"
LEFT_OUT = {"2026-09-23": "made in mid-session", "2026-09-24": "made in mid-session",
            "2026-11-26": "a holiday; the next list is for the same open",
            "2027-01-01": "not traded yet"}
LIVE, REPLAY, CAP_DAY = ("2026-09-25", "2026-12-31"), ("2024-09-03", "2026-09-18"), "2026-09-22"
HOLD, GAP, LAGS, SEASONS, SEED, WORKERS = 5, 5, 5, 2000, 20270101, 5
MIN_CLOSES, TWO_YEARS, SIDE, FIVE, LONG = 260, 502, 0.001, 5, 20
SPLITS = sorted({a / b for a in range(1, 51) for b in (1, 2, 3, 4)} | {b / a for a in range(1, 51) for b in (1, 2, 3, 4)})


# ---------------------------------------------------------------- prices

class Market:
    """Daily bars as arrays, sessions down and names across. `raw` is the close adjusted for splits only, which is
    what the screen reads; o, h, l, c are adjusted for dividends too; `last` is c with the last close of a name that
    stopped trading carried on. `shares` turns a close into a market cap (NaN: not one the net could have caught)."""

    def __init__(self, df, caps):
        df = df.loc[df["Close"]["SPY"].dropna().index]
        self.days = [str(d)[:10] for d in df.index]
        self.names = sorted(set(df.columns.get_level_values(1)))
        self.at = {n: j for j, n in enumerate(self.names)}
        field = {f: df[f].reindex(columns=self.names).to_numpy(float) for f in ("Open", "High", "Low", "Close", "Adj Close", "Volume")}
        self.raw = np.where(field["Close"] > 0, field["Close"], np.nan)
        factor = field["Adj Close"] / self.raw
        self.c = self.raw * factor
        self.o = np.where(field["Open"] > 0, field["Open"], np.nan) * factor
        self.h = np.fmax(np.fmax(field["High"] * factor, self.o), self.c)
        self.l = np.fmin(np.fmin(np.where(field["Low"] > 0, field["Low"], np.nan) * factor, self.o), self.c)
        self.value = self.raw * field["Volume"]
        self.last = carried(self.c)
        self.before = np.vstack([np.zeros((1, len(self.names)), int), np.cumsum(~np.isnan(self.raw), axis=0)])   # closes before session s
        known = carried(self.raw)[max(i for i, d in enumerate(self.days) if d <= CAP_DAY)]
        self.shares = np.array([caps.get(n, np.nan) for n in self.names]) / known

    def pool(self, s):
        """Every name the net could have caught for session s, from what was known the night before."""
        p = self.raw[s - 1]
        enough = self.before[s] - self.before[max(0, s - TWO_YEARS)] >= MIN_CLOSES
        with np.errstate(invalid="ignore"):
            cap = self.shares * p
            return np.flatnonzero((p >= ds.PRICE_MIN) & (self.value[s - 1] >= ds.DOLLAR_VOL_MIN) & enough
                                  & (cap >= ds.CAP_MIN) & (cap <= ds.CAP_MAX) & (self.o[s] > 0))

    def legs(self, s, hold):
        """What a dollar in each name, bought at the open of session s, is worth at each close of the hold."""
        return self.last[s:s + hold] / self.o[s]


def carried(x):
    """The last number of each column carried down over the holes after it."""
    at = np.where(np.isnan(x), 0, np.arange(len(x))[:, None])
    np.maximum.accumulate(at, axis=0, out=at)
    return np.take_along_axis(x, at, axis=0)


# ---------------------------------------------------------------- pure

def daily(worth):
    """A dollar's worth at each close since the open it was put in at -> the return in each session."""
    return worth / np.concatenate([np.ones_like(worth[:1]), worth[:-1]]) - 1.0


def season(books, n):
    """{session bought: returns by session held} -> in each of n sessions, the average over the lists held (NaN: none)."""
    shape = (n,) + next(iter(books.values())).shape[1:]
    total, held = np.zeros(shape), np.zeros((n,) + (1,) * (len(shape) - 1))
    for s, r in books.items():
        total[s:s + len(r)] += r
        held[s:s + len(r)] += 1
    with np.errstate(invalid="ignore", divide="ignore"):
        return total / held


def mean_worth(legs, rows):
    """Equal money in the names `rows`; a name with no open that day is not bought."""
    x = legs[:, rows]
    return np.nanmean(x, axis=1)


def nw_t(d, lags=LAGS):
    n, e = len(d), d - d.mean()
    var = (e @ e) / n + sum(2 * (1 - k / (lags + 1)) * (e[k:] @ e[:-k]) / n for k in range(1, min(lags, n - 1) + 1))
    return float(d.mean() / (var / n) ** 0.5) if var > 0 else float("nan")


def points(d):
    return float(100 * HOLD * np.mean(d))


def halves(d):
    return [points(d[:len(d) // 2]), points(d[len(d) // 2:])]


def stays(lists):
    """{session: names} -> {(session, name): first session of that stay on the net}."""
    seen, start, out = {}, {}, {}
    for s in sorted(lists):
        for n in lists[s]:
            if n not in seen or s - seen[n] > GAP:
                start[n] = s
            seen[n] = s
            out[s, n] = start[n]
    return out


def is_split(k):
    return any(abs(k / q - 1) < 0.006 for q in SPLITS)


def compare(mk, lists, pools, hold=HOLD, side=SIDE):
    """The net, chance, SPY and IWM by session, on the clock of `lists`, and what they say."""
    n, first = len(mk.days), min(lists)
    runs = {"net": {s: daily(mean_worth(mk.legs(s, hold), rows)) for s, rows in lists.items()},
            "chance": {s: daily(mean_worth(mk.legs(s, hold), pools[s])) for s in lists}}
    for fund in ("SPY", "IWM"):
        runs[fund] = {s: daily(mk.legs(s, hold)[:, mk.at[fund]]) for s in lists}
    x = {k: season(v, n)[first:] for k, v in runs.items()}
    on = ~np.isnan(x["net"])
    x = {k: v[on] for k, v in x.items()}
    edge, cost = x["net"] - x["chance"], 2 * side / hold
    over = x["net"] - x["SPY"] - cost
    slope = float(np.cov(x["net"], x["chance"])[0, 1] / np.var(x["chance"], ddof=1))
    return {"sessions": int(on.sum()), "lists": len(lists), "listings": int(sum(len(r) for r in lists.values())),
            "a_week": {k: points(v) for k, v in x.items()},
            "edge_over_chance": points(edge), "t": nw_t(edge), "halves": halves(edge),
            "edge_over_spy_after_costs": points(over), "t_spy": nw_t(over), "halves_spy": halves(over),
            "edge_over_iwm_after_costs": points(x["net"] - x["IWM"] - cost), "t_iwm": nw_t(x["net"] - x["IWM"] - cost),
            "swing_against_chance": slope, "edge_same_swings": points(x["net"] - slope * x["chance"]),
            "t_same_swings": nw_t(x["net"] - slope * x["chance"])}, x, on


def random_seasons(mk, lists, pools, chance, on, hold=HOLD):
    """The edge over chance of SEASONS seasons in which every stay goes to one random name of its first night's pool."""
    rng, first = np.random.default_rng(SEED), stays(lists)
    row = {k: i for i, k in enumerate(dict.fromkeys((n, s0) for (_, n), s0 in first.items()))}
    stand = np.array([rng.choice(pools[s0], SEASONS) for _, s0 in row])
    books = {s: daily(mean_worth(mk.legs(s, hold), stand[[row[n, first[s, n]] for n in names]])) for s, names in lists.items()}
    x = season(books, len(mk.days))[min(lists):][on]
    return 100 * HOLD * (x - chance[:, None]).mean(axis=0)


def without_one(mk, lists, chance, on, hold=HOLD):
    """The edge over chance with one name left out everywhere, for every name."""
    n, first, legs = len(mk.days), min(lists), {s: mk.legs(s, hold) for s in lists}
    whole = {s: daily(mean_worth(legs[s], rows)) for s, rows in lists.items()}
    out = {}
    for j in sorted({int(j) for rows in lists.values() for j in rows}):
        books = dict(whole)
        for s, rows in lists.items():
            if j in rows:
                rest = rows[rows != j]
                if len(rest):
                    books[s] = daily(mean_worth(legs[s], rest))
                else:
                    del books[s]
        x = season(books, n)[first:][on]
        ok = ~np.isnan(x)
        out[mk.names[j]] = points((x - chance)[ok])
    return out


def reading(r, up, down, alone=None):
    """The registered lines. `alone` is the smallest edge with one name left out (None: line 4 is not asked)."""
    lines = {"1_t_of_2": r["edge_over_chance"] > 0 and r["t"] >= 2, "2_luck_under_5pct": up < 0.05,
             "3_both_halves": min(r["halves"]) > 0}
    if alone is not None:
        lines["4_without_any_one_name"] = alone > 0
    worse = r["t"] <= -2 and down < 0.05 and max(r["halves"]) < 0
    spy = r["edge_over_spy_after_costs"] > 0 and r["t_spy"] >= 2 and min(r["halves_spy"]) > 0
    return {"lines": {k: bool(v) for k, v in lines.items()},
            "against_chance": "picks better than chance" if all(lines.values()) else
                              "picks worse than chance" if worse else "no difference that can be seen",
            "beats_spy": bool(spy)}


# ---------------------------------------------------------------- the screen, replayed

def could_be(c):
    """Cheap tests that every name on the net passes; the screen's own code then decides."""
    p, s200 = c[-1], c[-200:].mean()
    off, low = p / c[-120:].max() - 1, c[-41:-1].min()
    return p > s200 * (1 - 1e-9) and s200 > c[-220:-20].mean() * (1 - 1e-9) and -0.3501 <= off <= -0.0499 \
        and p >= low * (1 - 1e-9) and low / p - 1 >= -ds.MAX_EXIT_DIST / 100 - 1e-9


def replay_names(job):
    """Every session each name is on the net for, by the screen's own analyze() and tier()."""
    names, raw, ok = job
    out = []
    for j, name in enumerate(names):
        have = np.flatnonzero(~np.isnan(raw[:, j]))
        closes = raw[have, j]
        for s in np.flatnonzero(ok[:, j]):
            i = int(np.searchsorted(have, s))
            c = closes[max(0, i - TWO_YEARS):i]
            if len(c) >= MIN_CLOSES and could_be(c):
                a = ds.analyze(c.tolist())
                t = ds.tier(a)
                if t:
                    out.append((int(s), t, round(a["over"], 1), -round((a["lo40"] / a["px"] - 1) * 100, 1), name, a["lo40"] / a["px"]))
    return out


def replay(mk, sessions, pools):
    """The lists the screen would have made for `sessions`, in its own order: {session: [(tier, name, exit as a share of the close)]}."""
    ok = np.zeros(mk.raw.shape, bool)
    for s in sessions:
        ok[s, pools[s]] = True
    cols = np.flatnonzero(ok.any(axis=0))
    jobs = [([mk.names[j] for j in part], mk.raw[:, part], ok[:, part]) for part in np.array_split(cols, WORKERS * 8)]
    with ProcessPoolExecutor(WORKERS) as ex:
        hits = sorted(h for part in ex.map(replay_names, jobs) for h in part)
    out = {}
    for s, tier, _, _, name, low in hits:
        out.setdefault(s, []).append((tier, name, low))
    return out


# ---------------------------------------------------------------- shown, not judged

def printed_exit(mk, s, j, low, hold):
    """A dollar's worth after `hold` sessions when the name is sold at the next open after a close under the printed exit
    (`low`, as a share of the last close before the buy) and the money waits in SPY."""
    spy, end, line = mk.at["SPY"], s + hold - 1, mk.last[s - 1, j] * low
    for d in range(s, end):
        if mk.last[d, j] < line:
            out = mk.o[d + 1, j] if mk.o[d + 1, j] > 0 else mk.last[d, j]
            return out / mk.o[s, j] * mk.last[end, spy] / mk.o[d + 1, spy]
    return mk.last[end, j] / mk.o[s, j]


def exits(mk, rows):
    """Three exits against plain holding over LONG sessions, by list, for the lists whose hold is over."""
    import pass16_exits as p16
    spy = {(d, at): float(x) for i, d in enumerate(mk.days)
           for at, x in (("open", mk.o[i, mk.at["SPY"]]), ("close", mk.last[i, mk.at["SPY"]]))}
    ticker, gain, sold = {}, {"the printed exit": [], "the owner's set": [], "the support stop": []}, []
    rule = {"the owner's set": p16.RULES["the owner's set"], "the support stop": p16.RULES["support stop"]}
    for s in sorted(rows):
        if s + LONG > len(mk.days):
            continue
        d, out = {k: [] for k in gain}, []
        for _, name, low in rows[s]:
            j = mk.at[name]
            if not mk.o[s, j] > 0:
                continue
            plain = mk.last[s + LONG - 1, j] / mk.o[s, j]
            d["the printed exit"].append(printed_exit(mk, s, j, low, LONG) - plain)
            out.append(mk.last[s:s + LONG - 1, j].min() < mk.last[s - 1, j] * low)
            if name not in ticker:
                have = np.flatnonzero(~np.isnan(mk.o[:, j] + mk.h[:, j] + mk.l[:, j] + mk.c[:, j]))
                bars = [(mk.days[i], *(float(x[i, j]) for x in (mk.o, mk.h, mk.l, mk.c))) for i in have]
                ticker[name] = p16.Ticker(bars), have
            tk, have = ticker[name]
            i0, last = int(np.searchsorted(have, s)), int(np.searchsorted(have, s + LONG)) - 1
            if last <= i0 or have[i0] != s:
                continue
            p = p16.Pos()
            past = np.array(tk.closes[max(0, i0 - 61):i0])
            p.rows, p.i0, p.iend, p.spy_end, p.reports, p.hist = tk.rows, i0, last, spy[tk.dates[last], "close"], [], tk.hist
            p.wsd = float(np.std(past[1:] / past[:-1] - 1) * 5 ** 0.5) if len(past) >= 21 else None
            p.res, p.sup = tk.levels(i0, tk.rows[i0][1])
            base = p16.simulate(p16.RULES["plain"], p, spy)[0]
            for k, r in rule.items():
                d[k].append(p16.simulate(r, p, spy)[0] - base)
        for k, v in d.items():
            gain[k].append(np.mean(v))
        sold.append(np.mean(out))
    return {"lists": len(sold), "sold_by_the_printed_exit_share": float(np.mean(sold)),
            "gain_over_holding_20_sessions_pct": {k: {"mean": float(100 * np.mean(v)), "t": nw_t(np.array(v), LONG - 1)} for k, v in gain.items()}}


def monday_five(mk, rows, pools):
    """The first five names of each week's first list, from that open to the close of the week's last session."""
    week = [date.fromisoformat(d).isocalendar()[:2] for d in mk.days]
    out = []
    for s in sorted(rows):
        if week[s] == week[s - 1]:
            continue
        end = max(i for i in range(s, min(s + 5, len(week))) if week[i] == week[s])
        x = mk.last[end] / mk.o[s]
        five = [mk.at[name] for _, name, _ in rows[s]][:FIVE]
        out.append({"monday": mk.days[s], "names": [mk.names[j] for j in five], "five": float(100 * (np.nanmean(x[five]) - 1)),
                    "chance": float(100 * (np.nanmean(x[pools[s]]) - 1)), "spy": float(100 * (x[mk.at["SPY"]] - 1))})
    d = np.array([[w["five"], w["chance"], w["spy"]] for w in out])
    return {"weeks": len(out), "a_week": dict(zip(("five", "chance", "spy"), d.mean(axis=0).tolist())),
            "added_up": dict(zip(("five", "chance", "spy"), (100 * (np.prod(1 + d / 100, axis=0) - 1)).tolist())),
            "weeks_ahead_of_spy": int((d[:, 0] > d[:, 2]).sum()), "t_over_chance": nw_t(d[:, 0] - d[:, 1], 0),
            "t_over_spy": nw_t(d[:, 0] - d[:, 2], 0), "by_week": out}


def finished(mk, lists, pools):
    """The five-session result of an average list, and how many names beat SPY, for the lists whose hold is over."""
    got, spy = [], mk.at["SPY"]
    for s, rows in lists.items():
        if s + HOLD <= len(mk.days):
            x = mk.legs(s, HOLD)[-1]
            ok = lambda r: r[~np.isnan(x[r])]                                       # noqa: E731
            got.append([np.mean(x[ok(rows)]) - 1, np.mean(x[ok(pools[s])]) - 1, x[spy] - 1, x[mk.at["IWM"]] - 1,
                        np.mean(x[ok(rows)] > x[spy]), np.mean(x[ok(pools[s])] > x[spy])])
    m = (100 * np.mean(got, axis=0)).tolist()
    return {"lists": len(got), "five_sessions_pct": dict(zip(("net", "chance", "SPY", "IWM"), m)),
            "names_that_beat_spy_pct": {"net": m[4], "chance": m[5]}}


# ---------------------------------------------------------------- the run

def study(mk, rows, pools, leave_one=False):
    """rows: {session: [(tier, name, exit share)]} in the report's order."""
    def sub(keep):
        out = {s: np.array([mk.at[n] for t, n, _ in r if keep(s, t, n)], int) for s, r in rows.items()}
        return {s: v for s, v in out.items() if len(v)}
    lists = sub(lambda s, t, n: True)
    r, x, on = compare(mk, lists, pools)
    luck = random_seasons(mk, {s: v.tolist() for s, v in lists.items()}, pools, x["chance"], on)
    up, down = float(np.mean(luck >= r["edge_over_chance"])), float(np.mean(luck <= r["edge_over_chance"]))
    alone = without_one(mk, lists, x["chance"], on) if leave_one else None
    first, start = stays({s: v.tolist() for s, v in lists.items()}), min(lists)
    fresh = sub(lambda s, t, n: first[s, mk.at[n]] == s and s >= start + 5)
    out = {"whole_lists": r, "random_seasons": {"as_good_share": up, "as_bad_share": down, "mean": float(luck.mean()),
                                                "sd": float(luck.std()), "middle_90pct": np.percentile(luck, [5, 95]).tolist()},
           "reading": reading(r, up, down, min(alone.values()) if alone else None)}
    if alone:
        ends = sorted(alone.items(), key=lambda kv: kv[1])
        out["one_name_left_out"] = {"lowest_edge": ends[0], "highest_edge": ends[-1]}
    out["finished_lists"] = finished(mk, lists, pools)
    tiers = {k: sub(lambda s, t, n, k=k: t == k) for k in "ABC"}
    out["tiers"] = {k: compare(mk, v, pools)[0] for k, v in tiers.items()}
    both = sorted(set(tiers["A"]) & set(tiers["B"]))
    a, b = (season({s: daily(mean_worth(mk.legs(s, HOLD), tiers[k][s])) for s in both}, len(mk.days)) for k in "AB")
    gap = (a - b)[~np.isnan(a)]
    out["a_less_b"] = {"points_a_week": points(gap), "t": nw_t(gap), "lists": len(both)}
    out["first_nights_only"] = compare(mk, fresh, pools)[0]
    out["longer_holds"] = {str(h): compare(mk, lists, pools, hold=h)[0] for h in (10, 20)}
    out["exits"] = exits(mk, rows)
    out["monday_five"] = monday_five(mk, rows, pools)
    return out, {"days": [d for d, k in zip(mk.days[min(lists):], on) if k], **x}


def listing():
    """{name: market cap in dollars} of Nasdaq's listing of 2026-09-23, without the names the screen never shows."""
    with open(LISTING, encoding="utf-8") as fh:
        rows = list(csv.DictReader(ln for ln in fh if not ln.startswith("#")))
    return {r["ticker"]: float(r["cap_m"]) * 1e6 for r in rows
            if "RATE-SENSITIVE" not in ds.flags({"sector": r["sector"], "industry": r["industry"]}) and r["ticker"] not in ds.EXCLUDE}


def committed(days):
    """The reports as they stand: {session index: [(tier, name, exit share)]} and {(session, name): printed price}."""
    rows, printed = {}, {}
    for f in sorted(REPORTS.glob("screen_2*.csv")):
        day = f.stem[-10:]
        if day in LEFT_OUT or not LIVE[0] <= day <= LIVE[1]:
            continue
        s = next(i for i, d in enumerate(days) if d >= day)
        assert s not in rows, f"two lists for {days[s]}"
        with open(f, encoding="utf-8") as fh:
            got = list(csv.DictReader(fh))
        rows[s] = [(r["tier"], r["ticker"], float(r["exit_40d_low"]) / float(r["price"])) for r in got]
        printed.update({(s, r["ticker"]): float(r["price"]) for r in got})
    return rows, printed


def show(title, r):
    w, x = r["whole_lists"], r["random_seasons"]
    print(f"\n{title}: {w['lists']} lists, {w['listings']} listings, {w['sessions']} sessions")
    print("  points a week: " + ", ".join(f"{k} {v:+.2f}" for k, v in w["a_week"].items()))
    print(f"  over chance {w['edge_over_chance']:+.2f} (t {w['t']:+.2f}), halves {w['halves'][0]:+.2f} / {w['halves'][1]:+.2f}; "
          f"random seasons as good {x['as_good_share']:.1%}, as bad {x['as_bad_share']:.1%} (mean {x['mean']:+.2f}, sd {x['sd']:.2f})")
    print(f"  over SPY after costs {w['edge_over_spy_after_costs']:+.2f} (t {w['t_spy']:+.2f}), halves {w['halves_spy'][0]:+.2f} / {w['halves_spy'][1]:+.2f}")
    print(f"  {r['reading']}\n  one name left out: {r.get('one_name_left_out')}\n  finished lists: {r['finished_lists']}")
    for k, v in [*(("tier " + k, v) for k, v in r["tiers"].items()), ("first nights", r["first_nights_only"]),
                 *((f"{h} sessions", v) for h, v in r["longer_holds"].items())]:
        print(f"  {k:<13}{v['lists']:>4} lists {v['listings']:>6} names  over chance {v['edge_over_chance']:+.2f} (t {v['t']:+.2f})  "
              f"over SPY {v['edge_over_spy_after_costs']:+.2f} (t {v['t_spy']:+.2f})")
    print(f"  A less B {r['a_less_b']}\n  swings {w['swing_against_chance']:.2f} of chance's; edge at the same swings {w['edge_same_swings']:+.2f} (t {w['t_same_swings']:+.2f})")
    print(f"  exits {r['exits']}\n  Monday five {({k: v for k, v in r['monday_five'].items() if k != 'by_week'})}")


def main():
    import pandas as pd
    import engine_lab as lab
    caps = listing()
    nets = {r["ticker"] for f in REPORTS.glob("screen_2*.csv") for r in csv.DictReader(open(f, encoding="utf-8"))}
    live = Market(lab.download(sorted(set(caps) | nets | {"SPY", "IWM"}), False, "2027-01-01", "2025-06-01"), caps)
    assert live.days[-1] == LIVE[1], live.days[-1]
    rows, printed = committed(live.days)
    ratio = {k: p / live.raw[k[0] - 1, live.at[k[1]]] for k, p in printed.items()}
    same, split = sum(abs(v - 1) < 0.006 for v in ratio.values()), sum(abs(v - 1) >= 0.006 and is_split(v) for v in ratio.values())
    gone = [n for s, r in rows.items() for _, n, _ in r if not live.o[s, live.at[n]] > 0]
    print(f"{len(rows)} lists, {len(ratio)} listings, {len({n for _, n in ratio})} names; printed price is Yahoo's close for {same}, after a later split for {split}; "
          f"no open to buy at for {len(gone)}")
    if same + split < 0.95 * len(ratio):
        sys.exit("STOP: the printed prices do not match")
    pools = {s: live.pool(s) for s in rows}
    result = {"pass": 76, "registered": "2027-01-01", "left_out": LEFT_OUT,
              "prices": {"listings": len(ratio), "same": same, "after_a_split": split, "neither": sorted({n for (s, n), v in ratio.items() if abs(v - 1) >= 0.006 and not is_split(v)}),
                         "no_open_to_buy_at": {n: gone.count(n) for n in sorted(set(gone))}, "names": len({n for _, n in printed}),
                         "not_in_the_comparison": sorted({n for _, n in printed} - set(caps)), "pool_median": float(np.median([len(p) for p in pools.values()]))}}
    result["lists"], x = study(live, rows, pools, leave_one=True)
    result["lists"]["by_session"] = [{"day": d, **{k: round(100 * float(x[k][i]), 4) for k in ("net", "chance", "SPY", "IWM")}} for i, d in enumerate(x["days"])]
    show("THE LISTS", result["lists"])

    import pass14_screen_marky as p14
    past = lab.download(p14.smid_list() + lab.EXTRA, False, "2026-09-19", "2023-08-01")     # Pass 14's file, fetched 2026-09-23
    kept = int((past["Close"].iloc[-1] > 0).sum())
    if kept < 2180:
        print(f"NOTE: only {kept} names have a close on 2026-09-18. This is a later download: names that stopped trading since are missing")
    fund = lab.download(["IWM", "SPY"], False, "2026-09-19", "2023-08-01")
    past = pd.concat([past, fund.loc[:, fund.columns.get_level_values(1) == "IWM"].reindex(past.index)], axis=1)
    hist = Market(past, caps)
    sessions = [i for i, d in enumerate(hist.days) if REPLAY[0] <= d <= REPLAY[1]]
    pools = {s: hist.pool(s) for s in sessions}
    made = replay(hist, sessions, pools)
    result["replay"], _ = study(hist, made, pools)
    result["replay"]["names_with_a_close_on_the_last_day"] = kept
    result["replay"]["a_night"] = {"names_median": float(np.median([len(v) for v in made.values()])), "pool_median": float(np.median([len(pools[s]) for s in made])),
                                   "sessions_with_no_list": len(sessions) - len(made)}
    again = replay(live, sorted(rows), {s: live.pool(s) for s in rows})
    hit = sum(len({n for _, n, _ in rows[s]} & {n for _, n, _ in again.get(s, [])}) for s in rows)
    mine = sum(n in caps for r in rows.values() for _, n, _ in r)
    result["replay"]["same_screen"] = {"committed_listings_in_the_comparison": mine, "found_again": hit, "replayed_listings": sum(map(len, again.values()))}
    show("THE REPLAY", result["replay"])
    print("  ", result["replay"]["a_night"], result["replay"]["same_screen"])
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(result, indent=1, default=float) + "\n", encoding="ascii", newline="\n")
    print(f"\nwrote {OUT.relative_to(LAB.parent).as_posix()}")


def selftest():
    import pandas as pd
    rng = np.random.default_rng(5)
    assert np.allclose(daily(np.array([1.1, 1.21, 1.0])), [0.1, 0.1, 1 / 1.21 - 1])
    x = season({1: np.array([0.02, 0.04]), 2: np.array([0.06])}, 4)
    assert np.isnan(x[0]) and np.allclose(x[1:3], [0.02, 0.05]) and np.isnan(x[3])
    assert stays({0: "ab", 5: "a", 6: "b", 12: "a"}) == {(0, "a"): 0, (0, "b"): 0, (5, "a"): 0, (6, "b"): 6, (12, "a"): 12}
    d = rng.normal(0.1, 1, 400)
    assert abs(nw_t(d, 0) - d.mean() / (d.std() / 20)) < 1e-9 and abs(nw_t(np.repeat(d, 5), 20) / nw_t(d, 0) - 1) < 0.15
    assert is_split(2.001) and is_split(0.1) and is_split(1.5) and not is_split(1.07)
    c = np.array([[1.0, np.nan], [np.nan, 2.0], [3.0, np.nan]])
    assert np.array_equal(carried(c), np.array([[1.0, np.nan], [1.0, 2.0], [3.0, 2.0]]), equal_nan=True)

    days, names = pd.bdate_range("2025-06-02", "2026-12-31"), [f"A{i:02d}" for i in range(40)] + ["IWM", "SPY"]     # in sorted order
    n, k = len(days), len(names)
    close = 20 * np.exp(np.cumsum(rng.normal(0.0008, 0.02, (n, k)), axis=0))
    opens = np.vstack([close[:1], close[:-1]]) * np.exp(rng.normal(0, 0.004, (n, k)))
    close[-3:, 1] = np.nan                                                              # A01 stops trading
    vol = np.full((n, k), 1e6)
    vol[:, 2] = 1e4                                                                     # A02 trades too little
    field = {"Open": opens, "High": np.fmax(opens, close), "Low": np.fmin(opens, close), "Close": close, "Adj Close": close * 0.5, "Volume": vol}
    df = pd.concat({f: pd.DataFrame(v, index=days, columns=names) for f, v in field.items()}, axis=1)
    mk = Market(df, {m: 2e9 if m != "A03" else 2e11 for m in names[:40]})                # A03 is too large
    s = n - 30
    got = {mk.names[j] for j in mk.pool(s)}
    assert "A01" in got and not got & {"A02", "A03", "SPY", "IWM"} and len(got) >= 30, sorted(got)
    assert np.allclose(mk.legs(s, 5)[0], close[s] / opens[s]) and mk.last[-1, 1] == mk.last[-4, 1]
    lists = {s + i: np.array([0, 1, 4 + i % 3, 9]) for i in range(20)}
    pools = {i: mk.pool(i) for i in lists}
    r, y, on = compare(mk, lists, pools)
    by_hand = np.mean([mk.last[s + 2, j] / mk.o[s, j] for j in lists[s]]) / np.mean([mk.last[s + 1, j] / mk.o[s, j] for j in lists[s]]) - 1
    assert r["sessions"] == 24 and abs(daily(mean_worth(mk.legs(s, 5), lists[s]))[2] - by_hand) < 1e-12
    assert abs(r["edge_over_spy_after_costs"] - (r["a_week"]["net"] - r["a_week"]["SPY"] - 0.2)) < 1e-9
    everyone = compare(mk, {i: pools[i] for i in pools}, pools)[0]
    assert abs(everyone["edge_over_chance"]) < 1e-12
    alone = without_one(mk, lists, y["chance"], on)
    direct = compare(mk, {i: v[v != 9] for i, v in lists.items()}, pools)[0]
    assert abs(alone["A09"] - direct["edge_over_chance"]) < 1e-9 and len(alone) == 6
    luck = random_seasons(mk, {i: v.tolist() for i, v in lists.items()}, pools, y["chance"], on)
    assert len(luck) == SEASONS and abs(luck.mean()) < 4 * luck.std() / 40
    good = {"edge_over_chance": 1.0, "t": 2.5, "halves": [0.5, 1.5], "edge_over_spy_after_costs": 1.0, "t_spy": 1.0, "halves_spy": [1, 1]}
    assert reading(good, 0.01, 0.99, 0.2)["against_chance"] == "picks better than chance" and not reading(good, 0.01, 0.99, 0.2)["beats_spy"]
    assert reading(good, 0.01, 0.99, -0.1)["against_chance"] == reading(good, 0.06, 0.94)["against_chance"] == "no difference that can be seen"
    assert reading({**good, "edge_over_chance": -1, "t": -2.1, "halves": [-1, -1]}, 0.99, 0.01)["against_chance"] == "picks worse than chance"
    j, t = 5, n - 25                                                                    # the printed exit, by hand
    low = 0.999
    d = next((i for i in range(t, t + 19) if mk.last[i, j] < mk.last[t - 1, j] * low), None)
    want = mk.last[t + 19, j] / mk.o[t, j] if d is None else mk.o[d + 1, j] / mk.o[t, j] * mk.last[t + 19, mk.at["SPY"]] / mk.o[d + 1, mk.at["SPY"]]
    assert abs(printed_exit(mk, t, j, low, 20) - want) < 1e-12

    hits = 0                                                                            # the cheap test never hides a name the screen shows
    for i in range(1500):
        trend, swing = rng.uniform(0, 0.003), rng.uniform(0.008, 0.03)
        c = 20 * np.exp(np.cumsum(rng.normal(trend, swing, 420)))
        c[-rng.integers(3, 25):] *= rng.uniform(0.8, 0.97)
        shown = ds.tier(ds.analyze(c.tolist()))
        hits += bool(shown)
        assert could_be(c) or not shown, i
    assert hits >= 20, hits
    print(f"selftest ok ({hits} made-up names on the net)")


if __name__ == "__main__":
    selftest() if sys.argv[1:] == ["selftest"] else main()
