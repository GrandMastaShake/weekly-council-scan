#!/usr/bin/env python3
"""Pass 74 -- the telecom sign: while the S&P 500 is under its 40-week average,
does telecom over its own say the market is nearly out? Registered in
lab/README.md (Pass 74) before any run.

    python -I lab/pass74_telecom_sign.py            # full run, writes lab/results/pass74_telecom_sign.json
    python -I lab/pass74_telecom_sign.py selftest   # the pure functions only, no files

Two files of Kenneth French's data library (fetched once into lab/cache/, read
from the zip, never committed), and the S&P 500 and FSTCX from Yahoo.
"""
from __future__ import annotations

import hashlib
import json
import pickle
import sys
import zipfile
from datetime import date, timedelta
from pathlib import Path

import numpy as np
import pandas as pd

LAB = Path(__file__).resolve().parent
CACHE = LAB / "cache"
OUT = LAB / "results" / "pass74_telecom_sign.json"
SITE = "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/"
FILES = {"industries": "12_Industry_Portfolios_daily_CSV.zip", "factors": "F-F_Research_Data_Factors_daily_CSV.zip"}
LAST, HALF, SEEN = "1986-12-26", "1958-01-01", "1987-01-01"
WEEKS, RUN, HORIZON = 40, 5, 13
BANDS = (0.03, 0.08)                      # the S&P's distance under its average
MIN_SHIFT, DRAWS, SEED = 26, 10000, 20261231
NEIGHBORS = {"30 weeks": {"n": 30}, "50 weeks": {"n": 50}, "out within 8": {"h": 8}, "out within 26": {"h": 26}}


# ---------------------------------------------------------------- pure

def weekly(s):
    """The last close of each week that ends on a Friday. Saturday sessions
    (to 1952) are in French's files and not in Yahoo's S&P, so they count to
    the next week for both. A week without a session does not exist."""
    return s.resample("W-FRI").last().dropna()


def out_within(over, h):
    """For each week: does a run of RUN weeks over the average begin in the
    next h weeks, and is that known yet?"""
    n = len(over)
    start = np.array([i + RUN <= n and bool(over[i:i + RUN].all()) for i in range(n)])
    c = np.concatenate([[0], np.cumsum(start)])
    i = np.arange(n)
    return c[np.minimum(i + h, n - 1) + 1] - c[np.minimum(i + 1, n)] > 0, i + h + RUN <= n


def funks(cold, over):
    """A number for each cold week; a new funk after RUN weeks over the average."""
    out, k, streak = np.full(len(cold), -1), -1, RUN
    for i in range(len(cold)):
        if cold[i]:
            k += streak >= RUN
            out[i] = k
        streak = streak + 1 if over[i] else 0
    return out


def tally(band, on, y):
    """[band][sign off, on][weeks, weeks that were out in time]"""
    key = band * 2 + on.astype(int)
    return np.stack([np.bincount(key, minlength=6), np.bincount(key, weights=y.astype(float), minlength=6)], axis=-1).reshape(3, 2, 2).astype(float)


def gap(t):
    """The controlled gap of a tally, or of a stack of them, in points."""
    n, s = t[..., 0], t[..., 1]
    with np.errstate(invalid="ignore", divide="ignore"):
        d = np.nan_to_num(s[..., 1] / n[..., 1] - s[..., 0] / n[..., 0])
        w = np.nan_to_num(n[..., 0] * n[..., 1] / n.sum(-1))
        return 100 * (w * d).sum(-1) / w.sum(-1)


def plain(x):
    """The same document with None where a number does not exist."""
    if isinstance(x, dict):
        return {k: plain(v) for k, v in x.items()}
    if isinstance(x, list):
        return [plain(v) for v in x]
    return None if isinstance(x, float) and x != x else x


def share(y):
    return 100 * float(y.mean()) if len(y) else None


def study(mkt, sec, n=WEEKS, h=HORIZON, first=None, last=LAST, resample=False):
    """Weekly closes of the market and of one sector on the same weeks."""
    line, own = mkt.rolling(n).mean(), sec.rolling(n).mean()
    dist = (mkt / line - 1).to_numpy()
    over, cold = dist > 0, dist < 0
    out, known = out_within(over, h)
    ok = known & line.notna().to_numpy() & own.notna().to_numpy()
    ok &= np.asarray(mkt.index >= (first or mkt.index[0])) & np.asarray(mkt.index <= (last or mkt.index[-1]))
    at = np.flatnonzero(ok)
    assert len(at) == at[-1] - at[0] + 1, "the window has a hole"
    on_all = (sec > own).to_numpy()[at]
    c = np.flatnonzero(cold[at])
    band, y, on = np.digitize(-dist[at][c], BANDS), out[at][c], on_all[c]
    f = np.unique(funks(cold, over)[at][c], return_inverse=True)[1]
    t, day = tally(band, on, y), mkt.index[at][c]
    real = float(gap(t))
    slid = np.array([gap(tally(band, np.roll(on_all, k)[c], y)) for k in range(MIN_SHIFT, len(at) - MIN_SHIFT + 1)])
    ahead = (mkt.shift(-HORIZON) / mkt - 1).to_numpy()[at][c]
    r = {"from": str(mkt.index[at[0]].date()), "to": str(mkt.index[at[-1]].date()), "weeks": len(at), "cold_weeks": len(c), "on": int(on.sum()), "off": int((~on).sum()),
         "funks": int(f.max() + 1), "funks_with_sign_on": len(set(f[on])), "out_on_pct": share(y[on]), "out_off_pct": share(y[~on]),
         "raw_gap": share(y[on]) - share(y[~on]), "controlled_gap": real,
         "bands": [{"on": int(b[1, 0]), "off": int(b[0, 0]), "out_on_pct": 100 * b[1, 1] / b[1, 0] if b[1, 0] else None, "out_off_pct": 100 * b[0, 1] / b[0, 0] if b[0, 0] else None} for b in t],
         "shifts": len(slid), "shifts_that_reach_it_pct": 100 * float(np.mean(slid >= real)), "shifted_median": float(np.nanmedian(slid)), "shifted_95th": float(np.nanpercentile(slid, 95)),
         "market_next_13_weeks_pct": {"on": 100 * float(ahead[on].mean()), "off": 100 * float(ahead[~on].mean())}}
    if resample:
        k = f.max() + 1
        per = np.stack([tally(band[f == j], on[f == j], y[f == j]) for j in range(k)])
        g = gap(np.tensordot(np.random.default_rng(SEED).multinomial(k, np.full(k, 1 / k), size=DRAWS), per, axes=1))
        r["resampled_5_95"] = [float(x) for x in np.nanpercentile(g, [5, 95])]
        r["resamples_without_a_gap"] = int(np.isnan(g).sum())
        r["halves"] = {name: {"controlled_gap": float(gap(tally(band[m], on[m], y[m]))), "on": int(on[m].sum()), "off": int((~on[m]).sum()), "out_on_pct": share(y[m & on]), "out_off_pct": share(y[m & ~on])}
                       for name, m in (("to 1957", np.asarray(day < HALF)), ("from 1958", np.asarray(day >= HALF)))}
    return r


def lines_1_2(r):
    return bool(r["controlled_gap"] >= 10.0), bool(r["shifts_that_reach_it_pct"] < 5.0)


def verdict(r):
    a, b = lines_1_2(r)
    v = {"1 gap of ten points": a, "2 fewer than 5% of shifts": b, "3 middle 90% above zero": bool(r["resampled_5_95"][0] > 0),
         "4 above zero in each half": all(h["controlled_gap"] > 0 for h in r["halves"].values())}
    thin = r["on"] < 100 or r["funks_with_sign_on"] < 10
    return v, "too thin" if thin else "holds" if all(v.values()) else "does not hold"


def first_block(text):
    """French's layout: words, a header that starts with a comma, then rows
    that start with an eight-digit date. Only the first block is read (the
    value-weighted one). Returns the frame and the words above it."""
    words, names, rows, days = [], None, [], []
    for ln in text.splitlines():
        cells = [x.strip() for x in ln.split(",")]
        if names is None:
            if cells[0] == "" and len(cells) > 2:
                names = cells[1:]
            else:
                words.append(ln.strip())
        elif len(cells[0]) == 8 and cells[0].isdigit():
            days.append(cells[0])
            rows.append([float(x) for x in cells[1:len(names) + 1]])
        elif rows:
            break
    d = pd.DataFrame(rows, index=pd.to_datetime(days, format="%Y%m%d"), columns=names)
    assert d.index.is_monotonic_increasing and d.index.is_unique
    return d.mask(d <= -99), " ".join(w for w in words if w)


# ---------------------------------------------------------------- data

def french(key):
    path = CACHE / f"pass74_{key}" / FILES[key]
    if not path.exists():
        import urllib.request
        with urllib.request.urlopen(SITE + FILES[key], timeout=60) as r:
            raw = r.read(20_000_001)
        assert len(raw) <= 20_000_000, "far larger than announced"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(raw)
    with zipfile.ZipFile(path) as z:
        (member,) = z.infolist()
        assert member.file_size < 60_000_000
        d, words = first_block(z.read(member).decode("latin-1"))
    return d, {"file": FILES[key], "bytes": path.stat().st_size, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "says": words[:300],
               "first": str(d.index[0].date()), "last": str(d.index[-1].date()), "days": len(d)}


def yahoo():
    path = CACHE / f"pass74_yahoo_{date.today().isoformat()}.pkl"
    if path.exists():
        return pickle.loads(path.read_bytes())
    import yfinance as yf
    out = {}
    for t in ("^GSPC", "FSTCX"):
        s = yf.Ticker(t).history(start="1927-01-01", auto_adjust=True)       # "max" stops at 99 years
        s = s["Close"]
        s.index = pd.DatetimeIndex([i.date() for i in s.index])
        out[t] = s[s > 0]
    CACHE.mkdir(parents=True, exist_ok=True)
    path.write_bytes(pickle.dumps(out))
    return out


# ---------------------------------------------------------------- run

def selftest():
    F, T = False, True
    over = np.array([F, F, T, T, F, T, T, T, T, T, F, T])
    y, known = out_within(over, 4)
    assert y[:4].tolist() == [F, T, T, T] and known.tolist() == [T] * 4 + [F] * 8      # the run begins in week 5
    assert funks(~over, over).tolist() == [0, 0, -1, -1, 0, -1, -1, -1, -1, -1, 1, -1]
    t = np.array([[[10, 2], [10, 7]], [[30, 3], [10, 4]], [[5, 0], [0, 0]]], dtype=float)
    assert abs(gap(t) - (5 * 50 + 7.5 * 30) / 12.5) < 1e-9
    assert np.allclose(gap(np.stack([t, 2 * t])), gap(t))
    band, on, z = np.array([0, 0, 1, 2]), np.array([T, F, T, F]), np.array([T, F, T, F])
    assert tally(band, on, z)[0].tolist() == [[1, 0], [1, 1]] and tally(band, on, z)[..., 0].sum() == 4
    s = pd.Series([1.0, 2.0, 3.0, 4.0], index=pd.to_datetime(["1950-01-05", "1950-01-06", "1950-01-07", "1950-01-13"]))
    assert weekly(s).tolist() == [2.0, 4.0]                                            # the Saturday belongs to the next week
    d, words = first_block("Made up\n\n  Average Value Weighted Returns -- Daily\n,A ,Telcm\n19260701,  0.10, -99.99\n19260702, -0.20,  0.30\n\n  Average Equal Weighted\n,A ,Telcm\n19260701, 9, 9\n")
    assert list(d.columns) == ["A", "Telcm"] and len(d) == 2 and np.isnan(d.Telcm.iloc[0]) and "Value Weighted" in words
    rng, ix = np.random.default_rng(5), pd.date_range("1930-01-03", periods=900, freq="W-FRI")
    m, q = (pd.Series(100 * np.exp(np.cumsum(rng.normal(0, 0.02, 900))), index=ix) for _ in range(2))
    a = study(m, q, last="1945-12-28", resample=True)
    assert a["on"] + a["off"] == a["cold_weeks"] and abs(a["controlled_gap"]) < 40 and a["shifts"] == a["weeks"] - 51
    line, own = m.rolling(WEEKS).mean(), q.rolling(WEEKS).mean()
    cut = [i for i in range(500, 800) if m.iloc[i] < line.iloc[i] and q.iloc[i] < own.iloc[i]][-1]   # a cold week with the sign off
    late, end = q.copy(), str(ix[cut].date())
    late.iloc[cut + 1:] *= 3
    assert plain(study(m, q, last=end)) == plain(study(m, late, last=end))             # nothing after a week may move its sign,
    assert plain(study(m, q.shift(-1), last=end)) != plain(study(m, late.shift(-1), last=end))       # and this check sees a one-week peek
    print("selftest ok")


def main(argv):
    selftest()
    if len(argv) > 1 and argv[1] == "selftest":
        return
    ind, about_ind = french("industries")
    fac, about_fac = french("factors")
    assert "value weight" in about_ind["says"].lower(), about_ind["says"]
    bars = yahoo()
    over_friday = date.today() - timedelta(days=(date.today().weekday() - 4) % 7 or 7)  # the last Friday before today
    spx = weekly(bars["^GSPC"][:str(over_friday)])
    sectors = {k: weekly((1 + ind[k] / 100).cumprod()).reindex(spx.index, method="ffill") for k in ind.columns}
    first = spx.index[WEEKS - 1]
    print("read:", about_ind, about_fac, "| S&P", spx.index[0].date(), spx.index[-1].date(), "| first week", first.date())
    print("missing in Telcm to 1986:", int(ind.Telcm[:LAST].isna().sum()))
    market = weekly((1 + (fac["Mkt-RF"] + fac["RF"]) / 100).cumprod())
    both = pd.concat([bars["^GSPC"].pct_change(), (fac["Mkt-RF"] + fac["RF"]) / 100], axis=1).loc["1928":"1986"].dropna()
    print("daily correlation of the S&P and French's market, 1928-1986:", round(float(both.corr().iloc[0, 1]), 4))

    main_ = study(spx, sectors["Telcm"], first=first, resample=True)
    main_["lines"], main_["verdict"] = verdict(main_)
    near = {k: study(spx, sectors["Telcm"], first=first, **kw) for k, kw in NEIGHBORS.items()}
    for r in near.values():
        r["meets_lines_1_and_2"] = all(lines_1_2(r))
    main_["solid"] = main_["verdict"] == "holds" and sum(r["meets_lines_1_and_2"] for r in near.values()) >= 3
    every = {k: study(spx, s, first=first) for k, s in sectors.items()}
    own_market = study(market, weekly((1 + ind.Telcm / 100).cumprod()).reindex(market.index, method="ffill"), first=first, resample=True)
    fund = weekly(bars["FSTCX"][:str(over_friday)]).reindex(spx.index)
    seen = {"FSTCX": study(spx, fund, first=SEEN, last=None, resample=True),
            "French's telecom": study(spx, sectors["Telcm"], first=SEEN, last=about_ind["last"], resample=True)}

    def show(name, r):
        extra = f" mid90 {r['resampled_5_95'][0]:+.1f}..{r['resampled_5_95'][1]:+.1f} halves {[(k, round(v['controlled_gap'], 1), v['on'], v['off']) for k, v in r['halves'].items()]}" if "halves" in r else ""
        print(f"{name:18s} {r['from']}..{r['to']} cold {r['cold_weeks']} on {r['on']}/off {r['off']} funks {r['funks']} ({r['funks_with_sign_on']} on) | out on {r['out_on_pct']:.1f}% off {r['out_off_pct']:.1f}% raw {r['raw_gap']:+.1f}"
              f" | controlled {r['controlled_gap']:+.1f} shifts reaching {r['shifts_that_reach_it_pct']:.1f}% (median {r['shifted_median']:+.1f}, 95th {r['shifted_95th']:+.1f}){extra}")
    show("TELECOM", main_)
    print("  bands", [(b["on"], b["off"], b["out_on_pct"] and round(b["out_on_pct"], 1), b["out_off_pct"] and round(b["out_off_pct"], 1)) for b in main_["bands"]])
    print("  next 13 weeks", main_["market_next_13_weeks_pct"], "|", main_["lines"], "->", main_["verdict"], "| solid", main_["solid"])
    for k, r in near.items():
        show("  " + k, r)
    for k, r in sorted(every.items(), key=lambda x: -x[1]["controlled_gap"]):
        show("  " + k, r)
    show("French's market", own_market)
    for k, r in seen.items():
        show("SEEN " + k, r)
    doc = {"pass": 74, "run": date.today().isoformat(), "sources": [about_ind, about_fac], "primary": main_, "neighbors": near, "all_industries": every, "french_market": own_market, "seen_1987_on": seen}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(plain(doc), fh, indent=1, allow_nan=False)
        fh.write("\n")


if __name__ == "__main__":
    main(sys.argv)
