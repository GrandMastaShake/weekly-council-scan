#!/usr/bin/env python3
"""Pass 68 -- four flags on every booked pick, and the book's market exposure: a forward record.

Each Monday W, once the Council's week is booked and the Arena file for W is
written, one row goes into lab/flags_ledger.json: every booked position, its
weight, and the numbers behind four flags taken from dividend-adjusted daily
bars dated before W (jumped, under200, heavy, reported), with each position's
60-session beta to SPY. The ledger is append-only. Nothing in any book
changes and no desk reads this.

Registered in lab/README.md (Pass 68) before its first row.

    python lab/forward_flags.py          # log this Monday if it is not logged, score, rewrite FLAGS.md
    python lab/forward_flags.py score    # rescore only
    python lab/forward_flags.py smoke P  # plumbing: log to a scratch ledger at path P, write no page
"""
from __future__ import annotations

import statistics
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import engine_lab as lab  # noqa: E402
import forward_sleeve as fs  # noqa: E402
import pass15_exits as p15  # noqa: E402

LEDGER = lab.LAB / "flags_ledger.json"
PAGE = lab.LAB / "FLAGS.md"
DATA = lab.RESULTS / "flags.json"
CURRENT = lab.ROOT / "portfolio" / "current.yaml"
ARENA = lab.ROOT / "arena"

JUMP = 0.05            # more than 5% over the last five sessions before W
LONG = 200             # sessions in the long average
HEAVY = 0.20           # share of its book
REPORT_DAYS = 10       # calendar days before W
BETA_SESSIONS = 60
READ_WEEKS = 40
MIN_SPLIT = 15
T_LINE = 2.24
CLOSE_ET = (16, 0)
FLAGS = ("jumped", "under200", "heavy", "reported")
# the four registered reads: flag, pool, the sign a holding flag must have
READS = (("jumped", "council", -1), ("under200", "all", -1), ("heavy", "all", -1), ("reported", "all", +1))


# ------------------------------------------------------------------------------------------------ the flags
def beta_of(name_closes, spy_closes, n=BETA_SESSIONS):
    """Slope of the name's daily returns on SPY's over the last n sessions; None when either is short."""
    if len(name_closes) < n + 1 or len(spy_closes) < n + 1:
        return None
    a = [name_closes[i] / name_closes[i - 1] - 1 for i in range(len(name_closes) - n, len(name_closes))]
    b = [spy_closes[i] / spy_closes[i - 1] - 1 for i in range(len(spy_closes) - n, len(spy_closes))]
    mb = statistics.fmean(b)
    var = sum((x - mb) ** 2 for x in b)
    if var <= 0:
        return None
    ma = statistics.fmean(a)
    return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / var


def flags_of(closes, weight, report_dates, W):
    """The numbers and the four flags for one position. `closes` are the closes dated before W, oldest first."""
    r5 = closes[-1] / closes[-6] - 1 if len(closes) >= 6 else None
    vs_long = closes[-1] / statistics.fmean(closes[-LONG:]) - 1 if len(closes) >= LONG else None
    lo = lab._plus(W, -REPORT_DAYS)
    last = max((d for d in report_dates or [] if lo <= d < W), default=None)
    return {"r5": r5, "vs200": vs_long, "reported_on": last,
            "jumped": None if r5 is None else r5 > JUMP,
            "under200": None if vs_long is None else vs_long < 0,
            "heavy": weight >= HEAVY,
            "reported": last is not None}


def is_late(W, now):
    """A row written after the close of W's Friday is late."""
    friday, day = lab._plus(W, 4), now.date().isoformat()
    return day > friday or (day == friday and (now.hour, now.minute) >= CLOSE_ET)


# ------------------------------------------------------------------------------------------------ the books
def council_positions(W, path=CURRENT):
    """[(ticker, weight)] of the Council's booked week W; [] when no book for W is on file."""
    import yaml
    if not path.exists():
        return []
    doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    if str(doc.get("week")) != W:
        return []
    return [(p["ticker"], float(p["weight"])) for p in doc.get("positions") or [] if p.get("direction", "long") == "long"]


def arena_positions(W, folder=ARENA):
    """[(ticker, weight)] of every valid Arena entry for W, one pool, no names; None when the file is not there."""
    import yaml
    path = folder / f"{W}.yaml"
    if not path.exists():
        return None
    doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    out = []
    for pl in doc.get("players") or []:
        if not pl.get("valid", True) or "council" in str(pl.get("player", "")).lower():
            continue
        out += [(p["ticker"], float(p["weight"])) for p in pl.get("picks") or []]
    return out


def bars(tickers, start, end):
    """{ticker: Series} of adjusted daily bars, and the tickers that came back empty."""
    tickers = sorted(set(tickers) | {"SPY"})
    adj = {t: lab.Series(r) for t, r in lab.bars_by_ticker(lab.download(tickers, True, end, start)).items()}
    missing = [t for t in tickers if t not in adj or not adj[t].dates]
    if "SPY" in missing:
        raise SystemExit("SPY came back empty; delete today's file in lab/cache and rerun")
    return adj, missing


def build_row(W, council, arena, adj, cal, now):
    spy = [r["close"] for r in adj["SPY"].rows if r["date"] < W]

    def one(t, w):
        s = adj.get(t)
        closes = [r["close"] for r in s.rows if r["date"] < W] if s else []
        if len(closes) < 6:
            return {"t": t, "w": w, "unpriced": True}
        b = beta_of(closes, spy)
        return dict({"t": t, "w": w, "beta": b}, **flags_of(closes, w, cal.get(t), W))
    c, a = [one(t, w) for t, w in council], [one(t, w) for t, w in arena]
    betas = [p["w"] * p["beta"] for p in c if p.get("beta") is not None]
    return {"W": W, "logged_at": now.isoformat(), "late": is_late(W, now), "council": c, "arena": a,
            "council_beta": sum(betas) if c and len(betas) == len(c) else None}


def log_week(W, ledger, path, now):
    if any(r["W"] == W for r in ledger["rows"]):
        print(f"  {W} is already in the ledger; nothing to log")
        return
    arena = arena_positions(W)
    if arena is None:
        print(f"  arena/{W}.yaml is not on file yet: {W} is not logged on this run")
        return
    council = council_positions(W)
    names = sorted({t for t, _ in council + arena})
    if not names:
        print(f"  no booked position for {W}; nothing to log")
        return
    adj, missing = bars(names, lab._plus(W, -430), W)
    cal = lab.earnings_calendar(names, max_age_days=6)
    row = build_row(W, council, arena, adj, cal, now)
    row["empty_price_tickers"] = missing
    ledger["rows"].append(row)
    ledger["rows"].sort(key=lambda r: r["W"])
    fs.write_json(path, ledger)
    up = [p["t"] for p in row["council"] if any(p.get(f) for f in FLAGS)]
    print(f"  logged {W}: {len(council)} Council and {len(arena)} Arena positions; Council names with a flag up: {', '.join(up) or 'none'}"
          f"{' (late)' if row['late'] else ''}")


# ------------------------------------------------------------------------------------------------ scoring
def score_week(row, returns, spy):
    """One scored week: each position's return less SPY's, and each flag's difference by pool.

    `returns` maps a ticker to its return from W's open to Friday's close; a position without one is left out."""
    pools = {"council": [dict(p, x=returns[p["t"]] - spy) for p in row["council"] if returns.get(p["t"]) is not None],
             "arena": [dict(p, x=returns[p["t"]] - spy) for p in row["arena"] if returns.get(p["t"]) is not None]}
    pools["all"] = pools["council"] + pools["arena"]
    diff = {}
    for pool, ps in pools.items():
        for f in FLAGS:
            on = [p["x"] for p in ps if p.get(f) is True]
            off = [p["x"] for p in ps if p.get(f) is False]
            diff[f"{f}/{pool}"] = {"on": len(on), "off": len(off),
                                   "d": statistics.fmean(on) - statistics.fmean(off) if on and off else None}
    c = pools["council"]
    book = sum(p["w"] * (p["x"] + spy) for p in c) if c else None
    inv = sum(p["w"] for p in c)
    return {"W": row["W"], "spy": spy, "diff": diff, "positions": {k: len(v) for k, v in pools.items()},
            "council_return": book, "council_alpha": None if book is None else book - spy,
            "council_beta": row.get("council_beta"), "council_invested": inv,
            "council_beta_adjusted": None if book is None or row.get("council_beta") is None else book - row["council_beta"] * spy}


def read_flag(weeks, flag, pool, sign):
    """The registered reading of one flag on one pool over the scored weeks."""
    ds = [w["diff"][f"{flag}/{pool}"]["d"] for w in weeks]
    ds = [d for d in ds if d is not None]
    out = {"flag": flag, "pool": pool, "split_weeks": len(ds), "mean": statistics.fmean(ds) if ds else None,
           "nw_t": p15.nw_t(ds, 3) if len(ds) >= 3 else None,
           "on": sum(w["diff"][f"{flag}/{pool}"]["on"] for w in weeks), "off": sum(w["diff"][f"{flag}/{pool}"]["off"] for w in weeks)}
    if len(weeks) < READ_WEEKS:
        out["status"] = f"too early ({len(weeks)} of {READ_WEEKS} scored weeks)"
    elif len(ds) < MIN_SPLIT:
        out["status"] = f"cannot be read ({len(ds)} split weeks; {MIN_SPLIT} are needed)"
    elif out["nw_t"] is not None and sign * out["nw_t"] >= T_LINE:
        out["status"] = "HOLDS"
    else:
        out["status"] = "does not hold"
    return out


def exposure(weeks):
    c = [w for w in weeks if w["council_alpha"] is not None]
    up, down = [w["council_alpha"] for w in c if w["spy"] > 0], [w["council_alpha"] for w in c if w["spy"] <= 0]
    adj = [w["council_beta_adjusted"] for w in c if w["council_beta_adjusted"] is not None]
    betas = [w["council_beta"] for w in c if w["council_beta"] is not None]
    m = lambda xs: statistics.fmean(xs) if xs else None  # noqa: E731
    return {"weeks": len(c), "up_weeks": len(up), "alpha_up": m(up), "down_weeks": len(down), "alpha_down": m(down),
            "mean_beta": m(betas), "beta_adjusted": m(adj), "beta_adjusted_t": p15.nw_t(adj, 3) if len(adj) >= 3 else None}


def score(ledger, adj, latest):
    weeks, waiting, late = [], [], []
    for r in ledger["rows"]:
        W, friday = r["W"], lab._plus(r["W"], 4)
        if r["late"]:
            late.append(W)
            continue
        spy = fs.hold_to(adj["SPY"], W, friday) if latest >= friday else None
        if spy is None:
            waiting.append(W)
            continue
        names = {p["t"] for p in r["council"] + r["arena"]}
        rets = {t: fs.hold_to(adj[t], W, friday) if t in adj else None for t in names}
        weeks.append(score_week(r, rets, spy))
    reads = [read_flag(weeks, f, pool, s) for f, pool, s in READS]
    others = [read_flag(weeks, f, pool, -1 if f != "reported" else 1) for f in FLAGS for pool in ("council", "arena", "all")
              if (f, pool) not in {(a, b) for a, b, _ in READS}]
    return {"scored_weeks": len(weeks), "waiting": waiting, "late": late, "reads": reads, "others": others,
            "exposure": exposure(weeks), "weeks": weeks}


# ------------------------------------------------------------------------------------------------ the page
def write_page(ledger, res, generated, latest):
    P = lambda x, d=2: "--" if x is None else f"{100 * x:+.{d}f}%"  # noqa: E731
    T = lambda x: "--" if x is None else f"{x:+.2f}"  # noqa: E731
    names = {"jumped": "up more than 5% the week before", "under200": "under its 200-day average",
             "heavy": "20% of its book or more", "reported": "reported in the ten days before"}
    pools = {"council": "the Council's positions", "arena": "the Arena's positions", "all": "all positions"}
    out = ["# Four flags on every booked pick", "",
           "Facts known before Monday's open, written beside each booked position and scored after Friday's close (lab Pass 68).",
           "Lab only: no book changes, no desk reads this, and it is not advice. `lab/forward_flags.py` regenerates this page from",
           "`lab/flags_ledger.json`, which is append-only; edits by hand are overwritten.", "",
           f"Last run: {generated}. Prices through {latest}. Weeks logged: {len(ledger['rows'])}; scored: **{res['scored_weeks']}**; "
           f"waiting on their close: {len(res['waiting'])}; late (not scored): {len(res['late'])}.", "",
           f"Nothing is read before {READ_WEEKS} scored weeks. Until then the numbers below show direction, not proof.", "",
           "## The four registered reads", "",
           "| Flag | On | Flagged / unflagged positions | Split weeks | Mean weekly difference | Newey-West t | Status |", "|---|---|---|---|---|---|---|"]
    for r in res["reads"]:
        out.append(f"| {names[r['flag']]} | {pools[r['pool']]} | {r['on']} / {r['off']} | {r['split_weeks']} | {P(r['mean'])} | {T(r['nw_t'])} | {r['status']} |")
    out += ["", f"The difference is the flagged positions' mean return over SPY less the unflagged ones', Monday's open to Friday's close, in weeks",
            f"where both exist. A flag holds at t of -{T_LINE} or lower (+{T_LINE} or higher for the earnings flag) with at least {MIN_SPLIT} split weeks.", "",
            "## Every flag on every pool (shown, not judged)", "",
            "| Flag | On | Flagged / unflagged | Split weeks | Mean weekly difference | t |", "|---|---|---|---|---|---|"]
    for r in res["others"]:
        out.append(f"| {names[r['flag']]} | {pools[r['pool']]} | {r['on']} / {r['off']} | {r['split_weeks']} | {P(r['mean'])} | {T(r['nw_t'])} |")
    e = res["exposure"]
    out += ["", "## The Council book's market exposure (shown, not judged)", "",
            f"Scored Council weeks: {e['weeks']}. Mean logged beta of the book: {T(e['mean_beta'])}.", "",
            "| | Weeks | Book less SPY, per week |", "|---|---|---|",
            f"| Weeks SPY rose | {e['up_weeks']} | {P(e['alpha_up'])} |", f"| Weeks SPY fell | {e['down_weeks']} | {P(e['alpha_down'])} |",
            f"| Book less its beta times SPY | {e['weeks']} | {P(e['beta_adjusted'])} (t {T(e['beta_adjusted_t'])}) |", "",
            "The book here is names and booked weights with no stops and cash at zero; it is not the Tracker's official return.", ""]
    if ledger["rows"]:
        r = ledger["rows"][-1]
        out += [f"## The Council's book for the week of {r['W']}", ""]
        if r["council"]:
            out += ["| Name | Weight | Week before | Against its 200-day | Beta | Last report | Flags up |", "|---|---|---|---|---|---|---|"]
            for p in r["council"]:
                if p.get("unpriced"):
                    out.append(f"| {p['t']} | {100 * p['w']:.1f}% | no prices | | | | |")
                    continue
                up = ", ".join(f for f in FLAGS if p.get(f)) or "none"
                out.append(f"| {p['t']} | {100 * p['w']:.1f}% | {P(p['r5'], 1)} | {P(p['vs200'], 1)} | {T(p['beta'])} | {p['reported_on'] or '--'} | {up} |")
            out += ["", f"Book beta: {T(r.get('council_beta'))}. Arena positions logged beside it: {len(r['arena'])}.{' Logged late: not scored.' if r['late'] else ''}"]
        else:
            out.append(f"No Council book on file for the week. Arena positions logged: {len(r['arena'])}.")
    return "\n".join(out) + "\n"


def main(argv):
    mode = argv[1] if len(argv) > 1 else "run"
    path = Path(argv[2]) if mode == "smoke" else LEDGER
    ledger = fs.load_ledger(path) if path.exists() else {}
    ledger = {"registered": "lab/README.md, Pass 68", "rows": ledger.get("rows", [])}
    now = datetime.now().astimezone()
    if mode in ("run", "smoke"):
        log_week(fs.monday_of(now.date().isoformat()), ledger, path, now)
    if not ledger["rows"]:
        print("  no rows yet")
        return 0
    names = sorted({p["t"] for r in ledger["rows"] for p in r["council"] + r["arena"]})
    adj, _ = bars(names, lab._plus(ledger["rows"][0]["W"], -10), lab._plus(now.date().isoformat(), 1))
    latest = adj["SPY"].dates[-1]
    res = score(ledger, adj, latest)
    text = write_page(ledger, res, now.strftime("%Y-%m-%d %H:%M"), latest)
    print(text)
    if mode != "smoke":
        with open(PAGE, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
        fs.write_json(DATA, {"generated": now.isoformat(), "latest": latest, **res})
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
