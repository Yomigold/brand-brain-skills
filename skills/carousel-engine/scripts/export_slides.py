#!/usr/bin/env python3
"""Export every .slide element in a carousel HTML file as an individual JPEG, plus a ZIP of all slides.

Usage:
    python3 export_slides.py carousel.html out_dir [--scale 3] [--quality 97] [--selector .slide]

Requires: pip install playwright && python3 -m playwright install chromium
"""
import argparse
import sys
import zipfile
from pathlib import Path


def export(html_path: Path, out_dir: Path, scale: float = 3, quality: int = 97, selector: str = ".slide") -> list[Path]:
    from playwright.sync_api import sync_playwright

    html_path = html_path.resolve()
    if not html_path.is_file():
        raise FileNotFoundError(f"No such file: {html_path}")
    out_dir.mkdir(parents=True, exist_ok=True)

    files: list[Path] = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1200, "height": 1600}, device_scale_factor=scale)
        page.goto(html_path.as_uri(), wait_until="networkidle")
        page.evaluate("document.fonts && document.fonts.ready")
        slides = page.query_selector_all(selector)
        if not slides:
            browser.close()
            raise RuntimeError(f"No elements match '{selector}' in {html_path.name}")
        width = len(str(len(slides)))
        for i, el in enumerate(slides, 1):
            target = out_dir / f"slide-{str(i).zfill(max(2, width))}.jpg"
            el.scroll_into_view_if_needed()
            el.screenshot(path=str(target), type="jpeg", quality=quality)
            files.append(target)
        browser.close()

    zip_path = out_dir / f"{out_dir.name}-all-slides.zip"
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for f in files:
            z.write(f, f.name)
    return files + [zip_path]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("html", type=Path)
    ap.add_argument("out_dir", type=Path)
    ap.add_argument("--scale", type=float, default=3)
    ap.add_argument("--quality", type=int, default=97)
    ap.add_argument("--selector", default=".slide")
    a = ap.parse_args()
    try:
        out = export(a.html, a.out_dir, a.scale, a.quality, a.selector)
    except Exception as e:  # noqa: BLE001
        print(f"Error: {e}", file=sys.stderr)
        return 1
    for f in out:
        print(f)
    return 0


if __name__ == "__main__":
    sys.exit(main())
