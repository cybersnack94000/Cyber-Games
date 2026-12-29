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
    # Simulate a delayed picker without accessing a device or requesting permission.
    page.evaluate("""async () => {
      const el = id => document.getElementById(id);
      const devices = navigator.mediaDevices;
      const original = devices.getDisplayMedia;
      try {
        el('twitchMenu').click();
        // The selected tab can close before the picker promise delivers its track.
        const dead = document.createElement('canvas').captureStream();
        const ended = dead.getVideoTracks()[0];
        ended.getSettings = () => ({displaySurface:'browser'});
        ended.stop();
        devices.getDisplayMedia = async () => dead;
        const attempt = el('twitchMirror').onclick();
        await Promise.resolve();
        if (el('twitchPreview').srcObject || !el('twitchPreview').hidden ||
            el('twitchMirror').disabled || !el('twitchNote').textContent.includes('sharing ended'))
          throw Error('Already-ended share did not return to retry');
        await attempt;
        for (const [name,expected] of [
          ['NotSupportedError','Tab sharing unavailable'],
          ['NotAllowedError','Sharing cancelled or blocked'],
          ['NotReadableError','Could not start tab playback']
        ]) {
          devices.getDisplayMedia = async () => { throw new DOMException('fixture', name); };
          await el('twitchMirror').onclick();
          if (!el('twitchNote').textContent.includes(expected) ||
              el('twitchMirror').disabled || el('twitchPreview').srcObject)
            throw Error('Incorrect sharing recovery for ' + name);
        }
        el('twitchClose').click();
        for (const dismiss of ['button', 'dialog', 'reopen']) {
          let resolve;
          devices.getDisplayMedia = () => new Promise(done => resolve = done);
          el('twitchMenu').click();
          const pending = el('twitchMirror').onclick();
          if (dismiss === 'button') el('twitchClose').click();
          else el('twitchRemote').close();
          if (dismiss === 'reopen') el('twitchMenu').click();
          const canvas = document.createElement('canvas');
          const stream = canvas.captureStream();
          const track = stream.getVideoTracks()[0];
          track.getSettings = () => ({displaySurface:'browser'});
          canvas.getContext('2d').fillRect(0,0,20,20);
          resolve(stream);
          await pending;
          if (track.readyState !== "ended" || el('twitchPreview').srcObject || el('twitchMirror').disabled)
            throw Error('Late stream survived ' + dismiss);
          if (dismiss === 'reopen') {
            // A new request must work, and closing after acceptance must preserve playback.
            const fresh = canvas.captureStream();
            const next = fresh.getVideoTracks()[0];
            next.getSettings = () => ({displaySurface:'browser'});
            devices.getDisplayMedia = async () => fresh;
            const accepted = el('twitchMirror').onclick();
            canvas.getContext('2d').fillRect(0,0,30,30);
            await accepted;
            el('twitchClose').click();
            el('twitchMenu').click();
            if (el('twitchPreview').srcObject !== fresh || next.readyState !== 'live')
              throw Error('Reopening interrupted active playback');
            el('twitchMirror').click();
            if (next.readyState !== 'ended') throw Error('Stop sharing failed');
            el('twitchClose').click();
          }
        }
      } finally { devices.getDisplayMedia = original; }
    }""")
    assert page.evaluate("pose()")==pose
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
