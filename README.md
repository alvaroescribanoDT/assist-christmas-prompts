# Assist Christmas Prompts

**Enlaces personalizados que abren Dynatrace Assist con un prompt ya escrito y ejecutado**, más una
página web y un PDF para repartirlos. Pensado para la campaña de Navidad 2026: ayudar a que un
cliente deje su entorno en orden antes de irse de vacaciones y, de paso, descubra el modo agéntico de Assist.

> **Iniciativa personal del equipo de Dynatrace Iberia.** No es un producto de Dynatrace, no tiene soporte
> oficial y su uso es bajo la responsabilidad de quien lo utiliza. Ver [Avisos](#avisos).
>
> **Repositorio de uso interno.** Incluye la fuente DTFlow, el logo de Dynatrace y capturas de la interfaz
> para que la página y el PDF se generen con la marca correcta. Compártelo solo con compañeros de
> Dynatrace; no lo publiques fuera de la compañía.

*English summary:* a catalog of 44 read-only prompts (ES/EN/PT) for Dynatrace Assist, a single-file
landing page that turns a tenant ID into one-click deep links, and a PDF generator (also available
from the page via “Download PDF”). Run `python -m assist_prompts --help`.

## Vista previa

![Parte superior de la página: titular y tarjeta del Tenant ID](docs/img/pagina-arriba.png)

![Cómo se usa y requisitos](docs/img/pagina-medio.png)

![Lista de prompts con buscador y botón Descargar PDF](docs/img/pagina-prompts.png)

Más capturas, también del PDF, en la [guía de uso](docs/USAGE.md).

## Qué incluye

| Pieza | Qué hace |
|---|---|
| `catalog/` | Catálogo de **44 prompts** en español, inglés y portugués, agrupados por área (Navidad, SRE, desarrollo, trazas y logs, Kubernetes, infraestructura, cloud, bases de datos, seguridad, experiencia digital y negocio). |
| Página web | Un único HTML sin dependencias. El usuario escribe su Tenant ID y cada prompt se convierte en un enlace que abre Assist en su entorno. Incluye buscador, filtro por área, copiar prompt y selector ES/EN/PT. |
| PDF | Documento A4 con la portada, cómo se usa, requisitos y los 44 prompts como botones. Se genera **desde la propia página** (botón «Descargar PDF», vía imprimir a PDF) o **por línea de comandos** (un PDF por cliente, con su nombre). |

## Cómo funciona un enlace

Assist se abre con la pregunta ya hecha mediante un *intent link* de la app:

```
https://<tenant>.apps.dynatrace.com/ui/intent/dynatrace.davis.copilot/ask-question#<JSON codificado>
```

El JSON es `{"prompt":"…","execute":true}` codificado como `encodeURIComponent`. El Tenant ID se
procesa **solo en el navegador** (o en tu máquina, para el PDF): no se envía a ningún servidor.
Más detalles en [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Empezar

Requisitos: Python 3.9+. Para generar PDF por línea de comandos: `pip install -r requirements.txt`
y `python -m playwright install chromium`.

```bash
python -m assist_prompts check                        # valida el catálogo
python -m assist_prompts site                         # genera dist/index.html
python -m assist_prompts pdf --tenant abc12345        # dist/pdf/Assist_Christmas_abc12345.pdf
python -m assist_prompts pdf --tenant abc12345 --customer "Mi Cliente" --lang all
python -m assist_prompts pdf --tenants-file tenants.txt   # un PDF por cliente
```

`tenants.txt` lleva un tenant por línea, `id` o `id, Nombre del cliente` (copia `tenants.example.txt`;
el fichero real está en `.gitignore` para no publicar listas de clientes).

Nombre de los PDF: `Assist_Christmas_<Cliente>_<Tenant>.pdf` (`_EN` / `_PT` en esos idiomas).

### Recursos de marca (fuente y logo)

La fuente **DTFlow** y el logo de Dynatrace están en `assist_prompts/brand_assets/`, así que la página y el
PDF salen con la marca correcta nada más clonar el repositorio. Son material de marca de Dynatrace: por eso
el repositorio es de **uso interno**. Para usar otros recursos, apunta `DT_BRAND_ASSETS` a una carpeta con la
misma estructura (`fonts/DTFlow-*.otf` e `images/dt-logo-white-horizontal.svg`). Si faltan, se genera con una
tipografía de sistema y el nombre «dynatrace» en texto, y se avisa.

Las capturas de `assist_prompts/assets/` (menú de Assist e icono) proceden de la interfaz de Dynatrace.

## Estructura

```
catalog/            prompts.json (44 prompts × 3 idiomas) y areas.json (orden de presentación)
assist_prompts/
  links.py          resolve_host() y build_link(): el enlace de Assist (misma lógica que la página)
  catalog.py        carga y validación del catálogo
  site.py           genera la página (un HTML)
  pdf.py            genera los PDF con Chromium (Playwright)
  brand.py          carga la fuente y el logo de marca
  illustrations.py  árbol de Navidad en SVG
  templates/        site.html (página) y pdf.html (PDF)
  data/             ui.json (textos ES/EN/PT) e icons.json
  assets/           capturas de Assist usadas en la página
  brand_assets/     fuente DTFlow y logo de Dynatrace (uso interno)
docs/               arquitectura, diseño de prompts, edición del catálogo y PDF
tests/              pruebas (enlaces, catálogo y paridad JavaScript/Python)
```

## Pruebas

```bash
python -m unittest discover -s tests -t .
```

Incluye una prueba que carga la página en Chromium y comprueba que los enlaces generados en JavaScript
son idénticos a los de Python para los 44 prompts en los tres idiomas (se omite si no hay Playwright).

## Documentación

- [docs/USAGE.md](docs/USAGE.md): guía de uso paso a paso, con capturas de la página y del PDF.
- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md): cómo está construido y por qué.
- [docs/CATALOG.md](docs/CATALOG.md): cómo añadir o editar prompts, áreas y textos.
- [docs/PROMPT_DESIGN.md](docs/PROMPT_DESIGN.md): reglas de diseño de los prompts y lo que se aprendió al probarlos.
- [docs/PDF.md](docs/PDF.md): las dos formas de generar el PDF y sus limitaciones.

## Avisos

- **Iniciativa personal, sin soporte.** Proyecto del equipo de Dynatrace Iberia; no es un producto de
  Dynatrace ni cuenta con soporte oficial.
- **Verifica las respuestas.** Assist es un sistema de IA y puede equivocarse o no tener datos suficientes.
- **Datos y permisos.** Los prompts se ejecutan en el tenant del usuario, con sus permisos, y son de solo
  lectura. Algunas respuestas pueden mostrar información sensible (por ejemplo, credenciales en logs o
  recursos expuestos): conviene revisarlas antes de compartir pantalla.
- **Coste.** Cada ejecución puede consumir consultas DQL y unidades de IA de la suscripción, con un coste mínimo.
- *Dynatrace* es una marca de Dynatrace, Inc., usada aquí solo como referencia. Se ofrece «tal cual», sin garantías.

## Licencia

Todos los derechos reservados, **solo para uso interno de Dynatrace** (ver [LICENSE](LICENSE)). El repositorio
incluye la fuente DTFlow, el logo y capturas de productos de Dynatrace, por lo que no debe publicarse fuera de la compañía.
El texto de la licencia es un borrador del equipo, pendiente de revisión por Legal.
