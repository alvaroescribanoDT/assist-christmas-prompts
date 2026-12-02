# Arquitectura

## Objetivo

Que un cliente pueda abrir Dynatrace Assist **con la pregunta ya escrita y ejecutada** en su propio
entorno, sin copiar y pegar, y que quien reparte los prompts pueda hacerlo con una página o un PDF.

## Piezas

```
catalog/*.json ──┐
data/ui.json ────┼─► catalog.py ─► site.py ─► dist/index.html   (página, un solo archivo)
data/icons.json ─┘                └► pdf.py  ─► dist/pdf/*.pdf   (Chromium)
                         links.py ◄── usado por pdf.py (Python) y replicado en site.html (JavaScript)
```

- **Fuente única de datos.** Los prompts y los textos de interfaz viven en JSON. Ni la página ni el PDF
  tienen texto de contenido incrustado en el código.
- **Un solo HTML.** `site.py` incrusta fuente, logo, imágenes y datos en `templates/site.html`, así que la
  página se puede enviar como adjunto o alojar en cualquier sitio estático. No hay servidor ni llamadas externas.
- **Enlaces en el cliente.** El Tenant ID se resuelve en el navegador (`resolveHost` / `buildLink`). Python
  tiene la misma lógica en `links.py` para los PDF por línea de comandos. Una prueba
  (`tests/test_js_parity.py`) garantiza que ambas producen exactamente la misma URL.

## El enlace

`https://<host>/ui/intent/dynatrace.davis.copilot/ask-question#<fragmento>`

- `<host>`: el Tenant ID se completa a `<id>.apps.dynatrace.com`; se acepta una URL completa y
  `*.live.dynatrace.com` se convierte a `*.apps.dynatrace.com`. También `dynatracelabs.com`.
- `<fragmento>`: `{"prompt":"…","execute":true}` sin espacios, con `encodeURIComponent` y escapando también
  `! ' ( ) *`.

## La página

`templates/site.html` es HTML + CSS + JavaScript sin dependencias. Estado en la URL (`?lang=`, `?tenant=`,
`?area=`) y en `localStorage` (idioma, tenant, pestaña, empresa; siempre con `try/catch`). El idioma por
defecto es español.

### Descargar PDF desde la página

El botón construye un documento imprimible oculto (`#printDoc`) a partir de los mismos datos y llama a
`window.print()`. Detalles y límites en [PDF.md](PDF.md).

## El PDF por línea de comandos

`pdf.py` rellena `templates/pdf.html` y lo imprime con Chromium (Playwright). El **CSS del PDF es la única
fuente** también para el documento imprimible de la página: `site.py` lo toma de `pdf.html`, prefija las
clases con `pd-` y lo limita a `#printDoc` (función `print_css()`).

Decisiones de diseño del PDF que conviene conocer:

- Los márgenes superior e inferior **no** se hacen con `@page margin` (Chromium los pinta en blanco en el
  PDF). Se usa una tabla con `thead`/`tfoot` de altura fija, que se repiten en cada página, y `@page margin: 0`.
- El texto con degradado (`background-clip: text`) deja líneas finas al convertirlo a PDF; se sustituye por
  colores sólidos por letra (`spec_text`).
- Cada sección de prompts tiene `break-inside: avoid` para que no se parta entre páginas.
- Un fondo `position: fixed` repetido en cada página evita franjas blancas en la última página al imprimir.

## Marca

La fuente DTFlow y el logo están en `assist_prompts/brand_assets/` (ver `brand.py`), por lo que el repositorio
es de uso interno. Si se usara otra carpeta sin esos archivos, la salida usa fuentes de sistema y el nombre en
texto. Los colores siguen la paleta Dynatrace Corporate 2026.
