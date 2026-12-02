"""Genera PDF A4 con los enlaces de Assist personalizados para un tenant (y, opcionalmente, un cliente).

Usa ``templates/pdf.html`` y Chromium (Playwright) para imprimir. Cada prompt es un botón que abre
Dynatrace Assist en el tenant con la pregunta ya escrita y ejecutada.
"""
import html
import re
import unicodedata
from pathlib import Path

from . import brand, catalog
from .illustrations import TREE_SVG
from .links import build_link, resolve_host, short_id
from .site import _data_uri, PKG

DOC_AGENT = ("https://docs.dynatrace.com/docs/dynatrace-intelligence/agentic-and-generative-ai/"
             "agentic-and-generative-ai-getting-started")
DOC_HOME = "https://docs.dynatrace.com"
STOPS = [(0x49, 0xC2, 0xB3), (0x3B, 0xAC, 0xF0), (0x19, 0x66, 0xFF), (0x5E, 0x28, 0xE5), (0x8D, 0x1C, 0xDC), (0xC9, 0x3F, 0xDB)]

esc = lambda s: html.escape(str(s), quote=True)


def spec_text(s, upto=1.0):
    """Texto con el espectro Dynatrace como color sólido por letra.

    (El degradado con ``background-clip:text`` deja líneas finas en los PDF.)
    """
    n = max(len(s) - 1, 1)
    out = []
    for i, ch in enumerate(s):
        x = (i / n) * upto * (len(STOPS) - 1)
        k = min(int(x), len(STOPS) - 2)
        f = x - k
        c = tuple(round(STOPS[k][j] + (STOPS[k + 1][j] - STOPS[k][j]) * f) for j in range(3))
        out.append('<span style="color:#%02X%02X%02X">%s</span>' % (c + (esc(ch),)))
    return "".join(out)


def icon(icons, name, size=16):
    return ('<svg width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="#49C2B3" stroke-width="1.8" '
            'stroke-linecap="round" stroke-linejoin="round"><path d="%s"/></svg>' % (size, size, icons[name]))


def render(host, lang, customer="", data=None):
    """HTML completo del PDF para ``host`` en el idioma ``lang``."""
    d = data or catalog.load()
    u, prompts, icons = d["ui"][lang], d["prompts"], d["icons"]
    h = (PKG / "templates/pdf.html").read_text(encoding="utf-8")

    cust = u["pd_s1c"].format(n=customer) if customer else ""
    steps_src = [{"t": u["pd_s1t"], "d": u["pd_s1d"].format(c=cust)}] + list(u["steps"][1:])
    steps = "".join('<div class="step"><i>%02d</i><h4>%s</h4><p>%s</p></div>' % (i + 1, esc(x["t"]), esc(x["d"]))
                    for i, x in enumerate(steps_src))
    reqs = "".join('<div class="req"><h4>%s</h4><p>%s</p></div>' % (esc(r["t"]), esc(r["d"])) for r in u["reqs"][:4])

    areas_html, toc_html = [], []
    for a in d["areas"]:
        aid, ids = a["id"], a["ids"]
        desc = u["xmas_desc"] if aid == "xmas" else u["area_desc"][aid]
        toc_html.append('<a href="#a-%s">%s %s<span>%d</span></a>' % (aid, icon(icons, a["icon"]), esc(u["tab_title"][aid]), len(ids)))
        cards = []
        for pid in ids:
            p = prompts[pid][lang]
            link = build_link(host, p["p"])
            cards.append('<div class="card"><h3><a href="%s">%s</a></h3><a class="go" href="%s">%s</a></div>'
                         % (esc(link), esc(p["t"]), esc(link), esc(u["pd_go"])))
        areas_html.append(
            '<section class="area %s" id="a-%s"><div class="area-h"><span class="ic">%s</span><h2>%s</h2></div>'
            '<p class="desc">%s</p><div class="bar"></div>%s</section>'
            % ("xmas" if aid == "xmas" else "", aid, icon(icons, a["icon"], 17), esc(u["area_title"][aid]), esc(desc), "".join(cards)))

    disc = "".join("<div><h4>%s</h4><p>%s</p></div>" % (esc(u["f%d_t" % i]), esc(u["f%d_p" % i])) for i in (1, 2, 3, 4))
    links = '<a href="%s">%s</a><a href="%s">%s</a>' % (DOC_AGENT, esc(u["f_l1"]), DOC_HOME, esc(u["f_l2"]))
    words = u["hero_title"].split(" ")
    hero = esc(" ".join(words[:-1])) + " " + spec_text(words[-1], .85)
    cover_customer = ('<div style="font-size:11pt;color:#B0B5BD;margin-bottom:2px">%s</div>' % esc(customer)) if customer else ""

    rep = {
        "__LANG__": lang, "__TITLE__": "%s · Dynatrace Assist" % u["hero_title"], "__FONTS__": brand.fonts_css(),
        "__LOGO__": brand.logo_svg(), "__TREE__": TREE_SVG, "__HERO_TITLE__": hero, "__HERO_SUB__": esc(u["hero_sub"]),
        "__TENANT_LABEL__": esc(u["pd_label"]), "__HOST__": cover_customer + esc(host), "__COVER_HINT__": esc(u["pd_cover_hint"]),
        "__HOW_TITLE__": esc(u["how_title"]), "__HOW_LEAD__": esc(u["pd_how_lead"]), "__STEPS__": steps,
        "__REQ_TITLE__": esc(u["req_title"]), "__AGENT_TITLE__": esc(u["agent_title"]), "__AGENT_TEXT__": esc(u["agent_text"]),
        "__AGENT_URL__": DOC_AGENT, "__AGENT_LINK__": esc(u["agent_link"]),
        "__IMG_ICON__": _data_uri(PKG / "assets/assist-icon-160.png"),
        "__REQS__": reqs, "__TOC_TITLE__": esc(u["pd_toc"]), "__TOC__": "".join(toc_html), "__AREAS__": "".join(areas_html),
        "__F_UNOF__": esc(u["f_unof"]), "__DISC__": disc, "__F_DOCS__": esc(u["f_docs"]), "__DOC_LINKS__": links,
        "__F_TM__": esc(u["f_tm"]),
    }
    for k, v in rep.items():
        h = h.replace(k, v)
    return h


def _footer(u):
    return ('<div style="width:100%%;font-family:Arial,Helvetica,sans-serif;font-size:7px;color:#8A90A0;padding:0 16mm;'
            'display:flex;justify-content:flex-end;-webkit-print-color-adjust:exact">'
            '<span>%s <span class="pageNumber"></span> %s <span class="totalPages"></span></span></div>' % (u["pd_page"], u["pd_of"]))


def file_name(host, lang, customer=""):
    """``Assist_Christmas_<Cliente>_<Tenant>[_EN|_PT]`` (sin extensión)."""
    cname = ""
    if customer:
        ascii_ = unicodedata.normalize("NFKD", customer).encode("ascii", "ignore").decode()
        cname = re.sub(r"[^A-Za-z0-9]+", "", "".join(w[:1].upper() + w[1:] for w in ascii_.split()))
    return "_".join(x for x in ["Assist", "Christmas", cname, short_id(host), "" if lang == "es" else lang.upper()] if x)


def read_tenants(path):
    """Lee un fichero con un tenant por línea: ``id`` o ``id, Nombre del cliente`` (``#`` = comentario)."""
    out = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.split("#", 1)[0].strip()
        if line:
            tid, _, label = [x.strip() for x in line.partition(",")]
            out.append((tid, label))
    return out


def generate(jobs, langs, out_dir, keep_html=False):
    """Genera los PDF. ``jobs`` es una lista de ``(tenant, cliente)``. Devuelve las rutas creadas."""
    from playwright.sync_api import sync_playwright  # import tardío: solo hace falta para el PDF

    data = catalog.load()
    out = Path(out_dir).resolve()
    out.mkdir(parents=True, exist_ok=True)
    created = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for tid, customer in jobs:
            host = resolve_host(tid)
            for lang in langs:
                name = file_name(host, lang, customer)
                html_path = out / (name + ".html")
                html_path.write_text(render(host, lang, customer, data), encoding="utf-8")
                page = browser.new_page()
                try:
                    page.goto(html_path.as_uri())
                    page.emulate_media(media="print")
                    page.pdf(path=str(out / (name + ".pdf")), prefer_css_page_size=True, print_background=True,
                             display_header_footer=True, header_template="<span></span>", footer_template=_footer(data["ui"][lang]))
                finally:
                    page.close()
                    if not keep_html:
                        html_path.unlink()
                created.append(out / (name + ".pdf"))
        browser.close()
    return created
