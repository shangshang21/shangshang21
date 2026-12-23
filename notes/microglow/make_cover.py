"""Optional: python -m pip install playwright && python -m playwright install chromium"""

from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
with sync_playwright() as client:
    browser = client.chromium.launch()
    page = browser.new_page(viewport={"width": 1920, "height": 795})
    errors = []
    page.on("pageerror", lambda error: errors.append(error))
    page.goto((ROOT / "cover.html").as_uri())
    page.wait_for_selector(".chips b.dark")
    if errors:
        raise RuntimeError(str(errors[0]))
    page.screenshot(path=ROOT / "cover.jpg", quality=95)
    browser.close()
