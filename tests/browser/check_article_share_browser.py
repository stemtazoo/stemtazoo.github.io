"""Ad-safe browser checks on the local Jekyll preview; no real posts."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from playwright.sync_api import sync_playwright

paths = [line[2:].strip() for line in Path("_data/article_share_pilot.yml").read_text().splitlines() if line.startswith("- ")]
server = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory="_site"))
Thread(target=server.serve_forever, daemon=True).start()
origin = f"http://127.0.0.1:{server.server_port}"

def block_external(route):
    if route.request.url.startswith(origin + "/"):
        route.continue_()
    else:
        route.abort()

try:
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for path in paths:
            for width in (320, 390, 1024):
                ctx = browser.new_context(viewport={"width": width, "height": 800}, service_workers="block")
                ctx.route("**/*", block_external)
                ctx.add_init_script("""
                  window.shareCalls = [];
                  window.copied = [];
                  Object.defineProperty(navigator, "clipboard", { configurable: true, value: {
                    writeText: async (text) => { window.copied.push(text); }
                  }});
                  Object.defineProperty(navigator, "share", { configurable: true, value: async (data) => {
                    window.shareCalls.push(data);
                  }});
                """)
                page = ctx.new_page()
                page.goto(origin + path, wait_until="domcontentloaded")
                panel = page.locator("[data-article-share]")
                assert panel.count() == 1
                panel.scroll_into_view_if_needed()
                canonical = "https://stemtazoo.github.io" + path
                bounds = panel.bounding_box()
                assert bounds and bounds["x"] >= -1 and bounds["x"] + bounds["width"] <= width + 1, (path, width, bounds)
                for btn in panel.locator(".article-share__action").all():
                    box = btn.bounding_box()
                    assert box and box["width"] >= 44 and box["height"] >= 44, (path, width, box)
                    assert box["x"] >= bounds["x"] - 1 and box["x"] + box["width"] <= bounds["x"] + bounds["width"] + 1
                # Exercise the Threads click listener without visiting the external composer.
                page.evaluate("""() => {
                  window.shareEvents = [];
                  window.clarity = (...args) => { window.shareEvents.push(args); };
                  document.querySelector('[data-share-action="threads"]').addEventListener(
                    'click', (event) => event.preventDefault());
                }""")
                threads = panel.locator('a[data-share-action="threads"]')
                assert threads.count() == 1 and threads.is_visible()
                threads.click()
                assert page.evaluate("window.shareEvents") == [["event", "article_share_threads"]]
                page.locator('[data-share-action="copy"]').click()
                assert page.locator("[data-share-status]").inner_text() == "URLをコピーしました。"
                assert page.evaluate("window.copied") == [canonical]
                page.locator('[data-share-action="native"]').click()
                assert page.evaluate("window.shareCalls")[0]["url"] == canonical
                # Set the failing stub without returning it to Playwright's evaluate().
                page.evaluate("() => { navigator.clipboard.writeText = async () => { throw new Error('denied'); }; }")
                page.locator('[data-share-action="copy"]').click()
                assert page.locator("[data-share-fallback]").is_visible()
                assert page.locator("#article-share-url").input_value() == canonical
                page.evaluate("Object.defineProperty(navigator, 'share', { value: async () => { throw new DOMException('cancelled', 'AbortError'); }, configurable: true })")
                page.locator('[data-share-action="native"]').click()
                assert page.locator("[data-share-status]").inner_text() == ""
                ctx.close()
            ctx = browser.new_context(viewport={"width": 390, "height": 800}, service_workers="block")
            ctx.route("**/*", block_external)
            ctx.add_init_script("Object.defineProperty(navigator, 'share', {value: undefined, configurable: true});")
            page = ctx.new_page()
            page.goto(origin + path, wait_until="domcontentloaded")
            assert page.locator('a[data-share-action="threads"]').is_visible()
            assert page.locator('[data-share-action="native"]').is_hidden()
            assert page.locator('[data-share-action="copy"]').is_visible()
            ctx.close()
            print(f"{path}: 320/390/1024px, Threads click intent, copy, denied-copy fallback, mock native share/cancel and unsupported share")
        browser.close()
finally:
    server.shutdown()
