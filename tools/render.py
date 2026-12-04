# Usage: python3 render.py card.html out.png 1600 900 1
import sys, pathlib
from playwright.sync_api import sync_playwright
src, out, w, h, scale = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5])
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=scale)
    pg.goto(pathlib.Path(src).resolve().as_uri()); pg.wait_for_timeout(400)
    pg.locator("#c").screenshot(path=out)
    b.close()
