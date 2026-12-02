# PDF with links

Each PDF contains: a cover page with the tenant (and the customer, if given), how to use it in four steps,
requirements (including turning on agentic mode), an index by area with internal links, the 44 prompts as
“Open in Dynatrace” buttons, and the closing notices. Clicking a button opens Assist in the tenant with the
question already written and running.

## Two ways to generate it

| | From the page (“Download PDF”) | Command line |
|---|---|---|
| Who uses it | The user themselves, after typing their tenant | Whoever hands out PDFs to customers |
| How | Browser print-to-PDF | Chromium through Playwright |
| Page number | No | Yes (“Page x of y”) |
| File name | Suggested by the browser: `Assist_Christmas_<Company>_<Tenant>` | Fixed by the script |
| Installation | None | Playwright + Chromium |
| Many customers at once | No | Yes (`--tenants-file`) |

Content and look are the same: they share the style sheet.

### From the page

1. Type the Tenant ID (the buttons are disabled until it is valid).
2. Optional: type your company name; it appears on the cover and in the file name.
3. Click **Download PDF with my links** (in the tenant card or next to the search box).
4. In the print dialog choose **Save as PDF** and turn on **Background graphics**.

The PDF comes out in the language currently selected in the page.

### From the command line

```bash
python -m assist_prompts pdf --tenant abc12345 --customer "My Customer" --lang all
python -m assist_prompts pdf --tenants-file tenants.txt --lang es
```

Output goes to `dist/pdf/` (change it with `--out`). `--keep-html` keeps the intermediate HTML.

## Known limitations

- **Printing from the browser depends on the browser.** It has been checked with automated Chromium and in
  Chrome; it has not been tested thoroughly in Safari and Firefox. If “Background graphics” is off, the dark
  background comes out white. The page number is not available this way.
- **Some PDF viewers or mail clients truncate the very long button URLs.** Before sending a PDF to a customer,
  generate one with a real tenant and check a link with one click.
- **The link requires a session.** If the user has not signed in to Dynatrace, they will be asked to and will
  have to click again.
- **The PDF carries the tenant inside**: generate one per environment.
