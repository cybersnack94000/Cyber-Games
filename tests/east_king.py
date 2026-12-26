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
    root = f"http://127.0.0.1:{server.server_port}/"
    for width in (390,1050):
        mobile = width == 390
        page = browser.new_page(viewport={"width":width,"height":844 if mobile else 760},
                                is_mobile=mobile, has_touch=mobile)
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        assert page.goto(root).ok
        press = page.tap if mobile else page.click
        press('a[href="./xiangqi-3d/"]')
        expect(page).to_have_url(root+"xiangqi-3d/")
        press("#top-view")
        board = page.locator("#scene")
        history = page.locator("#move-history li")
        status = page.locator("#status")
        for mode in ("local","solo","custom"):
            page.select_option("#mode",mode)
            if mode=="custom":
                page.select_option("#your-seat","1")
                page.check('#local-players input[value="2"]')
            press("#restart")
            initial = page.evaluate("xiangqi3D.view().pieces")
            assert len(initial)==64
            box = board.bounding_box()
            assert box["height"] <= box["width"] <= width
            moves = [(0,-1),(1,0),(0,1),(-1,0)]
            if mode=="solo":
                moves = moves[:1]
            if mode=="custom":
                moves = moves[1:3]
            for dx,dy in moves:
                for distance in (6,5):
                    step = box["height"]*.0395*distance
                    press("#scene",position={"x":box["width"]/2+dx*step,
                                             "y":box["height"]/2+dy*step})
            expect(history).to_have_count(4,timeout=20000)
            expect(status).to_contain_text("East" if mode=="custom" else "North")
            press("#takeback")
            expect(history).to_have_count(0)
            assert page.evaluate("xiangqi3D.view().pieces")==initial
            assert not errors,errors
            print(width,mode,"passed",flush=True)
        page.close()
    browser.close()
    server.shutdown()
