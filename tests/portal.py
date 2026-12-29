"""Exercise the static portal and a touchscreen move with Chromium."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from shutil import which
from threading import Thread
from playwright.sync_api import sync_playwright, expect

handler = partial(SimpleHTTPRequestHandler, directory="public")
with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server, sync_playwright() as driver:
    Thread(target=server.serve_forever, daemon=True).start()
    browser = driver.chromium.launch(executable_path=which("chromium"),
                                     args=["--enable-unsafe-swiftshader"])
    page = browser.new_page(viewport={"width": 390, "height": 844},
                            is_mobile=True, has_touch=True)
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    root = f"http://127.0.0.1:{server.server_port}/"
    assert page.goto(root).ok
    editions = {
        "cyber-chess-2": "Cyber Chess 2",
        "four-player-2d": "Four Player Chess",
        "four-player-3d": "Four Player Chess 3D",
        "four-player-vr": "4 Players VR Chess",
        "xiangqi-3d": "4 Players VR 象棋 · Detailed Edition",
        "xiangqi-wood": "4 Players 象棋",
    }
    for slug, title in editions.items():
        link = page.locator(f'a[href="./{slug}/"]')
        expect(link).to_have_count(1)
        response = page.request.get(link.evaluate("a => a.href"))
        assert response.ok and f"<title>{title}</title>" in response.text(), slug
    for slug in ("cyber-chess2", "cyber-chess", "cyber-chess-vr-room", "cyber-chess-vr-room-extra"):
        expect(page.locator(f'a[href="https://{slug}.bracedgrove8.chatgpt.site/"]')).to_have_count(1)
    page.locator('a[href="./cyber-chess-2/"]').tap()
    expect(page).to_have_url(root + "cyber-chess-2/")
    expect(page).to_have_title("Cyber Chess 2")
    page.tap("#menu-toggle")
    page.select_option("#players", "local")
    page.select_option("#first", "2")
    page.tap("#new-game")
    cell = 390 * .756 / 16 / 1.02

    def move_south_pawn():
        page.touchscreen.tap(195 + cell * .5, 422 + cell * 6.5)
        expect(page.locator("#turn-badge")).to_contain_text("selected")
        page.touchscreen.tap(195 + cell * .5, 422 + cell * 5.5)

    # Release two pixels across the boundary into a legal destination.
    pawn_x = 195 + cell * .5
    # Keyboard focus can move to a menu control while the mouse is down.
    page.mouse.move(pawn_x, 422 + cell * 6.5)
    page.mouse.down()
    expect(page.locator("#turn-badge")).to_contain_text("selected")
    page.mouse.move(pawn_x, 422 + cell * 5.5)
    page.focus("#menu-toggle")
    page.keyboard.press("Escape")
    page.mouse.up()
    expect(page.locator("#history li")).to_have_count(0)
    expect(page.locator("#turn-badge")).not_to_contain_text("selected")
    edge_y = 422 + cell * 5
    page.mouse.click(pawn_x, 422 + cell * 6.5)
    expect(page.locator("#turn-badge")).to_contain_text("selected")
    page.mouse.move(pawn_x, edge_y - 1)
    page.mouse.down()
    page.mouse.move(pawn_x, edge_y + 1)
    page.mouse.up()
    expect(page.locator("#history li")).to_have_count(0)
    expect(page.locator("#turn-badge")).to_contain_text("selected")
    page.touchscreen.tap(pawn_x, 422 + cell * 5.5)
    expect(page.locator("#turn-badge")).to_contain_text("West to move")
    expect(page.locator("#history li")).to_have_count(1)

    # Use the menu default starter and real bot timers, then undo the full round.
    page.tap("#menu-toggle")
    page.select_option("#players", "solo")
    page.select_option("#seat", "2")
    page.select_option("#first", "seat")
    page.tap("#new-game")
    history = page.locator("#history li")
    badge = page.locator("#turn-badge")
    expect(history).to_have_count(0)
    expect(badge).to_contain_text("South to move")
    move_south_pawn()
    expect(history).to_have_count(4, timeout=20000)
    expect(badge).to_contain_text("South to move")
    page.tap("#menu-toggle")
    page.tap("#undo")
    expect(history).to_have_count(0)
    expect(page.locator("#undo")).to_be_disabled()
    page.tap("#menu-toggle")
    expect(badge).to_contain_text("South to move")
    move_south_pawn()
    expect(history).to_have_count(4, timeout=20000)
    expect(badge).to_contain_text("South to move")
    assert not errors, errors
    browser.close()
    server.shutdown()
    print("Six editions, legacy links, HTTP launcher and mobile local move and solo undo/replay passed")
