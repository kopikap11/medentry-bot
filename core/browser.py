"""Modul pengelola browser Playwright dan jeda waktu acak."""

from pathlib import Path
import random
import time
from playwright.sync_api import BrowserContext, Playwright

from config.mapping import BROWSER_PROFILE_DIR, DELAY_MAX_SEC, DELAY_MIN_SEC


def launch_persistent_browser(
    playwright: Playwright,
    profile_dir: str = BROWSER_PROFILE_DIR,
    headless: bool = False,
) -> BrowserContext:
    """Membuka Chromium dengan profil persisten agar sesi login SATUSEHAT tersimpan."""
    profile_path = Path(profile_dir)
    profile_path.mkdir(parents=True, exist_ok=True)

    context = playwright.chromium.launch_persistent_context(
        user_data_dir=str(profile_path),
        headless=headless,
        no_viewport=True,
        args=["--start-maximized"],
    )
    return context


def random_delay(
    min_sec: float = DELAY_MIN_SEC,
    max_sec: float = DELAY_MAX_SEC,
) -> None:
    """Memberikan jeda acak antar aksi agar tidak membebani server."""
    duration = random.uniform(min_sec, max_sec)
    time.sleep(duration)

