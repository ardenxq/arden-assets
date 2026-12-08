# Render every element with class "slide" in an HTML file to its own PNG.
# Usage: python3 tools/render_slides.py page.html out_prefix
# Output: out_prefix-1.png, out_prefix-2.png, ...
import sys, pathlib
from playwright.sync_api import sync_playwright

src, prefix = sys.argv[1], sys.argv[2]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(viewport={"width": 1200, "height": 1500}, device_scale_factor=1)
    pg.goto(pathlib.Path(src).resolve().as_uri())
    pg.evaluate("document.fonts.ready")
    pg.wait_for_timeout(500)
    slides = pg.locator(".slide")
    for i in range(slides.count()):
        out = f"{prefix}-{i+1}.png"
        slides.nth(i).screenshot(path=out)
        print(out)
    b.close()
