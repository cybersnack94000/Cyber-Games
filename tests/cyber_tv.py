"""Exercise the game controls with network-isolated player placeholders."""
from pathlib import Path
from shutil import which
from playwright.sync_api import sync_playwright, expect

source = Path("public/cyber-chess-2/index.html").read_text()
marker = "const tvEl=id=>document.getElementById(id);"
assert source.count(marker)==1
source = source.replace(marker, marker+"window.lastSeat=()=>lastSeatFrame;window.pose=()=>[x,y,z,yaw,pitch,fieldOfView,overhead];")
with sync_playwright() as driver:
    browser = driver.chromium.launch(executable_path=which("chromium"),
                                     args=["--enable-unsafe-swiftshader"])
    page = browser.new_page(viewport={"width":1000,"height":800}, device_scale_factor=0.35)
    page.set_default_timeout(60000)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    url = "https://game.test/cyber-chess-2/"
    page.route("**/*", lambda r: r.fulfill(content_type="text/html",
               body=source if r.request.url==url else "<p>Test player</p>"))
    page.goto(url)
    page.click("#menu-toggle")
    page.click("#reset")
    pose = page.evaluate("pose()")
    assert not pose[-1]
    toggle = page.locator("#toggleTVs")
    for n in range(2):
        page.click("#tvMenu")
        page.fill("#linkTV",f"https://youtu.be/testvideo0{n}")
        page.click("#loadTV")
        page.click("#twitchMenu")
        page.fill("#twitchLink",f"testchannel{n}")
        page.click("#twitchLoad")
        frames = page.locator("#screen iframe,#twitchScreen iframe")
        expect(frames).to_have_count(2)
        urls = frames.evaluate_all("fs=>fs.map(f=>f.src)")
        assert any(f"testvideo0{n}" in u for u in urls)
        assert any(f"testchannel{n}" in u for u in urls)
        frames.evaluate_all("fs=>{window.originalFrames=fs.slice()}")
        for hidden in (True,False):
            toggle.click()
            expect(toggle).to_have_text("Show both TVs" if hidden else "Hide both TVs")
            page.wait_for_function("h=>['screen','twitchScreen'].every(id=>document.getElementById(id).hidden===h)",arg=hidden)
            assert frames.evaluate_all("fs=>fs.every((f,i)=>f===originalFrames[i])")
            assert page.evaluate("pose()")==pose
        assert not errors,errors
        print("TV visibility and camera stability passed",n+1,flush=True)
    page.click("#twitchMenu")
    page.click("#seatCamera")
    page.wait_for_function("Number.isFinite(lastSeat())")
    toggle.click()
    paused = page.evaluate("lastSeat()")
    page.evaluate("new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(()=>resolve())))")
    assert page.evaluate("lastSeat()")==paused
    toggle.click()
    page.wait_for_function("paused=>lastSeat()>paused",arg=paused)
    assert page.evaluate("pose()")==pose
    assert not errors,errors
    print("Board camera paused and resumed without moving the player")
    browser.close()
