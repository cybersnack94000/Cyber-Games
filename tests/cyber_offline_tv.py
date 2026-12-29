"""Check YouTube fallback links when opening the standalone game offline."""
from pathlib import Path
from shutil import which
from playwright.sync_api import expect, sync_playwright

with sync_playwright() as driver:
    browser = driver.chromium.launch(executable_path=which("chromium"),
                                     args=["--enable-unsafe-swiftshader"])
    page = browser.new_page(offline=True, viewport={"width": 600, "height": 650})
    errors, network = [], []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on("request", lambda request: network.append(request.url)
            if request.url.startswith(("https:", "http:")) else None)
    page.goto(Path("public/cyber-chess-2/index.html").resolve().as_uri())
    page.click("#menu-toggle")
    help_toggle = page.locator("summary", has_text="How to play")
    help_toggle.press("Enter")
    expect(help_toggle.locator("..")).to_have_attribute("open", "")
    help_toggle.press("Space")
    expect(help_toggle.locator("..")).not_to_have_attribute("open", "")
    page.click("#tvMenu")
    link = page.locator("#linkTV")
    external = page.locator("#externalTV")
    note = page.locator("#tvnote")
    for index in range(2):
        video = f"testvideo0{index}"
        link.fill(f"https://youtu.be/{video}")
        page.click("#loadTV")
        expect(note).to_contain_text("hosted game")
        expect(external).to_be_visible()
        expect(external).to_have_attribute("href", f"https://www.youtube.com/watch?v={video}")
        # Observe native keyboard activation without opening an external page.
        external.evaluate("""a => a.addEventListener('click', event => {
            event.preventDefault();
            a.dataset.activated = a.href;
        }, {once:true})""")
        before = page.locator("#game-status").text_content()
        external.press("ArrowUp")
        external.press("Enter")
        expect(external).to_have_attribute("data-activated", external.get_attribute("href"))
        expect(page.locator("#game-status")).to_have_text(before)
        link.fill("")
        expect(external).to_be_hidden(timeout=1500)
        assert external.get_attribute("href") is None
        expect(note).to_be_empty()
        link.fill("invalid")
        page.click("#loadTV")
        expect(note).to_contain_text("valid YouTube")
        expect(external).to_be_hidden()
        expect(page.locator("#screen iframe")).to_have_count(0)
    assert not network, network
    assert not errors, errors
    browser.close()
    print("Offline YouTube fallback passed without network requests")
