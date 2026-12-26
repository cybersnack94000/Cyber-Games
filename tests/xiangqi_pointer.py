"""Drive the actual top-view board with Chromium mouse and touch events offline."""
from pathlib import Path
from shutil import which
from playwright.sync_api import sync_playwright, expect

root = Path("archive/xiangqi-vr")
variants = ["Detailed-Preview","Lift-and-Place","Placement-Preview","Uniform-Board"]
files = [root/"placement"/f"4-Players-VR-Xiangqi-{v}.html" for v in variants]
files.append(root/"rings"/"4-Players-VR-Xiangqi-East-King.html")
with sync_playwright() as driver:
    browser = driver.chromium.launch(executable_path=which("chromium"),
                                     args=["--enable-unsafe-swiftshader"])
    for path in files:
        page = browser.new_page(offline=True, has_touch=True, viewport={"width":1050,"height":760})
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(path.resolve().as_uri())
        page.select_option("#mode","local")
        page.click("#restart")
        page.click("#top-view")
        board = page.locator("#scene")
        history = page.locator("#move-history li")
        status = page.locator("#status")
        initial = page.evaluate("xiangqi3D.view().pieces")
        assert len(initial)==64
        for method in ("click","tap"):
            expect(status).to_contain_text("North")
            box = board.bounding_box()
            # At this viewport the board spans 71 percent of the scene height.
            for rank in (3,4):
                getattr(board,method)(position={"x":box["width"]/2,
                    "y":box["height"]*(0.5+(rank-9)*0.079/2)})
            expect(history).to_have_count(1)
            expect(status).to_contain_text("East")
            page.click("#takeback")
            expect(history).to_have_count(0)
            assert page.evaluate("xiangqi3D.view().pieces")==initial
            assert not errors, errors
            print(path.name,method,"passed",flush=True)
        page.close()
    browser.close()
