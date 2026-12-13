"""Verify the production build served by Vite preview on port 4173."""

import os
from urllib.parse import urlsplit

from playwright.sync_api import expect, sync_playwright


ORIGIN = "http://127.0.0.1:4173"


def is_external(url):
    parts = urlsplit(url)
    if parts.scheme in {"blob", "data", "about"}:
        return False
    return (parts.scheme, parts.netloc) != ("http", "127.0.0.1:4173")


def main():
    external = set()
    errors = set()

    def check_request(request):
        if is_external(request.url):
            external.add(request.url)

    def check_response(response):
        if response.status >= 400:
            errors.add(f"{response.status} {response.url}")

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            executable_path=os.environ.get("CHROMIUM_EXECUTABLE"),
            args=["--enable-unsafe-swiftshader"],
        )
        context = browser.new_context(viewport={"width": 1180, "height": 820})
        context.on("request", check_request)
        context.on("response", check_response)
        context.on("requestfailed", lambda request: errors.add(f"{request.failure} {request.url}"))
        page = context.new_page()
        page.on("pageerror", lambda error: errors.add(str(error)))
        page.on("websocket", lambda socket: external.add(socket.url) if is_external(socket.url) else None)

        page.goto(ORIGIN)
        expect(page.locator("canvas")).to_be_visible(timeout=15_000)
        expect(page.get_by_text("Offline bereit", exact=True)).to_be_visible(timeout=30_000)
        pause = page.locator("#pause")
        pause.click()
        expect(pause).to_contain_text("Weiter")
        assert not external, f"External requests: {sorted(external)}"
        assert not errors, f"Loading errors: {sorted(errors)}"
        print(f"Chromium {browser.version}: canvas, local requests and offline readiness verified")
        browser.close()


if __name__ == "__main__":
    main()
