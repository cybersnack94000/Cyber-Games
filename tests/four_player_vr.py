"""Offline desktop and touch regression checks for the original VR HTML5 export."""
from pathlib import Path
from shutil import which
from playwright.sync_api import sync_playwright, expect

url = Path("archive/four-player-vr/index.html").resolve().as_uri()
with sync_playwright() as driver:
    browser = driver.chromium.launch(executable_path=which("chromium"))
    for touch in (False, True):
        page = browser.new_page(offline=True, has_touch=touch, is_mobile=touch,
                                viewport={"width": 390 if touch else 1280, "height": 850})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.set_default_timeout(6000)
        page.goto(url)
        expect(page).to_have_title("4 Players VR Chess")
        press = page.tap if touch else page.click
        press("#vrViewToggle")
        expect(page.locator("#vrViewToggle")).to_have_attribute("aria-pressed", "true")
        turn = page.locator("#turnText")
        cells = page.locator("#board .cell")

        def position():
            return cells.evaluate_all("cells => cells.map(c => c.getAttribute('aria-label'))")

        for mode in ("local", "solo"):
            page.select_option("#playerMode", mode)
            page.select_option("#humanSeat", "south")
            press("#applyOptions")
            expect(page.locator("#board .piece")).to_have_count(64)
            before = position()
            for seat in (["South", "West", "North", "East"] if mode == "local" else ["South"]):
                expect(turn).to_contain_text(seat)
                press(f'.cell[aria-label^="{seat} pawn at"]')
                press(".cell.target")
            expect(page.locator("#turnMeta")).to_contain_text("Turn 2", timeout=45000)
            expect(turn).to_contain_text("South")
            assert position() != before
            press("#takeback")
            expect(page.locator("#turnMeta")).to_contain_text("Turn 1")
            assert position() == before
            print("touch" if touch else "mouse", mode, "passed", flush=True)
        assert not errors, errors
        page.close()
    browser.close()
