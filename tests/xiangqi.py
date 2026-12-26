"""Exercise the archived Cyber Chess VR export offline in WebGL Chromium."""
from math import tan, pi
from pathlib import Path
from shutil import which
from playwright.sync_api import sync_playwright, expect

source = Path("archive/cyber-chess-vr/Cyber-Chess-Index-VR.html")
with sync_playwright() as driver:
    browser = driver.chromium.launch(executable_path=which("chromium"),
                                     args=["--enable-unsafe-swiftshader"])
    page = browser.new_page(viewport={"width": 640, "height": 480}, offline=True)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(source.resolve().as_uri())
    expect(page).to_have_title("Cyber Chess")
    status = page.locator("#game-status")
    history = page.locator("#history li:not(:first-child)")
    cell = 480 * .028 / (2 * (2.06 - .929) * tan(pi / 4.8))

    def move(x, y):
        for step in (9, 8):
            page.mouse.click(320 + x * cell * step, 240 + y * cell * step)
            if step == 9:
                expect(status).to_contain_text("Soldier selected")

    for mode in ("local", "solo"):
        page.select_option("#players", mode)
        page.select_option("#first", "2")
        page.click("#new-game")
        page.click("#board-view")
        page.click("#menu-toggle")
        expect(status).to_contain_text("South to move")
        move(0, 1)
        if mode == "local":
            for side, x, y in [("West", -1, 0), ("North", 0, -1), ("East", 1, 0)]:
                expect(status).to_contain_text(side + " to move")
                move(x, y)
        expect(history).to_have_count(4, timeout=90000)
        expect(status).to_contain_text("South to move")
        print(mode, history.all_text_contents(), flush=True)
        page.click("#menu-toggle")
        page.click("#undo")
        expect(history).to_have_count(0)
        expect(status).to_contain_text("South to move")
    assert not errors, errors
    browser.close()
