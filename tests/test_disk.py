from pathlib import Path

from trader_agent.ops.disk import disk_alert_text


def test_no_alert_below_threshold(tmp_path: Path) -> None:
    assert disk_alert_text(tmp_path, 101.0) is None


def test_alert_text_is_persian_at_threshold(tmp_path: Path) -> None:
    text = disk_alert_text(tmp_path, 0.0)
    assert text is not None
    assert "هشدار دیسک" in text
    assert not any(ch.isascii() and ch.isdigit() for ch in text)
