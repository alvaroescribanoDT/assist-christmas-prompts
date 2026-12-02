"""Checks that the PDF links (Python) are identical to the page links (JavaScript).

It needs Playwright and Chromium; if they are not installed, the test is skipped.
"""
import tempfile
import unittest
from pathlib import Path

from assist_prompts import catalog, site
from assist_prompts.links import build_link

try:
    from playwright.sync_api import sync_playwright
except ImportError:  # pragma: no cover
    sync_playwright = None


@unittest.skipIf(sync_playwright is None, "playwright is not installed")
class JsParity(unittest.TestCase):
    def test_identical_links(self):
        host = "abc12345.apps.dynatrace.com"
        d = catalog.load()
        with tempfile.TemporaryDirectory() as tmp:
            page_path = site.build(Path(tmp) / "index.html")
            with sync_playwright() as pw:
                browser = pw.chromium.launch()
                page = browser.new_page()
                page.goto(page_path.as_uri())
                diffs = []
                for pid, p in d["prompts"].items():
                    for lang in ("es", "en", "pt"):
                        js = page.evaluate("([h, t]) => buildLink(h, t)", [host, p[lang]["p"]])
                        if js != build_link(host, p[lang]["p"]):
                            diffs.append((pid, lang))
                browser.close()
        self.assertEqual(diffs, [])


if __name__ == "__main__":
    unittest.main()
