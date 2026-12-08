"""Punto de entrada para ensamblar Aaron_Dahir_Lorenzana_Hernandez.docx."""

from __future__ import annotations

import sys
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parent
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from docx import Document

from content_body import build_body
from content_front import build_front_matter
from styles import configure_document_defaults, configure_styles, setup_section1


def main() -> Path:
    reporte_dir = SRC_DIR.parent
    project_root = reporte_dir.parent
    assets_dir = reporte_dir / "assets"
    output_docx = project_root / "Aaron_Dahir_Lorenzana_Hernandez.docx"

    doc = Document()
    configure_document_defaults(doc)
    configure_styles(doc)
    setup_section1(doc.sections[0])

    build_front_matter(doc, assets_dir)
    build_body(doc, assets_dir)

    doc.save(str(output_docx))
    print(f"Generated DOCX: {output_docx}")
    return output_docx


if __name__ == "__main__":
    main()
