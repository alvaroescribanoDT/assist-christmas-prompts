# PDF con enlaces

Cada PDF contiene: portada con el tenant (y el cliente, si se indica), cómo se usa en cuatro pasos,
requisitos (incluido activar el modo agéntico), un índice por áreas con enlaces internos, los 44 prompts como
botones «Abrir en Dynatrace», y los avisos finales. Al pulsar un botón se abre Assist en el tenant con la
pregunta ya escrita y ejecutada.

## Dos formas de generarlo

| | Desde la página («Descargar PDF») | Línea de comandos |
|---|---|---|
| Quién lo usa | El propio usuario, tras escribir su tenant | Quien reparte los PDF a los clientes |
| Cómo | Imprimir a PDF del navegador | Chromium con Playwright |
| Número de página | No | Sí («Página x de y») |
| Nombre del archivo | Lo propone el navegador: `Assist_Christmas_<Empresa>_<Tenant>` | Lo fija el script |
| Instalación | Ninguna | Playwright + Chromium |
| Varios clientes de golpe | No | Sí (`--tenants-file`) |

El contenido y el aspecto son los mismos: comparten plantilla de estilos.

### Desde la página

1. Escribe el Tenant ID (los botones están desactivados hasta que sea válido).
2. Opcional: escribe el nombre de tu empresa; aparece en la portada y en el nombre del archivo.
3. Pulsa **Descargar PDF con mis enlaces** (en la tarjeta del tenant o junto al buscador).
4. En el diálogo de impresión elige **Guardar como PDF** y activa **Gráficos de fondo**.

El PDF sale en el idioma que tenga seleccionado la página.

### Por línea de comandos

```bash
python -m assist_prompts pdf --tenant abc12345 --customer "Mi Cliente" --lang all
python -m assist_prompts pdf --tenants-file tenants.txt --lang es
```

Salida en `dist/pdf/` (se cambia con `--out`). Con `--keep-html` se conserva el HTML intermedio.

## Limitaciones conocidas

- **Imprimir desde el navegador depende del navegador.** Se ha comprobado con Chromium automatizado y en
  Chrome; no se ha probado a fondo en Safari y Firefox. Si «Gráficos de fondo» está desactivado, el fondo
  oscuro sale en blanco. El número de página no está disponible en esta vía.
- **Algunos visores de PDF o clientes de correo recortan las URL muy largas** de los botones. Antes de enviar
  un PDF a un cliente, genera uno con un tenant real y comprueba un enlace con un click.
- **El enlace requiere sesión.** Si el usuario no ha iniciado sesión en Dynatrace, se le pedirá y tendrá que
  volver a pulsar.
- **El PDF lleva el tenant dentro**: hay que generar uno por entorno.
