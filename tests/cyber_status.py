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
    status = page.locator("#game-status")
    cell = 560 * .756 / 16 / 1.02
    x, y = 350 + cell * .5, 280 + cell * 6.5
    page.mouse.click(x, y)
    page.mouse.click(x, y - cell)
    expect(history).to_have_count(1)
    expect(status).to_contain_text("South Pawn")
    page.click("#menu-toggle")
    page.click("#undo")
    expect(history).to_have_count(0)
    expect(status).to_contain_text("Empty square")
    page.click("#menu-toggle")
    page.locator("canvas").first.focus()
    page.keyboard.press("ArrowDown")
    expect(status).to_contain_text("South Pawn")
    page.keyboard.press("Enter")
    page.keyboard.press("ArrowUp")
    expect(status).to_contain_text("Empty square")
    page.keyboard.press("Enter")
    expect(history).to_have_count(1)
    expect(status).to_contain_text("South Pawn")
    assert not errors, errors
    print("Cursor description follows move, undo and keyboard replay")
    browser.close()
