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
    starts = {"north":(8,1,0,1),"east":(14,8,-1,0),
              "south":(8,14,0,-1),"west":(1,8,1,0)}
    for touch in (True,False):
        page = browser.new_page(is_mobile=touch,has_touch=touch,
                                viewport={"width":390 if touch else 1280,"height":850})
        errors = []
        page.on("pageerror",lambda e: errors.append(str(e)))
        page.on("response",lambda r: errors.append(r.url) if not r.ok else None)
        press = page.tap if touch else page.click
        assert page.goto(root).ok
        press('a[href="./four-player-3d/"]')
        expect(page).to_have_title("Four Player Chess 3D")
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        press("#topView")
        board = page.locator("#board canvas")
        history = page.locator("#history li")
        for seat,(x,y,dx,dy) in starts.items():
            page.select_option("#humanSeat",seat)
            page.select_option("#firstPlayer",seat)
            page.select_option("#direction","ccw" if touch else "cw")
            press("#applyOptions")
            expect(page.locator("#turnText")).to_contain_text(seat.title())
            board.scroll_into_view_if_needed()
            box = board.bounding_box()
            unit = (min(box["width"],box["height"])-52)/16
            initial = board.evaluate("c=>c.toDataURL()")
            # A tap inside the adjacent empty tile must not snap to a legal move.
            for col,row in [(x,y),(x+dx+.67*dy,y+dy+.67*dx)]:
                press("#board canvas",position={"x":box["width"]/2+(col-7.5)*unit,
                                                "y":box["height"]/2+(row-7.5)*unit})
            assert history.count()==1, "off-target tap moved a pawn"
            assert board.evaluate("c=>c.toDataURL()")==initial
            for col,row in [(x,y),(x+dx,y+dy)]:
                press("#board canvas",position={"x":box["width"]/2+(col-7.5)*unit,
                                                "y":box["height"]/2+(row-7.5)*unit})
            expect(history).to_have_count(5,timeout=12000)
            expect(page.locator("#turnText")).to_contain_text(seat.title())
            press("#takeback")
            expect(history).to_have_count(1)
            expect(page.locator("#takeback")).to_be_disabled()
            assert board.evaluate("c=>c.toDataURL()")==initial
            assert not errors,errors
            print(touch,seat,"passed",flush=True)
        page.close()
    browser.close()
    server.shutdown()
