"""Run with Python Playwright and Chromium. Optional argument is an archive folder."""
from pathlib import Path
from shutil import which
import sys
from playwright.sync_api import sync_playwright, expect

source = Path(sys.argv[1] if len(sys.argv)>1 else "public/four-player-2d")
with sync_playwright() as driver:
    browser = driver.chromium.launch(executable_path=which("chromium"))
    for touch in (False, True):
        page = browser.new_page(offline=True, has_touch=touch, is_mobile=touch,
                                viewport={"width":390 if touch else 1280,"height":850})
        page.set_default_timeout(5000)
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("requestfailed", lambda r: errors.append(r.url))
        page.goto((source/"index.html").resolve().as_uri())
        press = page.tap if touch else page.click
        expect(page.locator("#board .piece")).to_have_count(64)
        def position():
            return page.locator("#board .cell").evaluate_all("cells => cells.map(c=>c.getAttribute('aria-label'))")
        initial = position()
        press('[aria-label^="North pawn at"]')
        press(".cell.target")
        expect(page.locator("#turnMeta")).to_contain_text("Turn 2", timeout=20000)
        expect(page.locator("#turnText")).to_contain_text("North")
        assert initial != position()
        if len(sys.argv)==1:
            press("#takeback")
            expect(page.locator("#history li")).to_have_count(1)
            expect(page.locator("#takeback")).to_be_disabled()
            assert position() == initial
        press("#newGame")
        assert position() == initial
        assert not errors, errors
        print(source, touch, "passed", flush=True)
        page.close()
    browser.close()
