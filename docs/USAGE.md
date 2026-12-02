# Guía de uso

Qué ve y qué hace una persona que recibe la página o el PDF. Las capturas usan el tenant de ejemplo
`abc12345`.

## 1. Escribir el Tenant ID

![Parte superior de la página](img/pagina-arriba.png)

En la tarjeta **Tu Tenant ID** se escribe la parte inicial de la URL del entorno (`abc12345` si la URL es
`abc12345.apps.dynatrace.com`). También se puede pegar la URL completa. Debajo aparece el host al que se
abrirán los enlaces. El mismo campo está, en pequeño, en la barra superior.

Opcionalmente se escribe el **nombre de la empresa**: aparece en el PDF y en el nombre del archivo.

El botón **Ver los prompts de Navidad** baja a la lista. El Tenant ID solo se guarda en el navegador de quien lo
escribe.

## 2. Cómo se usa y requisitos

![Cómo se usa y requisitos](img/pagina-medio.png)

Cuatro pasos: escribir el tenant, elegir un prompt, dejar que Assist se abra y trabaje, y continuar la
conversación hasta validar y mejorar el entorno.

Antes de lanzar un prompt hay que comprobar que **Assist está en modo agéntico** (la captura marca el
interruptor), que el usuario tiene permisos de lectura y que las fuentes de datos que necesita el prompt están
activadas. Si falta algún módulo, Assist lo dice con claridad y no inventa la respuesta.

## 3. Elegir un prompt

![Lista de prompts](img/pagina-prompts.png)

- Por defecto se ven **todos**, agrupados por área y con los de Navidad primero.
- El buscador (atajo `/`) filtra por título, texto, etiquetas y área.
- Las pestañas muestran una sola área.
- **Abrir en Dynatrace** abre Assist en el tenant con la pregunta ya escrita y ejecutada.
  Si no hay sesión iniciada, Dynatrace la pedirá y habrá que volver a pulsar.
- **Copiar prompt** copia el texto por si se prefiere pegarlo a mano.

## 4. Descargar el PDF

El botón **Descargar PDF** (en la tarjeta del tenant y junto al buscador) genera un documento con todos los
prompts como botones, ya personalizados para el tenant. En el diálogo de impresión hay que elegir
**Guardar como PDF** y activar **Gráficos de fondo**. Más detalles en [PDF.md](PDF.md).

Con la línea de comandos se obtiene el mismo documento, con número de página y un archivo por cliente
(`python -m assist_prompts pdf --tenant abc12345 --customer "Mi empresa"`).

### Portada

![Portada del PDF](img/pdf-portada.png)

La portada muestra el entorno (y la empresa, si se indicó) para el que están preparados los enlaces.

### Cómo se usa, requisitos e índice

![Segunda página del PDF](img/pdf-como-se-usa.png)

El paso 1 explica que los enlaces ya están preparados para el tenant. El índice por áreas lleva enlaces
internos a cada sección.

### Prompts

![Prompts en el PDF](img/pdf-prompts.png)

Cada prompt es una fila con su título y el botón **Abrir en Dynatrace**. Cada sección empieza y termina en la
misma página.
