"""Run from repository root with Playwright, Python and Chromium installed."""
from pathlib import Path
from shutil import which
from playwright.sync_api import sync_playwright, expect

with sync_playwright() as driver:
    browser = driver.chromium.launch(executable_path=which("chromium"),
                                     args=["--enable-unsafe-swiftshader"])
    page = browser.new_page(viewport={"width": 1000, "height": 800}, offline=True)
    page.set_default_timeout(12000)
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(Path("public/cyber-chess-2/index.html").resolve().as_uri())
    badge = page.locator("#turn-badge")
    history = page.locator("#history li")
    # South opens. In three-human mode only West is automated.
    for mode, direction, movers, next_player in [
        ("local", "1", ["South"], "West"),
        ("local2", "1", ["South", "West"], "North"),
        ("local2", "-1", ["South", "East"], "North"),
        ("local3", "1", ["South", "West"], "North"),
        ("local3", "-1", ["South"], "East"),
        ("solo", "1", ["South", "West", "North", "East"], "South"),
    ]:
        page.click("#menu-toggle")
        page.select_option("#players", mode)
        page.select_option("#first", "2")
        page.select_option("#direction", direction)
        page.click("#new-game")
        expect(badge).to_contain_text("South to move")
        # Board View spans 1.02 m vertically. Select a South pawn.
        cell = 800 * .756 / 16 / 1.02
        page.mouse.click(500 + cell * .5, 400 + cell * 6.5)
        expect(badge).to_contain_text("selected")
        page.mouse.click(500 + cell * .5, 400 + cell * 5.5)
        expect(history).to_have_count(len(movers), timeout=60000)
        expect(badge).to_have_text(f"{next_player} to move")
        actual = [entry.split()[0] for entry in history.all_text_contents()]
        assert actual == movers, (mode, direction, actual)
        print(mode, direction, actual, next_player, flush=True)
        page.click("#menu-toggle")
        page.click("#undo")
        expect(history).to_have_count(0)
        expect(page.locator("#undo")).to_be_disabled()
        expect(badge).to_contain_text("South to move")
        page.click("#menu-toggle")
    assert not errors, errors
    browser.close()
