"""Recursos de marca Dynatrace (fuente DTFlow y logo).

Estos archivos NO se incluyen en el repositorio porque son material de marca. Se leen de una
carpeta con esta estructura::

    <assets>/fonts/DTFlow-{Hairline,Light,Medium,Semibold,Bold}.otf
    <assets>/images/dt-logo-white-horizontal.svg

La carpeta se toma, por orden, de la variable de entorno ``DT_BRAND_ASSETS`` o de
``~/.claude/skills/dt-slides/assets``. Si no existe, se genera igualmente la página con una
tipografía de sistema y el nombre «Dynatrace» en texto, y se avisa por pantalla.
"""
import base64
import os
import re
import sys
from pathlib import Path

DEFAULT_DIR = Path.home() / ".claude/skills/dt-slides/assets"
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
