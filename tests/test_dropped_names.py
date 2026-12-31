"""A name Yahoo drops from a batch is asked for again before the prices are kept
(needs pandas and yfinance; skipped without)."""
import subprocess
import sys
from pathlib import Path

import pytest

LAB = Path(__file__).resolve().parents[1] / "lab"

CHECK = """
import sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import numpy as np, pandas as pd, yfinance as yf
import engine_lab as lab
root, asked, drop, days = Path(sys.argv[2]), [], {}, 8
def frame(names, v, empty=(), n=None):
    ix = pd.bdate_range("2026-12-09", periods=n or days)
    f = pd.DataFrame(v, index=ix, columns=pd.MultiIndex.from_product([["Open", "Close", "Volume"], names]))
    for t in empty:
        f.loc[:, (slice(None), t)] = np.nan
    return f
def fake(chunk, **kw):
    asked.append(list(chunk))
    f = frame(chunk, float(len(asked)), [t for t in chunk if drop.get(t, 0) > 0])
    for t in chunk:
        drop[t] = drop.get(t, 0) - 1
        if t == "STRAY":                                              # gone for good, with one stray last close
            f.loc[f.index[:-1], (slice(None), t)] = np.nan
            if len(asked) == 1:
                f.loc[:, (slice(None), t)] = np.nan
    return f
yf.download = fake
def case(name, tickers, **drops):
    asked.clear(); drop.clear(); drop.update(drops)
    lab.CACHE = root / name
    return lab.download(tickers, True, "2026-12-22", start="2026-12-09")
def close(f, t):
    return f["Close"][t].tolist()

f = case("once", ["AAA", "GOOGL", "SPY"], GOOGL=1)                    # dropped once: asked again, alone
assert asked == [["AAA", "GOOGL", "SPY"], ["GOOGL"]], asked
assert close(f, "GOOGL") == [2.0] * 8 and close(f, "AAA") == [1.0] * 8 and close(f, "SPY") == [1.0] * 8
again = lab.download(["AAA", "GOOGL", "SPY"], True, "2026-12-22", start="2026-12-09")
assert len(asked) == 2 and close(again, "GOOGL") == [2.0] * 8         # what was kept is the whole file

f = case("whole", ["AAA", "SPY"])                                     # nothing missing: no second request
assert len(asked) == 1

f = case("gone", ["AAA", "GONE", "SPY"], GONE=9)                      # gone for good: asked once more, stays empty
assert len(asked) == 2 and f["Close"]["GONE"].isna().all() and close(f, "AAA") == [1.0] * 8

f = case("stray", ["AAA", "SPY", "STRAY"])                            # one stray close is not a price history
assert f["Close"]["STRAY"].isna().all()

days = 3                                                              # a window of three days
f = case("short", ["AAA", "GOOGL", "SPY"], GOOGL=1)
assert close(f, "GOOGL") == [2.0] * 3
f = case("all", ["AAA", "SPY"], AAA=1, SPY=1)                         # the whole first pull came back empty
assert close(f, "AAA") == [2.0] * 3 and close(f, "SPY") == [2.0] * 3

days = 8                                                              # a file from before the fix, with a hole in it
lab.CACHE = root / "old"; lab.CACHE.mkdir(); asked.clear(); drop.clear()
kept = lab.CACHE / "daily_adj_2026-12-09_2026-12-22_3.pkl"
frame(["AAA", "GOOGL", "SPY"], 7.0, ["GOOGL"]).to_pickle(kept)
f = lab.download(["AAA", "GOOGL", "SPY"], True, "2026-12-22", start="2026-12-09")
assert asked == [["GOOGL"]] and close(f, "GOOGL") == [1.0] * 8
assert close(f, "AAA") == [7.0] * 8 and close(f, "SPY") == [7.0] * 8  # its other bars stay as they were
assert pd.read_pickle(kept)["Close"]["GOOGL"].isna().all()            # and so does the old file
lab.download(["AAA", "GOOGL", "SPY"], True, "2026-12-22", start="2026-12-09")
assert len(asked) == 1
"""


def test_a_dropped_name_is_asked_for_again(tmp_path):
    # its own process: conftest puts empty stand-ins for pandas and yfinance in this one
    if subprocess.run([sys.executable, "-c", "import pandas, yfinance"], capture_output=True).returncode:
        pytest.skip("needs pandas and yfinance")
    r = subprocess.run([sys.executable, "-c", CHECK, str(LAB), str(tmp_path)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr


OWN_FETCH = """
import sys
from datetime import date, timedelta
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import numpy as np, pandas as pd, yfinance as yf
import engine_lab as lab, channel_universe as cu, forward_marks as fm
asked, drop = [], {}
def fake(chunk, **kw):
    asked.append(list(chunk))
    weekly = kw.get("interval") == "1wk"
    ix = pd.date_range("2026-01-05", periods=50, freq="W-MON") if weekly else pd.bdate_range("2026-10-01", periods=60)
    f = pd.DataFrame(float(len(asked)), index=ix, columns=pd.MultiIndex.from_product([chunk, ["Open", "High", "Low", "Close", "Volume"]]))
    for t in chunk:
        if drop.get(t, 0) > 0:
            f.loc[:, (t, slice(None))] = np.nan
        drop[t] = drop.get(t, 0) - 1
    return f
yf.download = fake
lab.CACHE = Path(sys.argv[2])
drop.update(GOOGL=1, GONE=9)
bars = cu.weekly_bars(["AAA", "GONE", "GOOGL"])                       # the channel screen on the engines' list
assert asked == [["AAA", "GONE", "GOOGL"], ["GONE", "GOOGL"], ["GONE"]], asked
assert sorted(bars) == ["AAA", "GOOGL"] and bars["GOOGL"][3][0] == 2.0 and bars["AAA"][3][0] == 1.0
asked.clear(); drop.clear(); drop.update(GOOGL=1, GONE=9)
opens, close = fm.fetch(["AAA", "GONE", "GOOGL", "SPY"], "2026-12-31")    # the marks
assert close["GOOGL"].tolist() == [2.0] * 60 and close["AAA"].tolist() == [1.0] * 60
assert close["GONE"].isna().all() and len(asked) == 3                 # a name that is gone keeps its empty column
got = {}                                                              # nothing missing: one round
lab.ask_until_full([str(i) for i in range(250)], got, lambda chunk, i: got.update({t: i for t in chunk}))
assert len(got) == 250 and got["249"] == 200
"""


def test_the_scripts_with_their_own_fetch_ask_again_too(tmp_path):
    if subprocess.run([sys.executable, "-c", "import pandas, yfinance"], capture_output=True).returncode:
        pytest.skip("needs pandas and yfinance")
    r = subprocess.run([sys.executable, "-c", OWN_FETCH, str(LAB), str(tmp_path)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr


def test_the_ranks_page_names_what_it_could_not_price():
    pytest.importorskip("numpy")
    sys.path.insert(0, str(LAB))
    import forward_ranks as fr
    row = {"ticker": "A", "rank": 1, "p": 50, "engine": True, "excess": 0.01}
    desk = {"n": 4, "missing": [], "ic": 0.1, "brier": 0.25, "skill": 0.0, "hit": 1.0, "mean_p": 0.5, "mean_excess": 0.01,
            "top5": 0.01, "bottom5": 0.0, "engine": 0.01, "added": None, "rows": [row]}
    week = {"week": "2026-12-14", "model": "m", "spy": 0.01, "desks": {k: dict(desk) for k in fr.DESKS + ("pooled",)}}
    assert "No price found" not in fr.page([week], [], [])
    week["desks"][fr.DESKS[0]] = dict(desk, missing=["GOOGL"])
    assert "No price found, left out: GOOGL (2026-12-14)." in fr.page([week], [], [])
