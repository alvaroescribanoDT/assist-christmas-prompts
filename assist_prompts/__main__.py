"""Command line: ``python -m assist_prompts {check,site,pdf}``."""
import argparse
import sys

from . import catalog, site
from .links import resolve_host


def main(argv=None):
    ap = argparse.ArgumentParser(prog="python -m assist_prompts", description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)

    sub.add_parser("check", help="validate the catalog (ids, languages, prompt length)")

    s = sub.add_parser("site", help="build the web page as a single HTML file")
    s.add_argument("--out", default="dist/index.html", help="output file (default dist/index.html)")

    p = sub.add_parser("pdf", help="build the PDF with the links of a tenant")
    p.add_argument("--tenant", help="tenant ID (abc12345) or full URL")
    p.add_argument("--customer", default="", help="customer name (cover, step 1 and file name)")
    p.add_argument("--tenants-file", help="file with one tenant per line: “id” or “id, Customer”")
    p.add_argument("--lang", default="es", choices=["es", "en", "pt", "all"])
    p.add_argument("--out", default="dist/pdf", help="output folder (default dist/pdf)")
    p.add_argument("--keep-html", action="store_true", help="keep the intermediate HTML")

    a = ap.parse_args(argv)

    if a.cmd == "check":
        problems = catalog.validate()
        for x in problems:
            print("✗", x)
        if not problems:
            print("✓ catalog OK: %d prompts" % len(catalog.load()["prompts"]))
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
        ap.error("give --tenant or --tenants-file")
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
