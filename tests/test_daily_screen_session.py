"""screen/daily_screen.py: a start inside the session is a failure only when
that session's report is missing. GitHub starts the evening schedules hours
late; one started mid-session over a report already on file has nothing to do
(2026-12-10, 15:56 UTC)."""
import datetime
import importlib.util
import os

_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                     "screen", "daily_screen.py")


def _load():
    spec = importlib.util.spec_from_file_location("daily_screen_under_test", _PATH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _et(y, m, d, hh, mm):
    return datetime.datetime(y, m, d, hh, mm)


def test_report_on_file_for_the_open_session(tmp_path):
    ds = _load()
    (tmp_path / "screen_2026-12-10.csv").write_text("x\n", encoding="utf-8")
    at = _et(2026, 12, 10, 10, 56)
    assert ds.in_session(at)
    assert ds.report_for_open_session(at, out=str(tmp_path)) == "screen_2026-12-10.csv"


def test_no_report_for_the_open_session_is_still_a_miss(tmp_path):
    ds = _load()
    # The report for the session after it does not count for this one.
    (tmp_path / "screen_2026-12-11.csv").write_text("x\n", encoding="utf-8")
    at = _et(2026, 12, 10, 10, 56)
    assert ds.report_for_open_session(at, out=str(tmp_path)) is None


def test_main_exits_clean_mid_session_over_a_report_on_file(tmp_path, monkeypatch, capsys):
    ds = _load()
    (tmp_path / "screen_2026-12-10.csv").write_text("x\n", encoding="utf-8")
    monkeypatch.setattr(ds, "OUT", str(tmp_path))
    monkeypatch.setattr(ds, "eastern", lambda utc: _et(2026, 12, 10, 10, 56))
    monkeypatch.setattr(ds.sys, "argv", ["daily_screen.py"])
    monkeypatch.setattr(ds, "universe", lambda: (_ for _ in ()).throw(AssertionError("fetched")))
    assert ds.main() is None
    assert "already on file" in capsys.readouterr().out


def test_main_still_fails_mid_session_with_no_report(tmp_path, monkeypatch):
    ds = _load()
    monkeypatch.setattr(ds, "OUT", str(tmp_path))
    monkeypatch.setattr(ds, "eastern", lambda utc: _et(2026, 12, 10, 10, 56))
    monkeypatch.setattr(ds.sys, "argv", ["daily_screen.py"])
    try:
        ds.main()
    except SystemExit as exc:
        assert exc.code == 1
    else:
        raise AssertionError("expected exit 1")
