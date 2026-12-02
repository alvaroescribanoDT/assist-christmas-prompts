"""Builds the web page (a single HTML file with no external dependencies)."""
import base64
import json
import re
from pathlib import Path

from . import brand, catalog
from .illustrations import TREE_SVG

PKG = Path(__file__).resolve().parent


def print_css():
    """CSS of the printable document, taken from the PDF template.

    The CSS of ``templates/pdf.html`` is reused so that the PDF generated from the page and the
    one generated from the command line are identical. All classes get the ``pd-`` prefix and the
    rules are scoped to the ``#printDoc`` container so they do not clash with the page styles.
    """
    tpl = (PKG / "templates/pdf.html").read_text(encoding="utf-8")
    css = re.search(r"<style>(.*?)</style>", tpl, re.S).group(1)
    css = re.sub(r"@font-face\{.*?\}", "", css, flags=re.S).replace("__FONTS__", "")
    out = []
    for sel, body in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
        sel = re.sub(r"/\*.*?\*/", "", sel, flags=re.S).strip()
        if not sel or sel.startswith("@") or sel in (":root", "html", "*", "body"):
            continue
        parts = ["#printDoc " + re.sub(r"\.([A-Za-z][\w-]*)", r".pd-\1", s.strip()) for s in sel.split(",")]
        out.append(",".join(parts) + "{" + body + "}")
    return "".join(out)


def _data_uri(path):
    return "data:image/png;base64," + base64.b64encode(Path(path).read_bytes()).decode()


def build(out_path):
    """Writes the page to ``out_path`` and returns its path."""
    d = catalog.load()
    problems = catalog.validate(d)
    if problems:
        raise SystemExit("Invalid catalog:\n  - " + "\n  - ".join(problems))
    data = {
        "areas": [{"id": a["id"], "icon": a["icon"], "ids": a["ids"]} for a in d["areas"]],
        "prompts": d["prompts"],
        "ui": d["ui"],
        "icons": d["icons"],
    }
    html = (PKG / "templates/site.html").read_text(encoding="utf-8")
    html = html.replace("__FAVICON__", brand.favicon_links())
    html = html.replace("__FONTS__", brand.fonts_css()).replace("__LOGO__", brand.logo_svg())
    html = html.replace("__IMG_MENU__", _data_uri(PKG / "assets/assist-menu.png"))
    html = html.replace("__IMG_ICON__", _data_uri(PKG / "assets/assist-icon-160.png"))
    html = html.replace("__PRINTCSS__", print_css())
    html = html.replace("__TREE__", TREE_SVG).replace("__DATA__", json.dumps(data, ensure_ascii=False))
    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    return out
