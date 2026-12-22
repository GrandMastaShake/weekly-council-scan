"""The book's sector tilt and the macro desk's picks (lab Pass 72, Read B).

These tests pin the registered rules with made-up numbers: how a name gets
its sector fund, how the tilt is taken over the invested weight, that a name
with no sector holds its week, and that neither read is taken before 40
scored weeks, the desk read not without 25 weeks with a pick, each at 2.24.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "lab"))

import forward_sector as fsec  # noqa: E402

SP = {"AAA": "Information Technology", "BBB": "Financials", "CCC": "Utilities"}
FUND_X = {"XLK": 0.02, "XLF": -0.01, "XLU": 0.03}


def doc(positions, spy=1.0, W="2027-01-04"):
    return {"week": W, "status": "closed", "weighted_return": 0.0, "spy_return": spy,
            "positions": [{"ticker": t, "weight": w, "sponsor": desk, "pnl_pct": pnl} for t, w, desk, pnl in positions]}


def row(positions, **kw):
    return fsec.week_row(doc(positions, **kw), SP, FUND_X.get, by_hand={"ZZZ": "Utilities"})


def test_the_registered_constants():
    assert fsec.FIRST_SCORED == "2026-12-28"
    assert fsec.READ_WEEKS == 40 and fsec.MIN_DESK_WEEKS == 25 and fsec.T_LINE == 2.24
    assert fsec.MACRO == "Ophelia"
    assert len(fsec.FUNDS) == 11


def test_a_week_label_on_a_holiday_tuesday_is_scored_from_its_monday():
    assert fsec.monday_of("2026-09-08") == "2026-09-07"
    assert fsec.monday_of("2026-12-28") == "2026-12-28"


def test_a_name_gets_the_fund_of_its_sector_from_the_file_or_by_hand():
    assert fsec.fund_of("AAA", SP, {}) == "XLK"
    assert fsec.fund_of("ZZZ", SP, {"ZZZ": "Utilities"}) == "XLU"
    assert fsec.fund_of("ZZZ", SP, {}) is None


def test_the_tilt_is_weighted_over_the_invested_weight():
    r = row([("AAA", 0.4, "Marky", 3.0), ("BBB", 0.2, "Cecil", -1.0)])
    assert r["invested"] == pytest.approx(0.6)
    assert r["X"] == pytest.approx((0.4 * 0.02 + 0.2 * -0.01) / 0.6)
    assert [p["fund"] for p in r["picks"]] == ["XLK", "XLF"]
    assert r["picks"][0]["pick_x"] == pytest.approx(0.03 - 0.01)


def test_a_name_with_no_sector_holds_the_week():
    r = row([("AAA", 0.4, "Marky", 3.0), ("QQQQ", 0.2, "Cecil", -1.0)])
    assert r["X"] is None and r["unmapped"] == ["QQQQ"]


def test_a_fund_with_no_bars_holds_the_week():
    r = fsec.week_row(doc([("AAA", 0.4, "Marky", 3.0)]), SP, lambda f: None, by_hand={})
    assert r["X"] is None and r["unpriced"] == ["XLK"]


def test_a_desks_week_is_the_weighted_mean_of_its_picks_less_spy():
    r = row([("AAA", 0.3, "Ophelia", 4.0), ("BBB", 0.1, "Ophelia", -2.0), ("CCC", 0.2, "Cecil", 9.0)])
    assert fsec.desk_week(r, "Ophelia") == pytest.approx((0.3 * 0.03 + 0.1 * -0.03) / 0.4)
    assert fsec.desk_week(r, "Marky") is None


def scored(n, x, wobble=0.002, desk="Ophelia", every=1):
    out = []
    for i in range(n):
        w = wobble * ((i % 3) - 1)
        picks = [{"t": "AAA", "w": 0.5, "desk": desk if i % every == 0 else "Cecil", "fund": "XLK", "pick_x": x + w, "fund_x": x + w}]
        out.append({"W": f"w{i}", "spy": 0.0, "invested": 0.5, "picks": picks, "unmapped": [], "unpriced": [], "X": x + w})
    return out


def test_neither_read_is_taken_before_forty_scored_weeks():
    assert fsec.read_tilt(scored(39, 0.01))["status"].startswith("too early (39 of 40")
    assert fsec.read_desk(scored(39, -0.01))["status"].startswith("too early (39 of 40")


def test_the_tilt_adds_costs_or_is_noise_at_two_point_two_four():
    assert fsec.read_tilt(scored(40, 0.01))["status"] == "SECTOR CALLS ADD"
    assert fsec.read_tilt(scored(40, -0.01))["status"] == "SECTOR CALLS COST"
    assert fsec.read_tilt(scored(40, 0.0001, wobble=0.02))["status"] == "the tilt is noise"


def test_the_desk_read_needs_twenty_five_weeks_with_a_pick():
    assert fsec.read_desk(scored(40, -0.01, every=2))["status"].startswith("cannot be read (20 weeks")
    assert fsec.read_desk(scored(40, -0.01))["status"] == "HER PICKS TRAIL THE INDEX"
    assert fsec.read_desk(scored(40, 0.01))["status"] == "HER PICKS LEAD THE INDEX"
    assert fsec.read_desk(scored(40, 0.0001, wobble=0.02))["status"] == "not told apart from the index"


def test_the_reads_are_taken_once_on_the_first_forty_weeks():
    first = scored(40, 0.01)
    later = first + scored(10, -0.5)
    assert fsec.read_tilt(later)["mean"] == pytest.approx(fsec.read_tilt(first)["mean"])
    assert fsec.read_tilt(later)["status"] == "SECTOR CALLS ADD"


def test_every_sector_in_the_file_has_a_fund():
    sp = fsec.sectors()
    assert len(sp) > 400
    assert set(sp.values()) <= set(fsec.SECTOR_FUND)
    assert all(v in fsec.SECTOR_FUND for v in fsec.BY_HAND.values())


def test_the_page_is_plain_text_with_no_weeks_on_file():
    text = fsec.write_page(fsec.build([], {}, None), "2026-12-21 22:00")
    assert "Scored weeks, from the week of 2026-12-28: **0**; held: 0." in text
    assert text.count("too early (0 of 40 scored weeks)") == 2
    text.encode("ascii")
