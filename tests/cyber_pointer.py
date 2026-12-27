"""Run from repository root with Playwright, Python and Chromium installed."""
from pathlib import Path
from shutil import which
from playwright.sync_api import sync_playwright, expect

with sync_playwright() as driver:
    browser = driver.chromium.launch(executable_path=which("chromium"),
                                     args=["--enable-unsafe-swiftshader"])
    page = browser.new_page(viewport={"width": 700, "height": 560}, has_touch=True, offline=True)
    page.set_default_timeout(60000)
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(Path("public/cyber-chess-2/index.html").resolve().as_uri())
    badge = page.locator("#turn-badge")
    history = page.locator("#history li")
    page.click("#menu-toggle")
    page.select_option("#players", "local")
    page.select_option("#first", "2")
    page.click("#new-game")
    expect(badge).to_contain_text("South to move")
    cell = 560 * .756 / 16 / 1.02
    x,y=350+cell*.5,280+cell*6.5
    page.mouse.move(x,y)
    page.mouse.down()
    expect(badge).to_contain_text("selected")
    page.keyboard.press("Escape")
    page.mouse.up()
    expect(badge).not_to_contain_text("selected")
    page.touchscreen.tap(x,y)
    expect(badge).to_contain_text("selected")
    page.touchscreen.tap(x,y-cell)
    expect(history).to_have_count(1)
    assert not errors,errors
    print("Mouse Escape and touch move passed")
    browser.close()
