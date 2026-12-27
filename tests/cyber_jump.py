"""Exercise the Space key after leaving the Cyber Chess 2 menu."""
from pathlib import Path
from shutil import which
from playwright.sync_api import sync_playwright, expect

source = Path("public/cyber-chess-2/index.html").read_text()
# Observe the game's actual jump height without shipping a debug API.
marker = "const roomJump={jumpOffset:0};"
assert source.count(marker)==1
source = source.replace(marker, marker+"window.jumpHeights=[];")
source = source.replace("if(!overhead)advanceJump(roomJump,dt,spaceJump);",
                        "if(!overhead)advanceJump(roomJump,dt,spaceJump);window.jumpHeights.push(roomJump.jumpOffset);")
with sync_playwright() as driver:
    browser = driver.chromium.launch(executable_path=which("chromium"),
                                     args=["--enable-unsafe-swiftshader"])
    page = browser.new_page(viewport={"width":1000,"height":800})
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.route("**/*", lambda route: route.fulfill(content_type="text/html",body=source)
               if route.request.is_navigation_request() else route.abort())
    page.goto("https://game.test/cyber-chess-2/")
    menu = page.locator("#menu-toggle")
    menu.click()
    page.click("#reset")
    menu.click()
    expect(menu).to_have_attribute("aria-expanded","false")
    page.keyboard.press("Space")
    assert menu.get_attribute("aria-expanded")=="false", "Jump reopened the menu"
    page.wait_for_function("jumpHeights.some(h=>h>0) && jumpHeights.at(-1)===0",timeout=45000)
    peak = page.evaluate("Math.max(...jumpHeights)")
    assert .90 < peak <= .915, peak
    # Explicit keyboard focus still allows activation of the menu button.
    menu.focus()
    page.keyboard.press("Space")
    expect(menu).to_have_attribute("aria-expanded","true")
    assert not errors, errors
    print("Jump, landing and keyboard menu activation passed",peak)
    browser.close()
