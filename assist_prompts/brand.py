"""Dynatrace brand assets (DTFlow typeface, logo and tab icon).

They are included in ``assist_prompts/brand_assets/`` (internal Dynatrace use only; see the
README) with this structure::

    brand_assets/fonts/DTFlow-{Hairline,Light,Medium,Semibold,Bold}.otf
    brand_assets/images/dt-logo-white-horizontal.svg
    brand_assets/images/dt-favicon.svg and dt-favicon-64.png

Another folder with the same structure can be used through the ``DT_BRAND_ASSETS`` environment
variable. If they are missing, the page is still generated with a system typeface and the name
“Dynatrace” as text, and a warning is printed.
"""
import base64
import os
import re
import sys
from pathlib import Path

DEFAULT_DIR = Path(__file__).resolve().parent / "brand_assets"
FONT_WEIGHTS = [("Hairline", 100), ("Light", 300), ("Medium", 500), ("Semibold", 600), ("Bold", 700)]


def assets_dir():
    return Path(os.environ.get("DT_BRAND_ASSETS") or DEFAULT_DIR)


def _b64(path):
    return base64.b64encode(Path(path).read_bytes()).decode()


def fonts_css():
    """DTFlow ``@font-face`` rules embedded as base64 (empty string if the assets are missing)."""
    d = assets_dir() / "fonts"
    rules = []
    for name, weight in FONT_WEIGHTS:
        f = d / ("DTFlow-%s.otf" % name)
        if not f.exists():
            print("warning: %s is missing; the fallback typeface will be used" % f, file=sys.stderr)
            return ""
        rules.append(
            "@font-face{font-family:'DTFlow';src:url(data:font/opentype;base64,%s) format('opentype');"
            "font-weight:%d;font-display:swap}" % (_b64(f), weight)
        )
    return "\n".join(rules)


def favicon_links():
    """``<link rel="icon">`` tags with the Dynatrace symbol (SVG and PNG fallback) as base64.

    Returns an empty string if the files in ``images/`` are missing.
    """
    d = assets_dir() / "images"
    svg, png = d / "dt-favicon.svg", d / "dt-favicon-64.png"
    if not (svg.exists() and png.exists()):
        print("warning: the tab icons are missing in %s" % d, file=sys.stderr)
        return ""
    return ('<link rel="icon" type="image/svg+xml" href="data:image/svg+xml;base64,%s">\n'
            '<link rel="icon" type="image/png" sizes="64x64" href="data:image/png;base64,%s">' % (_b64(svg), _b64(png)))


def logo_svg():
    """Horizontal white logo as inline SVG, with class ``logo`` (plain text if the assets are missing)."""
    f = assets_dir() / "images/dt-logo-white-horizontal.svg"
    if not f.exists():
        print("warning: %s is missing; the name will be used as text" % f, file=sys.stderr)
        return '<span class="logo" role="img" aria-label="Dynatrace" style="font-weight:500;color:#fff">dynatrace</span>'
    svg = f.read_text()
    svg = re.sub(r"<\?xml.*?\?>|<!--.*?-->", "", svg, flags=re.S)
    svg = re.sub(r'\s(width|height|x|y)="[^"]*"', "", svg, count=4)
    svg = svg.replace("<svg ", '<svg class="logo" role="img" aria-label="Dynatrace" ', 1)
    return re.sub(r"\s+", " ", svg)
