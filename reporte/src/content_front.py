"""Portada e índices dinámicos (Índice de páginas, Índice de tablas e Índice de figuras)."""

from __future__ import annotations

from pathlib import Path

from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt

from styles import FONT_MAIN, _set_run_font, add_body_section, add_field


def _add_cover_line(
    doc,
    text: str,
    size_pt: float,
    bold: bool = True,
    space_after_pt: float = 8.0,
    line_spacing: float = 1.15,
):
    p = doc.add_paragraph(style="Normal")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after_pt)
    p.paragraph_format.line_spacing = line_spacing
    r = p.add_run(text)
    _set_run_font(r, FONT_MAIN, size_pt=size_pt, bold=bold)
    return p


def _add_metadata_line(doc, label: str, value: str, space_after_pt: float = 8.0):
    p = doc.add_paragraph(style="Normal")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after_pt)
    p.paragraph_format.line_spacing = 1.15
    r_lbl = p.add_run(f"{label} ")
    _set_run_font(r_lbl, FONT_MAIN, size_pt=11.5, bold=True)
    r_val = p.add_run(value)
    _set_run_font(r_val, FONT_MAIN, size_pt=11.5, bold=False)
    return p


def build_front_matter(doc, assets_dir: Path) -> None:
    """Construye Portada (p. 1), Índice de páginas (p. 2), Índice de tablas y figuras (p. 3)."""
    logo_path = assets_dir / "upp_logo.png"

    # Página 1: Portada oficial UPP
    p_logo = doc.add_paragraph(style="Normal")
    p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_logo.paragraph_format.space_before = Pt(0)
    p_logo.paragraph_format.space_after = Pt(14)
    p_logo.paragraph_format.line_spacing = 1.0
    p_logo.add_run().add_picture(str(logo_path), width=Inches(1.55))

    _add_cover_line(
        doc,
        "UNIVERSIDAD POLITÉCNICA DE PACHUCA",
        size_pt=14.0,
        bold=True,
        space_after_pt=6.0,
    )
    _add_cover_line(
        doc,
        "Ing. en Tecnologías De La Información Y La Innovación Digital",
        size_pt=11.5,
        bold=True,
        space_after_pt=18.0,
    )
    _add_cover_line(
        doc,
        "REPORTE DE PRÁCTICA — PRÁCTICA OCHO",
        size_pt=13.0,
        bold=True,
        space_after_pt=14.0,
    )
    _add_cover_line(
        doc,
        "Barra de Navegación Inferior con Jetpack Compose: arquitectura declarativa con Scaffold, NavigationBar, insignias reactivas (BadgedBox) y flujo unidireccional de estado",
        size_pt=12.5,
        bold=True,
        space_after_pt=24.0,
        line_spacing=1.35,
    )

    _add_metadata_line(doc, "Asignatura:", "Desarrollo de aplicaciones móviles", space_after_pt=8.0)
    _add_metadata_line(doc, "Alumno:", "Lorenzana Hernández Aarón Dahir", space_after_pt=8.0)
    _add_metadata_line(doc, "Matrícula:", "2531126341", space_after_pt=8.0)
    _add_metadata_line(doc, "Grupo:", "TIID 4-02", space_after_pt=8.0)
    _add_metadata_line(doc, "Profesor(a):", "MIGUEL ANGEL MONTOYA CERRO", space_after_pt=24.0)

    _add_cover_line(
        doc,
        "Pachuca de Soto, Hidalgo, México, 07/12/2026",
        size_pt=11.5,
        bold=False,
        space_after_pt=0.0,
    )

    # Página 2: Índice de páginas (Tabla de contenido)
    doc.add_page_break()
    p_toc_title = doc.add_paragraph(style="IndexTitle")
    r_toc = p_toc_title.add_run("Índice de páginas")
    _set_run_font(r_toc, FONT_MAIN, size_pt=14.0, bold=True)

    p_toc_field = doc.add_paragraph(style="Normal")
    p_toc_field.paragraph_format.space_before = Pt(0)
    p_toc_field.paragraph_format.space_after = Pt(0)
    add_field(
        p_toc_field,
        'TOC \\o "1-2" \\h \\z \\u',
        placeholder="Actualizar índice de páginas en Microsoft Word...",
        font_name=FONT_MAIN,
        size_pt=11.0,
        bold=False,
    )

    # Página 3: Índice de tablas e Índice de figuras
    doc.add_page_break()
    p_tbl_title = doc.add_paragraph(style="IndexTitle")
    r_tbl = p_tbl_title.add_run("Índice de tablas")
    _set_run_font(r_tbl, FONT_MAIN, size_pt=14.0, bold=True)

    p_tbl_field = doc.add_paragraph(style="Normal")
    p_tbl_field.paragraph_format.space_before = Pt(0)
    p_tbl_field.paragraph_format.space_after = Pt(18)
    add_field(
        p_tbl_field,
        'TOC \\h \\z \\c "Tabla"',
        placeholder="Actualizar índice de tablas en Microsoft Word...",
        font_name=FONT_MAIN,
        size_pt=11.0,
        bold=False,
    )

    p_fig_title = doc.add_paragraph(style="IndexTitle")
    p_fig_title.paragraph_format.space_before = Pt(14)
    r_fig = p_fig_title.add_run("Índice de figuras")
    _set_run_font(r_fig, FONT_MAIN, size_pt=14.0, bold=True)

    p_fig_field = doc.add_paragraph(style="Normal")
    p_fig_field.paragraph_format.space_before = Pt(0)
    p_fig_field.paragraph_format.space_after = Pt(0)
    add_field(
        p_fig_field,
        'TOC \\h \\z \\c "Figura"',
        placeholder="Actualizar índice de figuras en Microsoft Word...",
        font_name=FONT_MAIN,
        size_pt=11.0,
        bold=False,
    )

    # Transición directa a la Sección 2 numerada (página 1)
    add_body_section(doc)
