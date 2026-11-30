import shutil
from pathlib import Path

from trader_agent.ops.summary import fa


def disk_alert_text(path: Path, threshold: float) -> str | None:
    usage = shutil.disk_usage(path)
    percent = usage.used / usage.total * 100
    if percent < threshold:
        return None
    free_gb = usage.free / 1024**3
    return (
        f"هشدار دیسک: {fa(round(percent))}٪ پر شده، "
        f"{fa(f'{free_gb:.1f}')} گیگابایت آزاد. "
        "داده‌ها را بررسی یا پاک‌سازی کنید."
    )
