# Legal Document Generator

A desktop application for producing legal briefs and documents from Word
templates. You open a `.docx` template containing placeholders of the form
`{{ variable }}`, the program automatically detects every field, prompts you for
a value through a simple graphical interface, and saves a new document while
**preserving the original formatting** — fonts, bold, indentation, spacing, and
styles remain untouched.

It is intended to speed up the drafting of repetitive documents (service
notices, official letters, powers of attorney, contracts, template complaints)
where only a handful of data points change from one document to the next.

---

## Table of contents

- [Overview](#overview)
- [Quick start (standalone .exe)](#quick-start-standalone-exe)
- [Requirements](#requirements)
- [Installation (from source)](#installation-from-source)
- [Running the application](#running-the-application)
- [How to use it](#how-to-use-it)
- [Preparing a template](#preparing-a-template)
- [Placeholder rules](#placeholder-rules)
- [Scope and limitations](#scope-and-limitations)
- [Troubleshooting](#troubleshooting)
- [Building a standalone executable](#building-a-standalone-executable)
- [Development](#development)
- [Project structure](#project-structure)
- [Technologies](#technologies)
- [License](#license)

---

## Overview

The workflow has three steps:

1. **Author a template once.** In Word, write your document normally and mark
   the variable parts with `{{ placeholder }}` fields.
2. **Fill it in.** Open the template in the application; it detects the fields
   and shows an input box for each one.
3. **Generate.** The program writes a new `.docx` with your values substituted
   in, keeping the original layout intact. The template itself is never
   modified.

---

## Requirements

- **Python 3.10 or higher**
- **Windows** (the interface uses Tkinter, bundled with the standard Python
  installer; the app also sets DPI awareness for sharp text on high-resolution
  displays)
- The dependencies listed in [`requirements.txt`](requirements.txt)

---

## Installation (from source)

```bash
# 1. Clone or download this repository, then open a terminal in its folder.

# 2. (Recommended) Create and activate a virtual environment
python -m venv .venv
.venv\Scripts\activate

# 3. Install the dependencies
pip install -r requirements.txt
```

> The virtual environment keeps this project's dependencies isolated from the
> rest of your system. It is optional but recommended.

---

## Running the application

```bash
python project.py
```

A window titled **Legal Document Generator** opens.

---

## How to use it

1. Click **Open…** and select your `.docx` template.
2. The program scans the document and displays one input field per placeholder,
   labeled with the placeholder's name.
3. Type the value for each field.
4. Click **Generate document**.
5. A confirmation dialog shows the output filename and a summary of every value.
   Review it and confirm.
6. The new document is saved **in the same folder as the template**, with the
   `_filled` suffix added to the name.

   ```text
   contract.docx   →   contract_filled.docx
   ```

If a field is left empty, it is replaced with an empty string (the placeholder
is removed). Empty values are flagged as `(empty)` in the confirmation summary
so nothing is filled in by accident.

---

## Preparing a template

Write your document in Word exactly as you want it to look, and replace each
variable piece of text with a placeholder wrapped in double curly braces. For
example:

```text
Por la presente, YO, {{ nombre_cliente }}, DNI {{ dni }}, con domicilio en
{{ domicilio }}, vengo a presentar ante {{ juzgado }} el siguiente escrito...
```

When this template is opened, the application shows four fields:
`nombre_cliente`, `dni`, `domicilio`, and `juzgado`.

Tips:

- **Formatting is preserved.** If a placeholder is bold, the value you type in
  its place will be bold too. Style the placeholder in Word the way you want the
  final text to look.
- **Reuse the same placeholder freely.** A placeholder that appears several
  times (for instance a client's name repeated throughout the document) is asked
  for once and substituted everywhere.
- **Keep names consistent.** `{{ dni }}` and `{{ DNI }}` are treated as two
  different fields.

---

## Placeholder rules

- **Format:** `{{ variable_name }}`. Spaces immediately inside the braces are
  optional — `{{name}}` and `{{ name }}` are equivalent.
- **Allowed characters:** letters, digits, and the underscore (`_`). Use
  underscores instead of spaces, e.g. `{{ fecha_audiencia }}`.
- **Uniqueness:** each distinct name produces a single input field, regardless
  of how many times it appears in the document.

---

## Scope and limitations

- Only the **paragraphs** of the document body are processed.
- Placeholders inside **tables, headers, and footers** are **not** detected and
  will not appear as fields. If a template relies on them, move the variable
  text into a regular paragraph, or request that capability be added.
- Only the modern **`.docx`** format is supported (not the legacy `.doc`).

---

## Troubleshooting

| Symptom | Cause and fix |
| --- | --- |
| *"The .docx file could not be opened"* | The file is not a valid `.docx`, or it is open in Word. Close it in Word and try again. |
| *"The document contains no placeholders…"* | The template has no `{{ variable }}` fields, or they are inside tables/headers/footers (not supported). |
| A field you expected is missing | The placeholder is malformed (e.g. a single brace) or sits in a table/header/footer. Check the `{{ … }}` syntax. |
| *"The document could not be generated"* | Usually the output file is open in Word, or the folder is read-only. Close the previous output and retry. |

---

## Building a standalone executable

The Windows `.exe` distributed on the Releases page is produced with
[PyInstaller](https://pyinstaller.org/). To build it yourself:

```bash
pip install pyinstaller
build.bat
```

Or run the underlying command directly:

```bash
python -m PyInstaller --noconfirm --clean --onefile --windowed ^
    --name "LegalDocumentGenerator" ^
    --collect-data docx --collect-data docxtpl ^
    project.py
```

The result is a single self-contained file at
`dist\LegalDocumentGenerator.exe`. It bundles Python and all dependencies, so it
runs on machines without Python installed. The `build/` and `dist/` folders are
git-ignored.

---

## Development

Install the development dependencies and run the test suite:

```bash
pip install -r requirements.txt
pytest
```

The tests cover the placeholder detection and replacement logic
(`find_placeholders`, `collect_placeholders`, `replace_placeholders`, and
`build_output_filename`). The `find_placeholders` function also carries a
doctest, runnable with:

```bash
python -m doctest project.py -v
```

---

## Project structure

```text
generador_escritos_V04/
├── project.py          # Main application: placeholder logic + graphical interface
├── test_project.py     # Automated tests
├── requirements.txt    # Runtime and development dependencies
├── pyproject.toml      # Packaging metadata
├── CHANGELOG.md        # Version history
├── LICENSE             # MIT license
├── README.md           # This file
└── borrador.docx       # Sample template
```

---

## Technologies

- [python-docx](https://python-docx.readthedocs.io/) — reads the document and
  detects placeholders.
- [docxtpl](https://docxtpl.readthedocs.io/) — renders the template while
  preserving formatting.
- **Tkinter** — desktop graphical interface (Python standard library).

---

## License

Released under the [MIT License](LICENSE). © 2026 Joaquín Tomás Rana.
