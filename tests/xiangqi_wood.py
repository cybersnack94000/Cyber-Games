"""Play offline with Chromium. A directory argument selects an unmodified export."""
from pathlib import Path
from shutil import which
import sys
from playwright.sync_api import sync_playwright, expect

source = Path(sys.argv[1] if len(sys.argv)>1 else "public/xiangqi-wood")
with sync_playwright() as driver:
    browser = driver.chromium.launch(executable_path=which("chromium"))
    for touch in (False, True):
        page = browser.new_page(offline=True, has_touch=touch, is_mobile=touch,
                                viewport={"width":390 if touch else 1280,"height":850})
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("requestfailed", lambda r: errors.append(r.url))
        page.goto((source/"index.html").resolve().as_uri())
        press = page.tap if touch else page.click
        status = page.locator("#status")
        history = page.locator("#move-history li")
        board = page.locator("#board")
        for mode in ("local","solo"):
            page.select_option("#mode", mode)
            press("#restart")
            expect(status).to_contain_text("North")
            board.scroll_into_view_if_needed()
            box = board.bounding_box()
            for rank in (3,4):
                press("#board", position={"x":box["width"]/2,"y":box["height"]*(rank+1)/20})
            expect(history).to_have_count(1 if mode=="local" else 4,timeout=10000)
            expect(status).to_contain_text("East" if mode=="local" else "North")
            if mode=="local" or len(sys.argv)==1:
                press("#takeback")
                expect(history).to_have_count(0)
                expect(status).to_contain_text("North")
                expect(page.locator("#takeback")).to_be_disabled()
            print(source, touch, mode, "passed",flush=True)
        assert not errors, errors
        page.close()
    browser.close()
