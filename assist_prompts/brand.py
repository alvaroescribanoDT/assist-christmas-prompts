"""Recursos de marca Dynatrace (fuente DTFlow y logo).

Están incluidos en ``assist_prompts/brand_assets/`` (solo para uso interno de Dynatrace; ver el
README) con esta estructura::

    brand_assets/fonts/DTFlow-{Hairline,Light,Medium,Semibold,Bold}.otf
    brand_assets/images/dt-logo-white-horizontal.svg

Se puede usar otra carpeta con la misma estructura mediante la variable de entorno
``DT_BRAND_ASSETS``. Si faltan, se genera igualmente la página con una tipografía de sistema y el
nombre «Dynatrace» en texto, y se avisa por pantalla.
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
    """``@font-face`` de DTFlow embebidos en base64 (cadena vacía si no hay recursos)."""
    d = assets_dir() / "fonts"
    rules = []
    for name, weight in FONT_WEIGHTS:
        f = d / ("DTFlow-%s.otf" % name)
        if not f.exists():
            print("aviso: falta %s; se usará la tipografía de reserva" % f, file=sys.stderr)
            return ""
        rules.append(
            "@font-face{font-family:'DTFlow';src:url(data:font/opentype;base64,%s) format('opentype');"
            "font-weight:%d;font-display:swap}" % (_b64(f), weight)
        )
    return "\n".join(rules)


def favicon_links():
    """Etiquetas ``<link rel="icon">`` con el símbolo de Dynatrace (SVG y PNG de reserva) en base64.

    Devuelve una cadena vacía si faltan los archivos de ``images/``.
    """
    d = assets_dir() / "images"
    svg, png = d / "dt-favicon.svg", d / "dt-favicon-64.png"
    if not (svg.exists() and png.exists()):
        print("aviso: faltan los iconos de la pestaña en %s" % d, file=sys.stderr)
        return ""
    return ('<link rel="icon" type="image/svg+xml" href="data:image/svg+xml;base64,%s">\n'
            '<link rel="icon" type="image/png" sizes="64x64" href="data:image/png;base64,%s">' % (_b64(svg), _b64(png)))


def logo_svg():
    """Logo blanco horizontal en SVG en línea, con clase ``logo`` (texto si no hay recursos)."""
    f = assets_dir() / "images/dt-logo-white-horizontal.svg"
    if not f.exists():
        print("aviso: falta %s; se usará el nombre en texto" % f, file=sys.stderr)
        return '<span class="logo" role="img" aria-label="Dynatrace" style="font-weight:500;color:#fff">dynatrace</span>'
    svg = f.read_text()
    svg = re.sub(r"<\?xml.*?\?>|<!--.*?-->", "", svg, flags=re.S)
    svg = re.sub(r'\s(width|height|x|y)="[^"]*"', "", svg, count=4)
    svg = svg.replace("<svg ", '<svg class="logo" role="img" aria-label="Dynatrace" ', 1)
    return re.sub(r"\s+", " ", svg)
