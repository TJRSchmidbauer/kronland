"""Test a running production preview with Python Playwright and Chromium."""

import hashlib
import json
import os
from pathlib import Path
from urllib.parse import urlparse

from playwright.sync_api import expect, sync_playwright


ROOT = Path(__file__).resolve().parents[2]
URL = os.environ.get("KRONLAND_URL", "http://127.0.0.1:4173/")
OUTPUT = Path(os.environ.get("KRONLAND_QA_OUTPUT", ROOT / "reports" / "qa"))


def run():
    data = json.loads((ROOT / "data/history/places-1250.json").read_text())
    places = {place["id"]: place["name"] for place in data["places"]}
    assert len(places) == 49
    OUTPUT.mkdir(parents=True, exist_ok=True)

    requests, failed, errors = set(), [], []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(
            executable_path=os.environ.get("CHROMIUM_PATH", "/usr/bin/chromium"),
            args=["--enable-unsafe-swiftshader"],
        )
        print(f"Chromium {browser.version}, 1180 × 820 CSS px, touch emulation", flush=True)
        context = browser.new_context(viewport={"width": 1180, "height": 820}, has_touch=True)
        def record_request(request):
            if urlparse(request.url).scheme in {"http", "https"}:
                requests.add(request.url)

        context.on("request", record_request)
        context.on("requestfailed", lambda request: failed.append((request.url, request.failure)))
        def record_response(response):
            if response.status >= 400:
                failed.append((response.url, response.status))

        context.on("response", record_response)
        page = context.new_page()
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.set_default_timeout(10000)
        page.goto(URL)
        expect(page.locator("#offline")).to_have_text("Offline bereit", timeout=30000)
        page.locator("#pause").tap()

        def shot(name, compare_map=False):
            page.screenshot(path=OUTPUT / f"{name}.jpg", type="jpeg", quality=86)
            if compare_map:
                map_area = page.screenshot(clip={"x": 335, "y": 220, "width": 500, "height": 400})
                return hashlib.sha256(map_area).hexdigest()

        appearances = {shot("01-sommer-tag-uebersicht", compare_map=True)}
        page.locator("#night").tap()
        expect(page.locator("#night")).to_have_attribute("aria-pressed", "true")
        appearances.add(shot("02-sommer-nacht-uebersicht", compare_map=True))
        page.locator("#season").tap()
        expect(page.locator("#season")).to_have_attribute("aria-pressed", "true")
        appearances.add(shot("03-herbst-nacht-uebersicht", compare_map=True))
        page.locator("#night").tap()
        expect(page.locator("#night")).to_have_attribute("aria-pressed", "false")
        appearances.add(shot("04-herbst-tag-uebersicht", compare_map=True))
        assert len(appearances) == 4
        page.locator("#plus").tap()
        shot("05-herbst-tag-region")
        page.locator("#plus").tap()
        shot("06-herbst-tag-detail")
        page.locator("#season").tap()
        expect(page.locator("#season")).to_have_attribute("aria-pressed", "false")

        page.locator("#atlas").tap()
        picker = page.locator("#place")
        expect(picker).to_be_visible()
        assert picker.locator("option[value]:not([value=''])").evaluate_all(
            "(options) => Object.fromEntries(options.map(option => [option.value, option.text]))"
        ) == places
        mini = page.locator("#overview")
        expect(mini).to_be_visible()
        summer = shot("07-atlas-uebersicht", compare_map=True)
        ways = page.locator("#corridors")
        info = page.locator("#corridor-panel")
        corridor_picker = page.locator("#corridor-picker")
        expect(info).to_be_hidden()
        ways.tap()
        expect(ways).to_have_attribute("aria-expanded", "true")
        expect(info).to_contain_text("Linien schematisch")
        assert corridor_picker.locator("option").count() >= 4
        assert shot("11-verkehrsverbindungen", compare_map=True) != summer
        corridor_picker.select_option("goldener-steig")
        expect(info).to_contain_text("Lexikon Bayerns")
        expect(info).to_contain_text("1010")
        shot("12-goldener-steig")
        ways.tap()
        expect(info).to_be_hidden()
        page.locator("#season").tap()
        assert shot("10-atlas-herbst", compare_map=True) != summer
        expect(mini).to_have_class("autumn")
        page.locator("#season").tap()
        bounds = mini.bounding_box()
        page.touchscreen.tap(bounds["x"] + bounds["width"] * .8,
                             bounds["y"] + bounds["height"] * .67)
        assert page.evaluate("JSON.parse(localStorage['kronland.camera.v1']).x") > 1000
        for place_id, name in places.items():
            picker.select_option(place_id)
            expect(page.locator("aside")).to_be_visible()
            expect(page.locator("aside h2")).to_have_text(name)
            expect(page.locator("aside")).to_contain_text("ENTWURF")
            expect(page.locator("aside")).to_contain_text("Herrschaft am Stichtag offen")
            expect(page.locator("aside p").last).not_to_be_empty()
        for place_id, label, date in [
            ("erfurt", "autonomen Rat aus 14 Ratsherren", "vor 1250"),
            ("meissen", "Heinrich III. der Erlauchte", "1221–1288"),
            ("muenchen", "Markt- und Handelsplatz", "1158"),
        ]:
            picker.select_option(place_id)
            finding = page.locator("#history-evidence summary").filter(has_text=label)
            expect(finding).to_contain_text(date)
        picker.select_option("regensburg")
        evidence = page.locator("#evidence")
        expect(evidence).to_contain_text("Mittelalterliche Siedlung am Südufer der Donau")
        citation = evidence.locator("details")
        summary = citation.locator("summary")
        expect(summary).to_have_text("Ortsbeleg · belegt")
        expect(citation).not_to_have_attribute("open", "")
        summary.tap()
        expect(citation).to_have_attribute("open", "")
        expect(citation).to_contain_text("Old town of Regensburg with Stadtamhof")
        expect(citation).to_contain_text("Brief synthesis Absätze 1–2")
        further = page.locator("#history-evidence")
        bridge = further.locator("details").filter(has_text="Bauwerk · Steinerne Brücke")
        bridge.locator("summary").tap()
        expect(bridge).to_have_attribute("open", "")
        expect(bridge).to_contain_text("Baugestalt am Stichtag offen")
        expect(further).to_contain_text("Wirtschaft · Fernhandelszentrum")
        shot("08-atlas-dossier")
        summary.tap()
        expect(citation).not_to_have_attribute("open", "")
        page.locator("aside button").tap()
        expect(page.locator("aside")).to_be_hidden()
        page.locator("#atlas").tap()
        expect(picker).to_be_hidden()
        expect(ways).to_be_hidden()
        expect(info).to_be_hidden()
        print("Atlas: 49/49 Dossiers, Forschungsfrage und sichtbarer Entwurfsstatus", flush=True)

        def lose_context():
            page.locator("canvas").evaluate("""canvas => {
                const gl = canvas.getContext("webgl2") || canvas.getContext("webgl");
                const extension = gl?.getExtension("WEBGL_lose_context");
                if (!extension) throw Error("WEBGL_lose_context nicht verfügbar");
                extension.loseContext();
            }""")
            expect(page.get_by_role("alert")).to_contain_text("Grafik unterbrochen")
            expect(page.locator("#pause")).to_have_text("Weiter")

        lose_context()
        shot("09-webgl-kontextverlust")
        with page.expect_navigation():
            page.locator("#restart").tap()
        expect(page.locator("canvas")).to_be_visible()
        expect(page.get_by_role("alert")).to_be_hidden()
        expect(page.locator("#offline")).to_have_text("Offline bereit", timeout=30000)
        expect(page.locator("#atlas")).to_be_enabled()
        print("WebGL: echter Kontextverlust per WEBGL_lose_context und Neustart per UI", flush=True)

        context.set_offline(True)
        page.close()
        page = context.new_page()
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(URL)
        expect(page.locator("#atlas")).to_be_enabled()
        page.locator("#atlas").tap()
        page.locator("#season").tap()
        expect(page.locator("#overview")).to_have_class("autumn")
        page.locator("#corridors").tap()
        page.locator("#corridor-picker").select_option("donau-transit")
        expect(page.locator("#corridor-panel")).to_contain_text("Wiener Stadtrecht von 1221")
        page.locator("#place").select_option("regensburg")
        expect(page.locator("aside h2")).to_have_text("Regensburg")
        expect(page.locator("canvas")).to_be_visible()
        print("Offline: neuer Tab mit Netzwerk gesperrt, Atlas und Regensburg bedienbar", flush=True)

        origin = urlparse(URL).netloc
        external = [url for url in requests if urlparse(url).netloc != origin]
        network = {
            "origin": origin,
            "requests": sorted(requests),
            "external": sorted(external),
            "failures": failed,
            "pageErrors": errors,
        }
        (OUTPUT / "netzwerk.json").write_text(json.dumps(network, indent=2) + "\n")
        assert not external and not failed and not errors, (external, failed, errors)
        print(f"Netzwerk: {len(requests)} eindeutige URLs, keine Fremdhosts oder Ladefehler")
        expect(page.locator("#offline")).to_have_text("Offline bereit", timeout=35000)
        browser.close()


if __name__ == "__main__":
    run()
