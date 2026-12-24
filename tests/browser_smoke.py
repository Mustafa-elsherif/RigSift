"""Exercise the public build on desktop and mobile, without external services."""

import os
import shutil
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread

from playwright.sync_api import sync_playwright


def exercise(page, width):
    errors = []
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    page.set_default_timeout(12000)
    page.goto(f"http://127.0.0.1:{http.server_port}/", wait_until="networkidle")
    page.locator("#lab").wait_for()
    assert page.locator("html").get_attribute("lang") == "en"
    assert page.locator("#lang").count() == 0
    assert page.locator(".field img").evaluate("x=>x.naturalWidth>0")
    assert page.locator("circle").count() == 60
    assert page.locator("#metrics tr").count() == 4
    page.select_option("#head", "2")
    page.select_option("#filter", "review")
    page.locator("#threshold").press("Home")
    assert page.is_visible("#empty")
    assert page.is_disabled("#export")
    page.locator("#threshold").press("End")
    page.select_option("#filter", "errors")
    assert page.locator("#cycle option").count() > 0
    page.select_option("#sensor", "3")
    with page.expect_download() as event:
        page.click("#export")
    assert event.value.suggested_filename == "rigsift-pump.json"
    page.select_option("#filter", "all")
    page.select_option("#head", "1")
    page.select_option("#sensor", "0")
    page.locator("#threshold").press("Home")
    for _ in range(8):
        page.locator("#threshold").press("PageUp")
    assert page.evaluate("document.documentElement.scrollWidth") <= width
    assert not errors, errors
    if os.getenv("CAPTURE") and width == 1280:
        page.screenshot(path="docs/images/live.png", full_page=True)


if __name__ == "__main__":
    handler = partial(SimpleHTTPRequestHandler, directory="_site")
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as http:
        Thread(target=http.serve_forever, daemon=True).start()
        try:
            with sync_playwright() as p:
                browser = p.chromium.launch(
                    executable_path=os.getenv("CHROME_BIN")
                    or shutil.which("google-chrome")
                )
                for size in [(390, 844), (1280, 900)]:
                    tab = browser.new_page(
                        viewport=dict(zip(("width", "height"), size, strict=True))
                    )
                    exercise(tab, size[0])
                    print("Passed", size)
                    tab.close()
                browser.close()
        finally:
            http.shutdown()
