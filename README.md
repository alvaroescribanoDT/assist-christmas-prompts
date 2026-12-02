# Assist Christmas Prompts

**Personalised links that open Dynatrace Assist with a prompt already written and running**, plus a web page
and a PDF to hand them out. Built for the Christmas 2026 campaign: help a customer leave their environment in
order before the holidays and, along the way, discover Assist's agentic mode.

> **Personal initiative of the Dynatrace Iberia team.** It is not a Dynatrace product, it has no official
> support, and it is used at the sole responsibility of whoever uses it. See [Notices](#notices).
>
> **Internal-use repository.** It includes the DTFlow typeface, the Dynatrace logo and screenshots of the
> interface so that the page and the PDF are generated with the right branding. Share it only with Dynatrace
> colleagues; do not publish it outside the company.

![Top of the page: headline and Tenant ID card](docs/img/pagina-arriba.png)

![How to use it and requirements](docs/img/pagina-medio.png)

![Prompt list with search box and Download PDF button](docs/img/pagina-prompts.png)

More screenshots, including the PDF, in the [usage guide](docs/USAGE.md).

## What is included

| Piece | What it does |
|---|---|
| `catalog/` | A catalog of **44 prompts** in Spanish, English and Portuguese, grouped by area (Christmas, SRE, development, traces and logs, Kubernetes, infrastructure, cloud, databases, security, digital experience and business). |
| Web page | A single dependency-free HTML file. The user types their Tenant ID and every prompt becomes a link that opens Assist in their environment. It has search, filter by area, copy prompt and an ES/EN/PT selector (Spanish by default). |
| PDF | An A4 document with a cover page, how to use it, requirements and the 44 prompts as buttons. It is generated **from the page itself** (“Download PDF” button, via print-to-PDF) or **from the command line** (one PDF per customer, named after them). |

## How a link works

Assist opens with the question already asked through an app *intent link*:

```text
https://<tenant>.apps.dynatrace.com/ui/intent/dynatrace.davis.copilot/ask-question#<encoded JSON>
```

The JSON is `{"prompt":"…","execute":true}` encoded like `encodeURIComponent`. The Tenant ID is processed
**only in the browser** (or on your machine, for the PDF); it is never sent to any server.
More details in [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Examples

In [`examples/`](examples/):

- [`index.html`](examples/index.html): the built page (single file). Download it and open it in a browser; type
  any Tenant ID to get working links. GitHub shows HTML as source code, so use *Download raw file*.
- [`Assist_Christmas_MiEmpresa_abc12345.pdf`](examples/Assist_Christmas_MiEmpresa_abc12345.pdf) (Spanish) and
  [`Assist_Christmas_MiEmpresa_abc12345_EN.pdf`](examples/Assist_Christmas_MiEmpresa_abc12345_EN.pdf) (English):
  sample PDFs generated for the fictitious tenant `abc12345` and the company “Mi empresa”. Their buttons point to a
  tenant that does not exist; use them to see the layout, not to test the links.

The same files, plus the Portuguese PDF, are attached to the [releases](../../releases). Rebuild the examples
after changing the catalog or the templates (`python -m assist_prompts site` and `pdf`).

## Getting started

Requirements: Python 3.9+. To generate PDFs from the command line: `pip install -r requirements.txt` and
`python -m playwright install chromium`.

```bash
python -m assist_prompts check                        # validate the catalog
python -m assist_prompts site                         # build dist/index.html
python -m assist_prompts pdf --tenant abc12345        # dist/pdf/Assist_Christmas_abc12345.pdf
python -m assist_prompts pdf --tenant abc12345 --customer "My Customer" --lang all
python -m assist_prompts pdf --tenants-file tenants.txt   # one PDF per customer
```

`tenants.txt` holds one tenant per line, `id` or `id, Customer name` (copy `tenants.example.txt`; the real
file is in `.gitignore` so customer lists are never published).

PDF file names: `Assist_Christmas_<Customer>_<Tenant>.pdf` (`_EN` / `_PT` for those languages).

### Brand assets (typeface and logo)

The **DTFlow** typeface and the Dynatrace logo are in `assist_prompts/brand_assets/`, so the page and the PDF
come out with the right branding as soon as you clone the repository. They are Dynatrace brand material, which
is why the repository is **internal use only**. To use other assets, point `DT_BRAND_ASSETS` to a folder with
the same structure (`fonts/DTFlow-*.otf`, `images/dt-logo-white-horizontal.svg`, `images/dt-favicon.svg` and
`images/dt-favicon-64.png`). If they are missing, the output falls back to a system typeface and the word
“dynatrace” as text, and a warning is printed.

The screenshots in `assist_prompts/assets/` (Assist menu and icon) come from the Dynatrace interface.

## Structure

```text
catalog/            prompts.json (44 prompts × 3 languages) and areas.json (display order)
assist_prompts/
  links.py          resolve_host() and build_link(): the Assist link (same logic as the page)
  catalog.py        catalog loading and validation
  site.py           builds the page (one HTML file)
  pdf.py            builds the PDFs with Chromium (Playwright)
  brand.py          loads the brand typeface, logo and tab icon
  illustrations.py  Christmas tree as SVG
  templates/        site.html (page) and pdf.html (PDF)
  data/             ui.json (ES/EN/PT interface texts) and icons.json
  assets/           Assist screenshots used in the page
  brand_assets/     DTFlow typeface, Dynatrace logo and tab icon (internal use)
docs/               usage guide, architecture, catalog editing, prompt design and PDF
tests/              tests (links, catalog and JavaScript/Python parity)
```

## Tests

```bash
python -m unittest discover -s tests -t .
```

One test loads the page in Chromium and checks that the links built in JavaScript are identical to the Python
ones for the 44 prompts in the three languages (it is skipped if Playwright is not installed).

## Documentation

- [docs/USAGE.md](docs/USAGE.md): step-by-step usage guide with screenshots of the page and the PDF.
- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md): how it is built and why.
- [docs/CATALOG.md](docs/CATALOG.md): how to add or edit prompts, areas and texts.
- [docs/PROMPT_DESIGN.md](docs/PROMPT_DESIGN.md): prompt design rules and what was learned by testing them.
- [docs/PDF.md](docs/PDF.md): the two ways to generate the PDF and their limitations.

## Notices

- **Personal initiative, no support.** A project of the Dynatrace Iberia team; it is not a Dynatrace product and
  has no official support.
- **Verify the answers.** Assist is an AI system and can be wrong or lack enough data.
- **Data and permissions.** Prompts run in the user's tenant, with their permissions, and are read-only. Some
  answers may show sensitive information (for example, credentials in logs or exposed resources): review them
  before sharing your screen.
- **Cost.** Each run may consume DQL queries and AI units from the subscription, at a minimal cost.
- *Dynatrace* is a trademark of Dynatrace, Inc., used here for reference only. Provided “as is”, without
  warranties of any kind.

## License

All rights reserved, **for internal Dynatrace use only** (see [LICENSE](LICENSE)). The repository includes the
DTFlow typeface, the logo and screenshots of Dynatrace products, so it must not be published outside the
company. The license text is a draft by the team, pending Legal review.
