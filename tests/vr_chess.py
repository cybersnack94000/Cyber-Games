"""Verify portal launch, WebXR fallback and full-round undo in Chromium."""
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
    root = f"http://127.0.0.1:{server.server_port}/"
    for touch in (True,False):
        page = browser.new_page(has_touch=touch,is_mobile=touch,
                                viewport={"width":390 if touch else 1280,"height":850})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.on("requestfailed", lambda request: errors.append(request.url))
        # Simulate unsupported mobile XR and a desktop headset declining access.
        page.add_init_script("""Object.defineProperty(navigator, 'xr', {value:{
            isSessionSupported: async type => type === 'immersive-vr' && innerWidth > 900,
            requestSession: async () => {window.attempts=(window.attempts||0)+1; throw new DOMException('Denied','NotAllowedError')}
        }})""")
        assert page.goto(root).ok
        for slug in ("four-player-2d", "four-player-3d", "four-player-vr", "cyber-chess-2"):
            expect(page.locator(f'a[href="./{slug}/"]')).to_have_count(1)
        press = page.tap if touch else page.click
        press('a[href="./four-player-vr/"]')
        expect(page).to_have_title("4 Players VR Chess")
        expect(page.locator('a[href="https://four-player-chess-vr.bracedgrove8.chatgpt.site/"]')).to_have_count(1)
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        if touch:
            expect(page.locator("#enterVR")).to_be_disabled()
            expect(page.locator("#vrStatus")).to_contain_text("WebXR-compatible")
        else:
            for attempt in (1,2):
                press("#enterVR")
                expect(page.locator("#vrStatus")).to_contain_text("Could not start VR")
                expect(page.locator("#enterVR")).to_be_enabled()
                assert page.evaluate("window.attempts")==attempt
        turn = page.locator("#turnText")
        cells = page.locator("#board .cell")
        def position():
            return cells.evaluate_all("cells => cells.map(c => c.getAttribute('aria-label'))")

        for mode,seats in [("local",["South","West","North","East"]),
                           ("custom",["South","West"]),("solo",["South"])]:
            page.select_option("#playerMode",mode)
            page.select_option("#humanSeat","south")
            if mode=="custom":
                page.check('#localPlayers input[value="west"]')
            press("#applyOptions")
            expect(page.locator("#board .piece")).to_have_count(64)
            before = position()
            for seat in seats:
                expect(turn).to_contain_text(seat)
                press(f'.cell[aria-label^="{seat} pawn at"]')
                press(".cell.target")
            expect(page.locator("#turnMeta")).to_contain_text("Turn 2",timeout=45000)
            expect(turn).to_contain_text("South")
            assert position()!=before
            press("#takeback")
            expect(page.locator("#turnMeta")).to_contain_text("Turn 1")
            assert position()==before
            expect(page.locator("#takeback")).to_be_disabled()
            assert not errors,errors
            print(touch,mode,"passed",flush=True)
            if mode=="local":
                press("#vrViewToggle")
                expect(page.locator("#vrViewToggle")).to_have_attribute("aria-pressed","true")
        page.close()
    browser.close()
    server.shutdown()
