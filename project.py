"""
Legal Document Generator — Placeholder replacer for Word documents.

Opens a .docx file, detects placeholders of the form {{name}} in the
paragraphs, prompts for a value for each one, and saves a new document
while preserving the original formatting.

Scope:
- Only regular paragraphs are processed
- Tables, headers, and footers are left untouched
- Placeholders must have the form {{ variable_name }}
"""

import ctypes
import re
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception:
    pass

from docx import Document
from docxtpl import DocxTemplate

# Pattern to detect placeholders of the form {{name}} or {{ name }}
PLACEHOLDER_PATTERN = re.compile(r"\{\{\s*([A-Za-z0-9_]+)\s*\}\}")


def find_placeholders(text):
    """
    Return a sorted list of the unique placeholders found in a text.

    Example:
    >>> find_placeholders("Hi {{name}} from {{city}} and {{name}}")
    ['city', 'name']
    """
    matches = PLACEHOLDER_PATTERN.findall(text)
    return sorted(set(matches))


def collect_placeholders(paragraphs):
    """
    Return a sorted list of the unique placeholders found across a list of
    paragraphs.
    """
    found = set()
    for paragraph in paragraphs:
        found.update(find_placeholders(paragraph.text))
    return sorted(found)


def replace_placeholders(text, mapping):
    """
    Replace the placeholders in a text using the values from the dictionary.

    Placeholders that are not present in the dictionary are left unchanged.
    """
    def repl(match):
        key = match.group(1)
        # If the placeholder has no assigned value, leave it as is
        return mapping.get(key, match.group(0))

    return PLACEHOLDER_PATTERN.sub(repl, text)


def build_output_filename(input_filename):
    """
    Build the output filename by inserting '_filled' before the extension.
    """
    path = Path(input_filename)
    return str(path.with_name(f"{path.stem}_filled{path.suffix}"))


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Legal Document Generator")
        self.resizable(False, False)

        self._input_file = None
        self._entries: dict[str, tk.StringVar] = {}

        self._build_header()
        self._build_fields_frame()
        self._build_footer()

    # ------------------------------------------------------------------ layout

    def _build_header(self):
        frame = ttk.Frame(self, padding=10)
        frame.pack(fill="x")

        ttk.Label(frame, text="Template:").grid(row=0, column=0, sticky="w")

        self._file_label = ttk.Label(
            frame, text="(none)", foreground="gray", width=40
        )
        self._file_label.grid(row=0, column=1, padx=6, sticky="w")

        ttk.Button(frame, text="Open…", command=self._open_file).grid(
            row=0, column=2
        )

    def _build_fields_frame(self):
        self._fields_outer = ttk.LabelFrame(
            self, text="Document data", padding=10
        )
        self._fields_outer.pack(fill="both", expand=True, padx=10, pady=4)

        self._fields_inner = ttk.Frame(self._fields_outer)
        self._fields_inner.pack(fill="both", expand=True)

        self._placeholder_label = ttk.Label(
            self._fields_inner,
            text="Open a .docx file to see the fields.",
            foreground="gray",
        )
        self._placeholder_label.pack(pady=20)

    def _build_footer(self):
        frame = ttk.Frame(self, padding=10)
        frame.pack(fill="x")

        self._gen_btn = ttk.Button(
            frame,
            text="Generate document",
            command=self._on_generate,
            state="disabled",
        )
        self._gen_btn.pack(side="right")

    # -------------------------------------------------------------- file logic

    def _open_file(self):
        path = filedialog.askopenfilename(
            title="Select template",
            filetypes=[("Word documents", "*.docx")],
        )
        if not path:
            return

        try:
            document = Document(path)
        except Exception:
            messagebox.showerror("Error", "The .docx file could not be opened")
            return

        placeholders = collect_placeholders(document.paragraphs)
        if not placeholders:
            messagebox.showwarning(
                "No placeholders",
                "The document contains no placeholders of the form {{variable}}.",
            )
            return

        self._input_file = path
        self._file_label.configure(
            text=Path(path).name, foreground="black"
        )
        self._populate_fields(placeholders)
        self._gen_btn.configure(state="normal")

    def _populate_fields(self, placeholders: list[str]):
        # Clear previous fields
        for widget in self._fields_inner.winfo_children():
            widget.destroy()
        self._entries.clear()

        for i, name in enumerate(placeholders):
            ttk.Label(self._fields_inner, text=f"{name}:").grid(
                row=i, column=0, sticky="w", pady=3, padx=(0, 8)
            )
            var = tk.StringVar()
            ttk.Entry(self._fields_inner, textvariable=var, width=40).grid(
                row=i, column=1, sticky="ew", pady=3
            )
            self._entries[name] = var

        self._fields_inner.columnconfigure(1, weight=1)

        # Focus the first field
        first = self._fields_inner.winfo_children()[1]
        first.focus_set()

    # ----------------------------------------------------------- generate logic

    def _on_generate(self):
        mapping = {name: var.get() for name, var in self._entries.items()}

        # Summary for the confirmation dialog
        lines = "\n".join(f"  {k}: {v or '(empty)'}" for k, v in mapping.items())
        output_file = build_output_filename(self._input_file)
        message = (
            f"It will be saved as:\n  {Path(output_file).name}\n\n"
            f"With the following values:\n{lines}\n\n"
            "Confirm?"
        )

        if not messagebox.askyesno("Confirm save", message):
            return

        try:
            doc = DocxTemplate(self._input_file)
            doc.render(mapping)
            doc.save(output_file)
        except Exception as exc:
            messagebox.showerror("Error", f"The document could not be generated:\n{exc}")
            return

        messagebox.showinfo(
            "Done", f"Document saved:\n{Path(output_file).name}"
        )


def main():
    app = App()
    app.mainloop()


if __name__ == "__main__":
    main()
