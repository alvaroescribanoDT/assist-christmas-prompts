"""Línea de comandos: ``python -m assist_prompts {check,site,pdf}``."""
import argparse
import sys

from . import catalog, site
from .links import resolve_host


def main(argv=None):
    ap = argparse.ArgumentParser(prog="python -m assist_prompts", description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)

    sub.add_parser("check", help="valida el catálogo (ids, idiomas, longitud de los prompts)")

    s = sub.add_parser("site", help="genera la página web en un solo HTML")
    s.add_argument("--out", default="dist/index.html", help="archivo de salida (por defecto dist/index.html)")

    p = sub.add_parser("pdf", help="genera el PDF con los enlaces de un tenant")
    p.add_argument("--tenant", help="ID de tenant (abc12345) o URL completa")
    p.add_argument("--customer", default="", help="nombre del cliente (portada, paso 1 y nombre del archivo)")
    p.add_argument("--tenants-file", help="fichero con un tenant por línea: «id» o «id, Cliente»")
    p.add_argument("--lang", default="es", choices=["es", "en", "pt", "all"])
    p.add_argument("--out", default="dist/pdf", help="carpeta de salida (por defecto dist/pdf)")
    p.add_argument("--keep-html", action="store_true", help="conserva el HTML intermedio")

    a = ap.parse_args(argv)

    if a.cmd == "check":
        problems = catalog.validate()
        for x in problems:
            print("✗", x)
        for x in catalog.warnings():
            print("aviso:", x)
        if not problems:
            print("✓ catálogo correcto: %d prompts" % len(catalog.load()["prompts"]))
        return 1 if problems else 0

    if a.cmd == "site":
        print("✓", site.build(a.out))
        return 0

    from . import pdf
    jobs = []
    if a.tenants_file:
        jobs += pdf.read_tenants(a.tenants_file)
    if a.tenant:
        jobs.append((a.tenant, a.customer))
    if not jobs:
        ap.error("indica --tenant o --tenants-file")
    for tid, _ in jobs:
        try:
            resolve_host(tid)
        except ValueError as e:
            ap.error(str(e))
    langs = ["es", "en", "pt"] if a.lang == "all" else [a.lang]
    for path in pdf.generate(jobs, langs, a.out, a.keep_html):
        print("✓", path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
