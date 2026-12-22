"""Idle money on the official book (lab Pass 71, Read B).

These tests pin the registered rules with made-up numbers: how the three
lines are taken from one closed week, what a fired stop's proceeds earn in
SPY and when they earn nothing, and that the sleeve's timing is read once,
at 40 scored weeks, and only when the sleeve moved.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "lab"))

import engine_lab as lab  # noqa: E402
import forward_idle as fi  # noqa: E402


def week(stops=(), cash=0.2, booked=-2.0, spy=1.0):
    positions = [{"ticker": "AAA", "weight": 0.3, "pnl_pct": 1.0, "exit_reason": "week_end", "exit_date": "2027-01-08"}]
    positions += [{"ticker": t, "weight": w, "pnl_pct": pnl, "exit_reason": "stop_loss", "exit_date": day} for t, w, pnl, day in stops]
    doc = {"week": "2027-01-04", "status": "closed", "weighted_return": booked, "spy_return": spy, "positions": positions}
    if cash is not None:
        doc["cash_weight"] = cash
    return doc


def spy_series():
    days = ["2027-01-04", "2027-01-05", "2027-01-06", "2027-01-07", "2027-01-08"]
    closes = [100.0, 101.0, 99.0, 102.0, 103.02]
    return lab.Series([{"date": d, "open": c, "close": c, "volume": 0.0} for d, c in zip(days, closes)])


def test_the_registered_constants():
    assert fi.FIRST_SCORED == "2026-12-28"
    assert fi.READ_WEEKS == 40 and fi.MIN_SD == 0.01 and fi.T_LINE == 2.0


def test_three_lines_from_one_week():
    w = fi.week_lines(week(stops=[("BBB", 0.2, -5.0, "2027-01-06")]), lambda day: 0.02)
    assert w["booked"] == pytest.approx(-0.02)
    assert w["cash_spy"] == pytest.approx(-0.02 + 0.2 * 0.01)
    assert w["cash_stops_spy"] == pytest.approx(-0.02 + 0.2 * 0.01 + 0.2 * 0.95 * 0.02)
    assert [s["t"] for s in w["stops"]] == ["BBB"]


def test_a_week_without_a_stop_has_the_same_second_and_third_line():
    w = fi.week_lines(week(), lambda day: 0.5)
    assert w["cash_stops_spy"] == pytest.approx(w["cash_spy"])


def test_cash_share_falls_back_to_what_the_weights_leave():
    w = fi.week_lines(week(cash=None), lambda day: 0.0)
    assert w["cash"] == pytest.approx(0.7)


def test_spy_after_runs_from_the_stops_close_to_the_weeks_last_close():
    s = spy_series()
    assert fi.spy_after(s, "2027-01-06", "2027-01-08") == pytest.approx(103.02 / 99.0 - 1)
    assert fi.spy_after(s, "2027-01-08", "2027-01-08") == 0.0          # a stop on the last session buys nothing
    assert fi.spy_after(s, "2027-01-09", "2027-01-08") is None         # no bar that day
    assert fi.spy_after(s, "2027-01-03", "2027-01-08") is None


def test_a_stop_that_cannot_be_priced_leaves_the_third_line_empty():
    w = fi.week_lines(week(stops=[("BBB", 0.2, -5.0, "2027-01-06")]), lambda day: None)
    assert w["cash_stops_spy"] is None and w["unpriced"] == ["BBB"]
    assert w["cash_spy"] == pytest.approx(-0.018)


def test_track_compounds_and_finds_the_largest_drawdown():
    cum, dd = fi.track([0.10, -0.50, 0.10])
    assert cum == pytest.approx(1.1 * 0.5 * 1.1 - 1)
    assert dd == pytest.approx(-0.5)
    assert fi.track([]) == (0.0, 0.0)


def weeks_of(n, cash_up, cash_down):
    out = []
    for i in range(n):
        up = i % 2 == 0
        size = 0.01 + 0.005 * (i % 3)
        out.append({"W": f"w{i}", "spy": size if up else -size, "cash": cash_up if up else cash_down})
    return out


def test_nothing_is_read_before_forty_scored_weeks():
    assert fi.timing(weeks_of(39, 0.1, 0.3))["status"].startswith("too early (39 of 40")


def test_a_sleeve_that_is_small_in_up_weeks_times_the_market():
    r = fi.timing(weeks_of(40, 0.1, 0.3))
    assert r["mean"] > 0 and r["nw_t"] >= 2
    assert r["status"] == "THE SLEEVE TIMES THE MARKET"


def test_a_sleeve_that_is_large_in_up_weeks_does_not():
    assert fi.timing(weeks_of(40, 0.3, 0.1))["status"] == "the sleeve does not time the market"


def test_a_flat_sleeve_cannot_be_read():
    assert fi.timing(weeks_of(40, 0.2, 0.205))["status"].startswith("cannot be read")


def test_the_read_is_taken_once_on_the_first_forty_weeks():
    first = weeks_of(40, 0.1, 0.3)
    later = first + [{"W": "late", "spy": 0.05, "cash": 0.9}] * 5
    assert fi.timing(later)["mean"] == pytest.approx(fi.timing(first)["mean"])
    assert fi.timing(later)["weeks"] == 40


def test_the_page_is_plain_text_with_no_weeks_on_file():
    text = fi.write_page(fi.build([], None), "2026-12-21 22:00")
    assert "Scored weeks, from the week of 2026-12-28: **0**" in text
    assert "too early (0 of 40 scored weeks)" in text
    text.encode("ascii")
