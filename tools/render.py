# Renders build/page.html to entry.png with headless Playwright + Chromium
# at exactly 1024x1024, then optimises the PNG with Pillow.
# Run: python3 tools/render.py  (from the repo root)

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PAGE = os.path.join(ROOT, "build", "page.html")
OUT = os.path.join(ROOT, "entry.png")


def main():
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1024, "height": 1024},
                                device_scale_factor=1)
        page.goto("file://" + PAGE)
        page.wait_for_timeout(400)
        # Report layout overflow before screenshotting.
        metrics = page.evaluate(
            "() => { const el = document.querySelector('.page');"
            " return {scrollH: el.scrollHeight, scrollW: el.scrollWidth,"
            " clientH: el.clientHeight}; }")
        print("page metrics:", metrics)
        page.screenshot(path=OUT)
        browser.close()
    # Optimise: re-save with Pillow at max compression; keep RGB.
    from PIL import Image
    img = Image.open(OUT)
    print("rendered:", img.size, img.mode)
    img.save(OUT, optimize=True, compress_level=9)
    size = os.path.getsize(OUT)
    print(f"entry.png: {size} bytes ({size / 1024:.1f} KB)")
    return size


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
