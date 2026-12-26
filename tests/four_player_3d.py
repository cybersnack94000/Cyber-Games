"""Canvas regression test. Pass a launcher path to exercise a working copy."""
from pathlib import Path
from shutil import which
import sys
from playwright.sync_api import sync_playwright, expect

path = Path(sys.argv[1] if len(sys.argv)>1 else "archive/four-player-3d-v2.2/play.html")
with sync_playwright() as driver:
    browser = driver.chromium.launch(executable_path=which("chromium"))
    for touch in (False, True):
        page = browser.new_page(offline=True, is_mobile=touch, has_touch=touch,
                                viewport={"width":390 if touch else 1280, "height":850})
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("requestfailed", lambda r: errors.append(r.url))
        page.goto(path.resolve().as_uri())
        expect(page).to_have_title("Four Player Chess 3D")
        press = page.tap if touch else page.click
        page.evaluate("() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(() => resolve(true))))")
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        press("#topView")
        board = page.locator("#board canvas")
        board.scroll_into_view_if_needed()
        box = board.bounding_box()
        initial = board.evaluate("c => c.toDataURL()")
        unit = (min(box["width"], box["height"]) - 52)/16
        history = page.locator("#history li")
        expect(history).to_have_count(1)
        for row in (1, 2):
            press("#board canvas", position={"x":box["width"]/2 + unit/2,
                                              "y":box["height"]/2 + (row-7.5)*unit})
        expect(history).to_have_count(5, timeout=20000)
        expect(page.locator("#turnText")).to_contain_text("North")
        print(touch, history.all_text_contents(), flush=True)
        press("#takeback")
        expect(history).to_have_count(1)
        expect(page.locator("#turnText")).to_contain_text("North")
        expect(page.locator("#takeback")).to_be_disabled()
        assert board.evaluate("c => c.toDataURL()") == initial
        press("#resetView")
        assert not errors, errors
        page.close()
    browser.close()
