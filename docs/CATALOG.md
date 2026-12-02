# Editing the catalog

The prompts are written in **Spanish** (the source language) and translated to English and Portuguese. The
translations have not been reviewed by native speakers.

## `catalog/prompts.json`

A list with one object per prompt:

```json
{
  "id": "sre-01",
  "area": "sre",
  "tags": ["problems"],
  "sensitive": false,
  "requires": ["Dynatrace Intelligence (problemas)"],
  "es": {"title": "…", "prompt": "…"},
  "en": {"title": "…", "prompt": "…"},
  "pt": {"title": "…", "prompt": "…"}
}
```

| Field | Meaning |
|---|---|
| `id` | Stable identifier (`sre-01`, `k8s-02`, `nav-03`…). It is not shown to the user. |
| `area` | Area the prompt belongs to (must exist in `areas.json`). |
| `tags` | Data sources the prompt uses (`problems`, `traces`, `logs`, `k8s`, `hosts`, `rum`, `synth`, `slo`, `svc`, `vuln`, `rap`, `dbm`, `net`, `cloud`, `deploy`). Used by the search box. Their visible labels are in `ui.json` → `tags`. |
| `sensitive` | `true` if the answer may show sensitive information from the customer. It is catalog data; the page no longer shows a tag and the general notice is in the footer. |
| `requires` | What the prompt needs in the environment (informational). |
| `title` | Descriptive title: it reads as a summary of the use case. |
| `prompt` | The text sent to Assist. At most 300 characters, in every language. |

After editing:

```bash
python -m assist_prompts check          # ids, languages, length
python -m assist_prompts site           # rebuild the page
python -m unittest discover -s tests -t .
```

## `catalog/areas.json`

Display order. Each area has an `id`, an `icon` (the name of an icon in `data/icons.json`) and `ids` with the
prompts in the order they are shown. **Every prompt must appear in exactly one area**; `check` verifies it.
Christmas (`xmas`) is always first.

## Interface texts: `assist_prompts/data/ui.json`

One object per language (`es`, `en`, `pt`) with the same keys. It holds the texts of the page and of the PDF:

- `area_title`, `tab_title`, `area_desc`, `xmas_desc`: area names and descriptions.
- `acts`, `steps`, `reqs`: story, steps and requirements.
- `f_*`, `f1_*`…`f4_*`: footer notices.
- `pd_*`: PDF-specific texts (`pd_s1t/pd_s1d/pd_s1c` is step 1, with `{c}` and `{n}` as placeholders).

`check` warns if a key is missing in any language.

## Adding an area

1. Pick a new id and an existing icon from `icons.json` (or add one: a 24×24 SVG `path`).
2. Add the area to `areas.json` and its texts to `ui.json` (`area_title`, `tab_title`, `area_desc`).
3. Set `area` on the prompts that belong to it.
