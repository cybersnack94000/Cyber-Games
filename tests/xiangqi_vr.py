"""Exercise all six original VR exports offline in desktop Chromium."""
from pathlib import Path
from shutil import which
from playwright.sync_api import sync_playwright, expect

moves = [(9,3,9,4), (15,9,14,9), (9,15,9,14), (3,9,4,9)]
with sync_playwright() as driver:
    browser = driver.chromium.launch(executable_path=which("chromium"),
                                     args=["--enable-unsafe-swiftshader"])
    root = Path("archive/xiangqi-vr")
    variants = ("East-King", "King-Rings", "South-Ring", "Wider-South-Ring")
    rings = [root/"rings"/f"4-Players-VR-Xiangqi-{variant}.html" for variant in variants]
    for name in [root/"index.html", root/"Xiangqi-VR-Offline.html", *rings]:
        page = browser.new_page(offline=True, viewport={"width":1050,"height":760})
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(name.resolve().as_uri())
        page.click("#top-view")
        history = page.locator("#move-history li")
        status = page.locator("#status")
        for mode in ("local","solo"):
            page.select_option("#mode",mode)
            page.click("#restart")
            expect(status).to_contain_text("North")
            initial = page.evaluate("xiangqi3D.view().pieces")
            assert len(initial)==64
            for i,(x,y,a,b) in enumerate(moves if mode=="local" else moves[:1]):
                page.evaluate("([x,y,a,b])=>{xiangqi3D.pick(x,y); xiangqi3D.pick(a,b)}",[x,y,a,b])
                if mode=="local":
                    expect(history).to_have_count(i+1)
            expect(history).to_have_count(4,timeout=15000)
            expect(status).to_contain_text("North")
            page.click("#takeback")
            expect(history).to_have_count(0)
            expect(status).to_contain_text("North")
            assert page.evaluate("xiangqi3D.view().pieces")==initial
            assert not errors, errors
            print(name,mode,"passed",flush=True)
        page.close()
    browser.close()
