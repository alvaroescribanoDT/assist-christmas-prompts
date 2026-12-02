# Editar el catálogo

## `catalog/prompts.json`

Una lista con un objeto por prompt:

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

| Campo | Significado |
|---|---|
| `id` | Identificador estable (`sre-01`, `k8s-02`, `nav-03`…). No se muestra al usuario. |
| `area` | Área a la que pertenece (debe existir en `areas.json`). |
| `tags` | Fuentes de datos que usa el prompt (`problems`, `traces`, `logs`, `k8s`, `hosts`, `rum`, `synth`, `slo`, `svc`, `vuln`, `rap`, `dbm`, `net`, `cloud`, `deploy`). Se usan en el buscador. Sus etiquetas visibles están en `ui.json` → `tags`. |
| `sensitive` | `true` si la respuesta puede mostrar información sensible del cliente. Es un dato de catálogo; la página ya no muestra una etiqueta, y el aviso general está en el pie. |
| `requires` | Qué necesita el prompt en el entorno (informativo). |
| `title` | Título descriptivo: se lee como un resumen del caso de uso. |
| `prompt` | Texto que se envía a Assist. |

Después de editar:

```bash
python -m assist_prompts check          # ids, idiomas, longitud
python -m assist_prompts site           # regenera la página
python -m unittest discover -s tests -t .
```

## `catalog/areas.json`

Orden de presentación. Cada área tiene `id`, `icon` (nombre de un icono de `data/icons.json`) e `ids` con los
prompts en el orden en que se muestran. **Cada prompt debe aparecer en una sola área**; `check` lo verifica.
Navidad (`xmas`) va siempre la primera.

## Textos de interfaz: `assist_prompts/data/ui.json`

Un objeto por idioma (`es`, `en`, `pt`) con las mismas claves. Contiene los textos de la página y del PDF:

- `area_title`, `tab_title`, `area_desc`, `xmas_desc`: nombres y descripciones de las áreas.
- `acts`, `steps`, `reqs`: historia, pasos y requisitos.
- `f_*`, `f1_*`…`f4_*`: avisos del pie.
- `pd_*`: textos propios del PDF (`pd_s1t/pd_s1d/pd_s1c` es el paso 1, con `{c}` y `{n}` como huecos).

`check` avisa si falta alguna clave en un idioma. Las traducciones al inglés y al portugués no han sido
revisadas por hablantes nativos.

## Añadir un área

1. Elige un id nuevo y un icono existente de `icons.json` (o añade uno: un `path` SVG de 24×24).
2. Añade el área en `areas.json` y sus textos en `ui.json` (`area_title`, `tab_title`, `area_desc`).
3. Asigna `area` a los prompts que correspondan.
