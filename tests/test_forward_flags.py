"""Four flags on every booked pick (lab Pass 68).

These tests pin the registered rules with made-up numbers: what raises each
flag, that a name with a short history has no 200-day flag, when a row is
late, how a week's difference is taken, and that nothing is read before 40
scored weeks or with fewer than 15 split weeks.
"""
from __future__ import annotations

import sys
from datetime import datetime
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "lab"))

ff = pytest.importorskip("forward_flags")

W = "2026-12-07"
FLAT = [100.0] * 220


def test_jumped_is_more_than_five_percent_over_five_sessions():
    assert ff.flags_of(FLAT[:-1] + [105.01], 0.1, [], W)["jumped"] is True
    assert ff.flags_of(FLAT[:-1] + [104.99], 0.1, [], W)["jumped"] is False
    assert ff.flags_of([100.0] * 5, 0.1, [], W)["jumped"] is None


def test_under200_needs_two_hundred_sessions():
    assert ff.flags_of(FLAT[:-1] + [99.0], 0.1, [], W)["under200"] is True
    assert ff.flags_of(FLAT[:-1] + [101.0], 0.1, [], W)["under200"] is False
    assert ff.flags_of([100.0] * 198 + [90.0], 0.1, [], W)["under200"] is None


def test_heavy_is_twenty_percent_or_more():
    assert ff.flags_of(FLAT, 0.20, [], W)["heavy"] is True
    assert ff.flags_of(FLAT, 0.199, [], W)["heavy"] is False


def test_reported_is_the_ten_days_before_the_monday():
    assert ff.flags_of(FLAT, 0.1, ["2026-11-27"], W)["reported"] is True
    assert ff.flags_of(FLAT, 0.1, ["2026-12-04"], W)["reported_on"] == "2026-12-04"
    assert ff.flags_of(FLAT, 0.1, ["2026-11-26"], W)["reported"] is False
    assert ff.flags_of(FLAT, 0.1, ["2026-12-07", "2026-12-09"], W)["reported"] is False
    assert ff.flags_of(FLAT, 0.1, None, W)["reported"] is False


def test_beta_is_the_slope_on_spy():
    spy = [100.0]
    for i in range(80):
        spy.append(spy[-1] * (1.01 if i % 2 else 0.995))
    twice = [100.0]
    for i in range(80):
        twice.append(twice[-1] * (1.02 if i % 2 else 0.99))
    assert ff.beta_of(twice, spy) == pytest.approx(2.0, abs=1e-9)
    assert ff.beta_of(twice[:30], spy) is None


def test_a_row_written_after_fridays_close_is_late():
    at = lambda s: datetime.fromisoformat(s)  # noqa: E731
    assert ff.is_late(W, at("2026-12-07T12:09:00-05:00")) is False
    assert ff.is_late(W, at("2026-12-11T15:59:00-05:00")) is False
    assert ff.is_late(W, at("2026-12-11T16:00:00-05:00")) is True
    assert ff.is_late(W, at("2026-12-12T09:00:00-05:00")) is True


def _row(council, arena=()):
    mk = lambda t, w, **f: dict({"t": t, "w": w, "jumped": False, "under200": False, "heavy": w >= 0.2, "reported": False}, **f)  # noqa: E731
    return {"W": W, "late": False, "council_beta": 0.5, "council": [mk(*c[:2], **(c[2] if len(c) > 2 else {})) for c in council],
            "arena": [mk(*a[:2], **(a[2] if len(a) > 2 else {})) for a in arena]}


def test_a_weeks_difference_is_flagged_less_unflagged_over_spy():
    row = _row([("A", 0.2, {"jumped": True}), ("B", 0.2), ("C", 0.2)], [("D", 0.1, {"jumped": True}), ("E", 0.1, {"under200": None})])
    wk = ff.score_week(row, {"A": -0.03, "B": 0.02, "C": 0.04, "D": 0.01, "E": 0.00}, 0.01)
    assert wk["diff"]["jumped/council"]["d"] == pytest.approx(-0.04 - 0.02)
    assert wk["diff"]["jumped/all"]["d"] == pytest.approx((-0.04 + 0.0) / 2 - (0.01 + 0.03 - 0.01) / 3)
    assert wk["diff"]["under200/arena"] == {"on": 0, "off": 1, "d": None}       # E has no flag and is on neither side
    assert wk["diff"]["heavy/council"]["d"] is None                             # no split: all three are heavy
    assert wk["council_return"] == pytest.approx(0.2 * (-0.03 + 0.02 + 0.04))
    assert wk["council_beta_adjusted"] == pytest.approx(0.006 - 0.5 * 0.01)


def test_a_position_without_a_return_is_left_out():
    wk = ff.score_week(_row([("A", 0.2, {"jumped": True}), ("B", 0.2)]), {"A": 0.01, "B": None}, 0.0)
    assert wk["positions"]["council"] == 1 and wk["diff"]["jumped/council"]["d"] is None


def _weeks(n, split, d):
    blank = {f"{f}/{p}": {"on": 0, "off": 5, "d": None} for f in ff.FLAGS for p in ("council", "arena", "all")}
    out = []
    for i in range(n):
        diff = dict(blank)
        if i < split:
            diff["jumped/council"] = {"on": 1, "off": 4, "d": d + (0.001 if i % 2 else -0.001)}
        out.append({"W": str(i), "spy": 0.0, "diff": diff})
    return out


def test_nothing_is_read_before_forty_weeks_or_with_few_split_weeks():
    assert ff.read_flag(_weeks(39, 39, -0.03), "jumped", "council", -1)["status"].startswith("too early")
    assert ff.read_flag(_weeks(40, 14, -0.03), "jumped", "council", -1)["status"].startswith("cannot be read")
    assert ff.read_flag(_weeks(40, 15, -0.03), "jumped", "council", -1)["status"] == "HOLDS"
    assert ff.read_flag(_weeks(40, 15, +0.03), "jumped", "council", -1)["status"] == "does not hold"
    assert ff.read_flag(_weeks(40, 15, +0.03), "jumped", "council", +1)["status"] == "HOLDS"


def test_the_arena_pool_carries_no_names_and_leaves_the_council_out(tmp_path):
    (tmp_path / f"{W}.yaml").write_text(
        "week: '2026-12-07'\nplayers:\n- player: Someone\n  valid: true\n  picks:\n  - ticker: AAA\n    weight: 0.1\n"
        "- player: Other\n  valid: false\n  picks:\n  - ticker: BBB\n    weight: 0.5\n"
        "- player: The Council\n  picks:\n  - ticker: CCC\n    weight: 0.2\n", encoding="utf-8")
    assert ff.arena_positions(W, tmp_path) == [("AAA", 0.1)]
    assert ff.arena_positions("2026-12-14", tmp_path) is None


def test_the_council_book_is_read_only_for_its_own_week(tmp_path):
    p = tmp_path / "current.yaml"
    p.write_text("week: '2026-12-07'\npositions:\n- ticker: AAA\n  weight: 0.25\n  direction: long\n", encoding="utf-8")
    assert ff.council_positions(W, p) == [("AAA", 0.25)]
    assert ff.council_positions("2026-12-14", p) == []
    assert ff.council_positions(W, tmp_path / "none.yaml") == []


def test_the_ledger_is_guarded():
    sys.path.insert(0, str(ROOT / "scripts"))
    import lab_ledger_guard as g
    assert g.LEDGERS.get("lab/flags_ledger.json") == "rows"
