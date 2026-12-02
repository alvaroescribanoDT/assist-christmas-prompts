# Usage guide

What a person who receives the page or the PDF sees and does. The screenshots use the example tenant
`abc12345`, and the page is shown in Spanish, its default language (English and Portuguese are one click away).

## 1. Type the Tenant ID

![Top of the page](img/pagina-arriba.png)

In the **Tu Tenant ID** (Your Tenant ID) card, type the first part of the environment URL (`abc12345` if the URL
is `abc12345.apps.dynatrace.com`). A full URL can also be pasted. Below it, the host the links will open is
shown. The same field is also in the top bar, in small.

Optionally, type the **company name**: it appears in the PDF and in the file name.

The **Ver los prompts de Navidad** (See the Christmas prompts) button scrolls down to the list. The Tenant ID
is only stored in the browser of whoever types it.

## 2. How to use it and requirements

![How to use it and requirements](img/pagina-medio.png)

Four steps: type the tenant, pick a prompt, let Assist open and work, and keep the conversation going until the
environment is validated and improved.

Before launching a prompt, check that **Assist is in agentic mode** (the screenshot highlights the switch),
that the user has read permissions, and that the data sources the prompt needs are turned on. If a module is
missing, Assist says so clearly and does not make up the answer.

## 3. Pick a prompt

![Prompt list](img/pagina-prompts.png)

- By default **all** prompts are shown, grouped by area with the Christmas ones first.
- The search box (shortcut `/`) filters by title, text, tags and area.
- The tabs show a single area.
- **Abrir en Dynatrace** (Open in Dynatrace) opens Assist in the tenant with the question already written and
  running. If there is no active session, Dynatrace will ask for it and you will have to click again.
- **Copiar prompt** (Copy prompt) copies the text in case you prefer to paste it by hand.

## 4. Download the PDF

The **Descargar PDF** (Download PDF) button (in the tenant card and next to the search box) generates a
document with all the prompts as buttons, already personalised for the tenant. In the print dialog choose
**Save as PDF** and turn on **Background graphics**. More details in [PDF.md](PDF.md).

From the command line you get the same document, with page numbers and one file per customer
(`python -m assist_prompts pdf --tenant abc12345 --customer "My Company"`).

### Cover

![PDF cover](img/pdf-portada.png)

The cover shows the environment (and the company, if given) the links are prepared for.

### How to use it, requirements and index

![Second page of the PDF](img/pdf-como-se-usa.png)

Step 1 explains that the links are already prepared for the tenant. The index by area has internal links to each
section.

### Prompts

![Prompts in the PDF](img/pdf-prompts.png)

Each prompt is a row with its title and the **Abrir en Dynatrace** button. Every section starts and ends on the
same page.
