"""Checks that the painted wagon moves, pauses, and hides with reduced motion."""
from os import getenv
from playwright.sync_api import expect, sync_playwright


with sync_playwright() as pw:
    browser = pw.chromium.launch(
        executable_path=getenv("CHROMIUM_PATH", "/usr/bin/chromium"),
        args=["--enable-unsafe-swiftshader"],
    )
    profile = browser.new_context(viewport={"width": 1180, "height": 820}, has_touch=True)
    page = profile.new_page()
    page.goto(getenv("KRONLAND_URL", "http://127.0.0.1:4173/"))
    expect(page.locator("#offline")).to_have_text("Offline bereit", timeout=35000)
    pause = page.locator("#pause")
    motion = page.locator("#motion")
    pause.tap()
    # The clip excludes smoke, the river, and the animated troop decoration.
    clip = {"x": 275, "y": 550, "width": 250, "height": 140}
    first = page.screenshot(clip=clip)
    page.wait_for_timeout(400)
    assert page.screenshot(clip=clip) == first, "Wagon changed during pause"
    pause.tap()
    page.wait_for_timeout(2400)
    pause.tap()
    later = page.screenshot(clip=clip)
    assert later != first, "No movement on the road after resuming"
    motion.tap()
    expect(motion).to_have_attribute("aria-pressed", "true")
    hidden = page.screenshot(clip=clip)
    assert hidden != later, "Reduced motion did not hide the wagon"
    motion.tap()
    expect(motion).to_have_attribute("aria-pressed", "false")
    assert page.screenshot(clip=clip) == later, "Wagon did not return to its paused position"
    page.screenshot(
        clip=clip,
        path=getenv("KRONLAND_WAGON_SHOT", "/tmp/kronland-wagon.png"),
    )
    profile.set_offline(True)
    page.close()
    reopened = profile.new_page()
    reopened.goto(getenv("KRONLAND_URL", "http://127.0.0.1:4173/"))
    expect(reopened.locator("#offline")).to_have_text("Offline bereit", timeout=20000)
    expect(reopened.locator("canvas")).to_be_visible()
    print("PASS: wagon movement, pause, reduced motion and offline restart")
    browser.close()
