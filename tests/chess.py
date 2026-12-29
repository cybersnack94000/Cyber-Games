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
    # Select a pawn away from the king's file and finish with the keyboard.
    page.click("#menu-toggle")
    page.select_option("#players", "local")
    page.select_option("#first", "2")
    page.click("#new-game")
    cell = 800 * .756 / 16 / 1.02
    for offset, confirm in [(-1.5, "Enter"), (2.5, "Space")]:
        page.mouse.click(500 + cell * offset, 400 + cell * 6.5)
        expect(badge).to_contain_text("selected")
        page.keyboard.press("ArrowUp")
        page.keyboard.press(confirm)
        expect(history).to_have_count(1)
        expect(badge).to_have_text("West to move")
        page.click("#menu-toggle")
        page.click("#undo")
        expect(history).to_have_count(0)
        page.click("#menu-toggle")
    print("Offline pointer-to-keyboard moves and undo passed", flush=True)
    # A successful drag must leave the keyboard cursor on the landing square.
    pawn_x = 500 + cell * .5
    page.mouse.move(pawn_x, 400 + cell * 6.5)
    page.mouse.down()
    page.mouse.move(pawn_x, 400 + cell * 5.5)
    page.mouse.up()
    expect(history).to_have_count(1)
    status = page.locator("#game-status")
    expect(status).to_contain_text("· South Pawn")
    page.keyboard.press("ArrowDown")
    expect(status).to_contain_text("· Empty square")
    page.keyboard.press("ArrowUp")
    expect(status).to_contain_text("· South Pawn")
    print("Offline drag and keyboard navigation passed", flush=True)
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
