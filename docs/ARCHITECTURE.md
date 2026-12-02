# Architecture

## Goal

Let a customer open Dynatrace Assist **with the question already written and running** in their own
environment, without copy and paste, and let whoever hands out the prompts do it with a web page or a PDF.

## Pieces

```
catalog/*.json ──┐
data/ui.json ────┼─► catalog.py ─► site.py ─► dist/index.html   (page, a single file)
data/icons.json ─┘                └► pdf.py  ─► dist/pdf/*.pdf   (Chromium)
                         links.py ◄── used by pdf.py (Python) and replicated in site.html (JavaScript)
```

- **Single source of data.** Prompts and interface texts live in JSON. Neither the page nor the PDF has
  content text embedded in the code.
- **One HTML file.** `site.py` inlines the typeface, logo, images and data into `templates/site.html`, so the
  page can be sent as an attachment or hosted on any static site. There is no server and there are no external calls.
- **Links built on the client.** The Tenant ID is resolved in the browser (`resolveHost` / `buildLink`). Python
  has the same logic in `links.py` for command-line PDFs. A test (`tests/test_js_parity.py`) guarantees both
  produce exactly the same URL.

## The link

`https://<host>/ui/intent/dynatrace.davis.copilot/ask-question#<fragment>`

- `<host>`: the Tenant ID is completed to `<id>.apps.dynatrace.com`; a full URL is accepted and
  `*.live.dynatrace.com` is converted to `*.apps.dynatrace.com`. `dynatracelabs.com` hosts are also accepted.
- `<fragment>`: `{"prompt":"…","execute":true}` without spaces, encoded with `encodeURIComponent` and also
  escaping `! ' ( ) *`.

## The page

`templates/site.html` is HTML + CSS + JavaScript with no dependencies. State lives in the URL (`?lang=`,
`?tenant=`, `?area=`) and in `localStorage` (language, tenant, tab, company; always wrapped in `try/catch`).
The default language is Spanish.

### Download PDF from the page

The button builds a hidden printable document (`#printDoc`) from the same data and calls `window.print()`.
Details and limits in [PDF.md](PDF.md).

## The command-line PDF

`pdf.py` fills `templates/pdf.html` and prints it with Chromium (Playwright). **The PDF CSS is the single
source** for the printable document in the page too: `site.py` takes it from `pdf.html`, prefixes the classes
with `pd-` and scopes it to `#printDoc` (function `print_css()`).

PDF design decisions worth knowing:

- The top and bottom margins are **not** made with `@page margin` (Chromium paints them white in the PDF). A
  table with fixed-height `thead`/`tfoot`, repeated on every page, is used instead, with `@page margin: 0`.
- Gradient text (`background-clip: text`) leaves thin lines when converted to PDF; it is replaced by solid
  colours per letter (`spec_text`).
- Every prompt section has `break-inside: avoid` so it does not split across pages.
- A repeated `position: fixed` background on every page avoids white bands on the last page when printing.

## Brand

The DTFlow typeface, the logo and the tab icon are in `assist_prompts/brand_assets/` (see `brand.py`), which is
why the repository is internal use. If another folder without those files is used, the output falls back to
system fonts and the name as text. Colours follow the Dynatrace Corporate 2026 palette.
