"""The runoff page's "did they actually fall" table counts a name's own return,
not its return over a benchmark (needs the lab's libraries; skipped without)."""
import subprocess
import sys
from pathlib import Path

import pytest

pytest.importorskip("numpy")
LAB = Path(__file__).resolve().parents[1] / "lab"
sys.path.insert(0, str(LAB))
import forward_runoff as fr  # noqa: E402


def link(ticker, raw, bench, expected=-1, degree=2):
    return {"ticker": ticker, "degree": degree, "expected": expected, "member": False,
            "raw_5": raw, "bench_5": bench, "signed_5": (raw - bench) * expected,
            "raw_20": None, "bench_20": None, "signed_20": None}


def scored(*links):
    t = {"kind": "story", "day": "2026-11-20", "slug": "x"}
    return [{"trigger": t, "entry": "2026-11-23", "lag": 1, "links": list(links)}]


def test_a_name_that_trails_and_still_rises_did_not_fall():
    f = fr.fell(scored(link("A", 0.01, 0.05), link("B", -0.06, 0.05), link("A", -0.01, -0.02)), -1, 5)
    assert (f["links"], f["names"], f["fell"], f["fell_5"], f["trailed"], f["bench_fell"]) == (3, 2, 2, 1, 2, 1)
    assert f["mean"] == pytest.approx(-0.02)


def test_near_links_buys_and_open_windows_are_left_out():
    s = scored(link("A", -0.5, 0.0, degree=1), link("B", -0.5, 0.0, expected=1))
    assert fr.fell(s, -1, 5) is None
    assert fr.fell(s, 1, 5)["links"] == 1
    assert fr.fell(s, 1, 20) is None


def test_the_page_prints_the_table():
    text = fr.page(scored(link("A", 0.01, 0.05), link("B", -0.06, 0.05)), [], [])
    assert "| underperform (avoids) | 5 | 2 (2) | 1 of 2 (50%) | 1 of 2 (50%) | -2.50% | -2.50% | 2 of 2 (100%) | 0 of 2 (0%) | +5.00% |" in text


def test_the_page_names_the_links_it_could_not_price():
    gone = {"ticker": "GONE", "degree": 2, "expected": -1, "member": False, "no_data": True}
    assert "not counted anywhere on this page: GONE." in fr.page(scored(link("A", 0.01, 0.05), gone), [], [])
    assert "No price found" not in fr.page(scored(link("A", 0.01, 0.05)), [], [])


CACHE_CHECK = """
import sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import pandas as pd, yfinance as yf
import engine_lab as lab
asked = []
def frame(names, v=1.0):
    return pd.DataFrame([[v] * len(names)], columns=pd.MultiIndex.from_product([["Open"], names]))
def fake(chunk, **kw):
    asked.append(list(chunk))
    return frame(chunk, 2.0)
yf.download = fake
def get(*t):
    return lab.download(list(t), True, "2026-12-31", start="2026-11-05")["Open"].iloc[0].to_dict()
lab.CACHE = Path(sys.argv[2]) / "new"
assert get("A", "SPY") == {"A": 2.0, "SPY": 2.0}
assert get("B", "SPY") == {"B": 2.0, "SPY": 2.0}
assert set(get("SPY", "A")) == {"A", "SPY"} and len(asked) == 2      # same names in any order: from the file
lab.CACHE = Path(sys.argv[2]) / "old"                                # a file from before the fix
lab.CACHE.mkdir()
frame(["A", "SPY"]).to_pickle(lab.CACHE / "daily_adj_2026-11-05_2026-12-31_2.pkl")
assert get("A", "SPY") == {"A": 1.0, "SPY": 1.0}
assert get("B", "SPY") == {"B": 2.0, "SPY": 2.0}
"""


def test_two_lists_of_one_length_do_not_share_a_price_file(tmp_path):
    # its own process: conftest puts empty stand-ins for pandas and yfinance in this one
    if subprocess.run([sys.executable, "-c", "import pandas, yfinance"], capture_output=True).returncode:
        pytest.skip("needs pandas and yfinance")
    r = subprocess.run([sys.executable, "-c", CACHE_CHECK, str(LAB), str(tmp_path)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
