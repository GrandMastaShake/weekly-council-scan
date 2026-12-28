"""A week whose Friday is an exchange holiday closes on the session before it.

arena_ingest.py --close asked for a bar dated Friday and nothing else. For the
week of 2026-12-21 (Friday was Christmas) it found none, wrote status: closed
with no exit price and no return, and exited 0. The date now comes from the
exchange calendar: a Friday bar that is only late is refused, not replaced.
"""
import datetime as dt
import sys

import pytest
import yaml

import arena_ingest as ai  # noqa: E402  (conftest stubs the provider)


@pytest.mark.parametrize("monday, last", [
    ("2026-12-21", "2026-12-24"),   # Christmas
    ("2026-12-28", "2026-12-31"),   # New Year's Day
    ("2026-06-29", "2026-07-02"),   # July 4 on a Saturday, kept on Friday
    ("2027-03-22", "2027-03-25"),   # Good Friday
    ("2026-11-23", "2026-11-27"),   # the Friday after Thanksgiving trades
    ("2021-12-27", "2021-12-31"),   # New Year's on a Saturday: Friday trades
    ("2026-12-14", "2026-12-18"),   # an ordinary week
])
def test_the_last_session_of_the_week(monday, last):
    got = ai.last_session(dt.date.fromisoformat(monday))
    assert got.isoformat() == last


def run(monkeypatch, tmp_path, week, days, *flags):
    """Run main() with bars only on `days`: {iso date: close}; open is 100."""
    def fetch_bar(ticker, day):
        close = days.get(day.isoformat())
        if close is None:
            return None
        return {"open": 100.0, "close": close,
                "high": max(100.0, close), "low": min(100.0, close)}
    monkeypatch.setattr(ai, "fetch_bar", fetch_bar)
    entries = tmp_path / "entries.txt"
    entries.write_text("player: someone\nAAA 50%\n", encoding="ascii")
    out = tmp_path / "arena"
    monkeypatch.setattr(sys, "argv", [
        "arena_ingest.py", "--week", week, "--entries", str(entries),
        "--outdir", str(out)] + list(flags))
    ai.main()
    return yaml.safe_load((out / (week + ".yaml")).read_text("ascii"))


def test_a_holiday_week_is_scored_on_its_thursday(monkeypatch, tmp_path):
    doc = run(monkeypatch, tmp_path, "2026-12-21",
              {"2026-12-21": 100.0, "2026-12-24": 110.0}, "--close")
    assert doc["exit_date"] == "2026-12-24"
    assert doc["benchmark"]["return_pct"] == 10.0
    assert doc["players"][0]["weekly_return_pct"] == 5.0


def test_the_lock_file_names_the_thursday_too(monkeypatch, tmp_path):
    doc = run(monkeypatch, tmp_path, "2026-12-28", {"2026-12-28": 100.0})
    assert (doc["status"], doc["exit_date"]) == ("open", "2026-12-31")


def test_a_late_friday_bar_is_refused_not_replaced_by_thursday(
        monkeypatch, tmp_path):
    with pytest.raises(SystemExit) as stop:
        run(monkeypatch, tmp_path, "2026-12-14",
            {"2026-12-14": 100.0, "2026-12-17": 110.0}, "--close")
    assert stop.value.code == 2
    assert not (tmp_path / "arena").exists()
