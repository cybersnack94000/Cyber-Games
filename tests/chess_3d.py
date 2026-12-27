"""Check projected pawn moves in both views with mouse and touch."""
from math import cos, sin
from itertools import product
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from shutil import which
from threading import Thread
from playwright.sync_api import sync_playwright, expect


def position(box, col, row, angled):
    w, h = box["width"], box["height"]
    if not angled:
        unit = (min(w,h)-52)/16
        return {"x":w/2+(col-7.5)*unit, "y":h/2+(row-7.5)*unit}
    unit = min((w-30)/16, (h-30)/14.4)
    u, v = (col-row)*unit*.5, (row+col-14)*unit*.39
    return {"x":w/2+u*cos(.35)+v*sin(.35),
            "y":h/2+12-u*sin(.35)+v*cos(.35)}


handler = partial(SimpleHTTPRequestHandler, directory="public")
with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server, sync_playwright() as driver:
    Thread(target=server.serve_forever, daemon=True).start()
    browser = driver.chromium.launch(executable_path=which("chromium"),
                                     args=["--enable-unsafe-swiftshader"])
    root = f"http://127.0.0.1:{server.server_port}/"
    starts = {"north":(8,1,0,1),"east":(14,8,-1,0),
              "south":(8,14,0,-1),"west":(1,8,1,0)}
    for touch, angled in product((True,False), (True,False)):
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
        if not angled:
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
            initial = board.evaluate("c=>c.toDataURL()")
            # A tap inside the adjacent empty tile must not snap to a legal move.
            # The raised south king can cover the left neighbor in angled view.
            # Check that hit for an accidental move, then use the clear side.
            offset = .67
            if angled and seat == "south":
                for col,row in [(x,y),(x-offset,y+dy)]:
                    press("#board canvas",position=position(box,col,row,angled))
                assert history.count()==1, "overlap committed an unintended move"
                offset = -.67
            for col,row in [(x,y),(x+dx+offset*dy,y+dy+offset*dx)]:
                press("#board canvas",position=position(box,col,row,angled))
            assert history.count()==1, "off-target tap moved a pawn"
            assert board.evaluate("c=>c.toDataURL()")==initial
            for col,row in [(x,y),(x+dx,y+dy)]:
                press("#board canvas",position=position(box,col,row,angled))
            routes = {"north":"13 → 21","east":"111 → 110",
                      "south":"181 → 173","west":"98 → 99"}
            expect(history).to_have_count(5,timeout=12000)
            expect(page.locator("#turnText")).to_contain_text(seat.title())
            expect(history.nth(3)).to_contain_text(f"{seat.title()} pawn {routes[seat]}")
            press("#takeback")
            expect(history).to_have_count(1)
            expect(page.locator("#takeback")).to_be_disabled()
            assert board.evaluate("c=>c.toDataURL()")==initial
            assert not errors,errors
            print(touch,angled,seat,"passed",flush=True)
        page.close()
    browser.close()
    server.shutdown()
