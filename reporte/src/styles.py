"""OOXML styling, field builders, section layout, and content helpers."""

from __future__ import annotations

from pathlib import Path
from typing import Sequence

from docx.enum.section import WD_SECTION
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Inches, Pt, RGBColor
from docx.text.paragraph import Paragraph

PAGE_WIDTH = Inches(8.5)
PAGE_HEIGHT = Inches(11.0)
MARGIN = Inches(1.0)
CONTENT_WIDTH_DXA = 9360  # 6.5 in * 1440 dxa/in

FONT_MAIN = "Arial"
FONT_MONO = "Consolas"
COLOR_BLACK = RGBColor(0x00, 0x00, 0x00)

_SPAN_TAGS = {"bold", "italic", "code", "bold_code", "bold_italic"}


def _set_rfonts(rPr: OxmlElement, font_name: str) -> None:
    for old in rPr.findall(qn("w:rFonts")):
        rPr.remove(old)
    rfonts = OxmlElement("w:rFonts")
    rfonts.set(qn("w:ascii"), font_name)
    rfonts.set(qn("w:hAnsi"), font_name)
    rfonts.set(qn("w:cs"), font_name)
    rfonts.set(qn("w:eastAsia"), font_name)
    rPr.insert(0, rfonts)


def _set_run_font(run, font_name: str, size_pt: float | None = None,
                  bold: bool | None = None, italic: bool | None = None,
                  color: RGBColor | None = COLOR_BLACK) -> None:
    run.font.name = font_name
    if size_pt is not None:
        run.font.size = Pt(size_pt)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic
    if color is not None:
        run.font.color.rgb = color
    rPr = run._r.get_or_add_rPr()
    _set_rfonts(rPr, font_name)
    # Remove any themeColor attributes if inherited
    for col in rPr.findall(qn("w:color")):
        for attr in ("w:themeColor", "w:themeTint", "w:themeShade"):
            if qn(attr) in col.attrib:
                del col.attrib[qn(attr)]


def _strip_style_theme_overrides(style_obj) -> None:
    el = style_obj.element
    rPr = el.find(qn("w:rPr"))
    if rPr is not None:
        for tag in ("w:rFonts", "w:color"):
            for child in rPr.findall(qn(tag)):
                rPr.remove(child)


def _set_outline_level(style_obj, level: int) -> None:
    el = style_obj.element
    pPr = el.find(qn("w:pPr"))
    if pPr is None:
        pPr = OxmlElement("w:pPr")
        el.append(pPr)
    for old in pPr.findall(qn("w:outlineLvl")):
        pPr.remove(old)
    outline = OxmlElement("w:outlineLvl")
    outline.set(qn("w:val"), str(level))
    pPr.append(outline)


def configure_document_defaults(doc) -> None:
    """Reset w:docDefaults and settings.xml to Arial, #000000, es-MX, zero spacing."""
    styles_el = doc.styles.element
    doc_defaults = styles_el.find(qn("w:docDefaults"))
    if doc_defaults is None:
        doc_defaults = OxmlElement("w:docDefaults")
        styles_el.insert(0, doc_defaults)

    # rPrDefault
    rpr_default = doc_defaults.find(qn("w:rPrDefault"))
    if rpr_default is None:
        rpr_default = OxmlElement("w:rPrDefault")
        doc_defaults.insert(0, rpr_default)
    old_rpr = rpr_default.find(qn("w:rPr"))
    if old_rpr is not None:
        rpr_default.remove(old_rpr)
    new_rpr = parse_xml(
        f'<w:rPr {nsdecls("w")}>'
        f'  <w:rFonts w:ascii="{FONT_MAIN}" w:hAnsi="{FONT_MAIN}" '
        f'            w:cs="{FONT_MAIN}" w:eastAsia="{FONT_MAIN}"/>'
        f'  <w:color w:val="000000"/>'
        f'  <w:sz w:val="22"/>'
        f'  <w:szCs w:val="22"/>'
        f'  <w:lang w:val="es-MX" w:eastAsia="es-MX" w:bidi="ar-SA"/>'
        f'</w:rPr>'
    )
    rpr_default.append(new_rpr)

    # pPrDefault
    ppr_default = doc_defaults.find(qn("w:pPrDefault"))
    if ppr_default is None:
        ppr_default = OxmlElement("w:pPrDefault")
        doc_defaults.append(ppr_default)
    old_ppr = ppr_default.find(qn("w:pPr"))
    if old_ppr is not None:
        ppr_default.remove(old_ppr)
    new_ppr = parse_xml(
        f'<w:pPr {nsdecls("w")}>'
        f'  <w:spacing w:before="0" w:after="0" w:line="240" w:lineRule="auto"/>'
        f'</w:pPr>'
    )
    ppr_default.append(new_ppr)

    # settings.xml: themeFontLang="es-MX" and w:updateFields w:val="true"
    settings_el = doc.settings.element
    theme_lang = settings_el.find(qn("w:themeFontLang"))
    if theme_lang is None:
        theme_lang = OxmlElement("w:themeFontLang")
        settings_el.append(theme_lang)
    theme_lang.set(qn("w:val"), "es-MX")
    theme_lang.set(qn("w:eastAsia"), "es-MX")

    update_fields = settings_el.find(qn("w:updateFields"))
    if update_fields is None:
        update_fields = OxmlElement("w:updateFields")
        update_fields.set(qn("w:val"), "true")
        # Insert after defaultTabStop/proofState if present, else append
        anchor = settings_el.find(qn("w:defaultTabStop"))
        if anchor is not None:
            anchor.addnext(update_fields)
        else:
            settings_el.append(update_fields)
    else:
        update_fields.set(qn("w:val"), "true")


def _inject_native_style(styles_el: OxmlElement, style_id: str, xml_str: str) -> None:
    for existing in styles_el.findall(qn("w:style")):
        if existing.get(qn("w:styleId")) == style_id:
            styles_el.remove(existing)
    styles_el.append(parse_xml(xml_str))


def configure_styles(doc) -> None:
    """Configure built-in, custom, and direct-XML Word styles."""
    from docx.enum.style import WD_STYLE_TYPE

    styles = doc.styles

    # 1. Normal
    normal = styles["Normal"]
    _strip_style_theme_overrides(normal)
    normal.font.name = FONT_MAIN
    normal.font.size = Pt(11)
    normal.font.color.rgb = COLOR_BLACK
    _set_rfonts(normal.element.get_or_add_rPr(), FONT_MAIN)
    normal.paragraph_format.line_spacing = 1.0
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.space_after = Pt(0)

    # 2. Body Text (styleId="BodyText")
    body = styles["Body Text"]
    _strip_style_theme_overrides(body)
    body.font.name = FONT_MAIN
    body.font.size = Pt(11)
    body.font.color.rgb = COLOR_BLACK
    _set_rfonts(body.element.get_or_add_rPr(), FONT_MAIN)
    body.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    body.paragraph_format.line_spacing = 2.0
    body.paragraph_format.first_line_indent = Inches(0.5)
    body.paragraph_format.space_before = Pt(0)
    body.paragraph_format.space_after = Pt(0)

    # 3. Heading 1
    h1 = styles["Heading 1"]
    _strip_style_theme_overrides(h1)
    h1.font.name = FONT_MAIN
    h1.font.size = Pt(14)
    h1.font.bold = True
    h1.font.color.rgb = COLOR_BLACK
    _set_rfonts(h1.element.get_or_add_rPr(), FONT_MAIN)
    h1.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    h1.paragraph_format.line_spacing = 1.15
    h1.paragraph_format.space_before = Pt(0)
    h1.paragraph_format.space_after = Pt(10)
    h1.paragraph_format.page_break_before = True
    h1.paragraph_format.keep_with_next = True
    h1.paragraph_format.keep_together = True
    _set_outline_level(h1, 0)
    if "Heading 1 Char" in styles:
        h1c = styles["Heading 1 Char"]
        _strip_style_theme_overrides(h1c)
        h1c.font.name = FONT_MAIN
        h1c.font.size = Pt(14)
        h1c.font.bold = True
        h1c.font.color.rgb = COLOR_BLACK
        _set_rfonts(h1c.element.get_or_add_rPr(), FONT_MAIN)

    # 4. Heading 2
    h2 = styles["Heading 2"]
    _strip_style_theme_overrides(h2)
    h2.font.name = FONT_MAIN
    h2.font.size = Pt(12.5)
    h2.font.bold = True
    h2.font.color.rgb = COLOR_BLACK
    _set_rfonts(h2.element.get_or_add_rPr(), FONT_MAIN)
    h2.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    h2.paragraph_format.line_spacing = 1.15
    h2.paragraph_format.space_before = Pt(12)
    h2.paragraph_format.space_after = Pt(6)
    h2.paragraph_format.keep_with_next = True
    h2.paragraph_format.keep_together = True
    _set_outline_level(h2, 1)
    if "Heading 2 Char" in styles:
        h2c = styles["Heading 2 Char"]
        _strip_style_theme_overrides(h2c)
        h2c.font.name = FONT_MAIN
        h2c.font.size = Pt(12.5)
        h2c.font.bold = True
        h2c.font.color.rgb = COLOR_BLACK
        _set_rfonts(h2c.element.get_or_add_rPr(), FONT_MAIN)

    # 5. IndexTitle (excluded from TOC via outlineLvl=9)
    idx_title = (
        styles["IndexTitle"]
        if "IndexTitle" in styles
        else styles.add_style("IndexTitle", WD_STYLE_TYPE.PARAGRAPH)
    )
    idx_title.base_style = normal
    idx_title.font.name = FONT_MAIN
    idx_title.font.size = Pt(14)
    idx_title.font.bold = True
    idx_title.font.color.rgb = COLOR_BLACK
    _set_rfonts(idx_title.element.get_or_add_rPr(), FONT_MAIN)
    idx_title.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    idx_title.paragraph_format.line_spacing = 1.15
    idx_title.paragraph_format.space_before = Pt(0)
    idx_title.paragraph_format.space_after = Pt(18)
    idx_title.paragraph_format.keep_with_next = True
    _set_outline_level(idx_title, 9)

    # 6. Caption
    cap = styles["Caption"]
    _strip_style_theme_overrides(cap)
    cap.font.name = FONT_MAIN
    cap.font.size = Pt(10.5)
    cap.font.bold = False
    cap.font.italic = False
    cap.font.color.rgb = COLOR_BLACK
    _set_rfonts(cap.element.get_or_add_rPr(), FONT_MAIN)
    cap.paragraph_format.line_spacing = 1.15
    cap.paragraph_format.space_before = Pt(4)
    cap.paragraph_format.space_after = Pt(8)

    # 7. APA_Reference (10.5pt, 1.5 line spacing, 0.5 in hanging indent, 2pt after)
    apa = (
        styles["APA_Reference"]
        if "APA_Reference" in styles
        else styles.add_style("APA_Reference", WD_STYLE_TYPE.PARAGRAPH)
    )
    apa.base_style = normal
    apa.font.name = FONT_MAIN
    apa.font.size = Pt(10.5)
    apa.font.bold = False
    apa.font.color.rgb = COLOR_BLACK
    _set_rfonts(apa.element.get_or_add_rPr(), FONT_MAIN)
    apa.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    apa.paragraph_format.line_spacing = 1.5
    apa.paragraph_format.left_indent = Inches(0.5)
    apa.paragraph_format.first_line_indent = Inches(-0.5)
    apa.paragraph_format.space_before = Pt(0)
    apa.paragraph_format.space_after = Pt(2)

    # 7b. ListingCaption (Arial 10pt bold, keep_with_next, tagged as listing style)
    lst_cap = (
        styles["ListingCaption"]
        if "ListingCaption" in styles
        else styles.add_style("ListingCaption", WD_STYLE_TYPE.PARAGRAPH)
    )
    lst_cap.base_style = normal
    lst_cap.font.name = FONT_MAIN
    lst_cap.font.size = Pt(10.0)
    lst_cap.font.bold = True
    lst_cap.font.color.rgb = COLOR_BLACK
    _set_rfonts(lst_cap.element.get_or_add_rPr(), FONT_MAIN)
    lst_cap.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    lst_cap.paragraph_format.line_spacing = 1.15
    lst_cap.paragraph_format.space_before = Pt(6)
    lst_cap.paragraph_format.space_after = Pt(2)
    lst_cap.paragraph_format.left_indent = Inches(0)
    lst_cap.paragraph_format.first_line_indent = Inches(0)
    lst_cap.paragraph_format.keep_with_next = True

    # 8. Direct XML injection for native Word TOC / TOF / Hyperlink styles (no customStyle)
    styles_el = styles.element
    _inject_native_style(
        styles_el,
        "TOC1",
        f'<w:style {nsdecls("w")} w:type="paragraph" w:styleId="TOC1">'
        f'  <w:name w:val="toc 1"/>'
        f'  <w:basedOn w:val="Normal"/>'
        f'  <w:uiPriority w:val="39"/>'
        f'  <w:unhideWhenUsed/>'
        f'  <w:pPr>'
        f'    <w:spacing w:before="60" w:after="60" w:line="300" w:lineRule="auto"/>'
        f'    <w:ind w:left="0"/>'
        f'    <w:tabs><w:tab w:val="right" w:leader="dot" w:pos="{CONTENT_WIDTH_DXA}"/></w:tabs>'
        f'  </w:pPr>'
        f'  <w:rPr>'
        f'    <w:rFonts w:ascii="{FONT_MAIN}" w:hAnsi="{FONT_MAIN}" w:cs="{FONT_MAIN}" w:eastAsia="{FONT_MAIN}"/>'
        f'    <w:b/><w:bCs/>'
        f'    <w:color w:val="000000"/>'
        f'    <w:sz w:val="22"/><w:szCs w:val="22"/>'
        f'    <w:u w:val="none"/>'
        f'  </w:rPr>'
        f'</w:style>',
    )
    _inject_native_style(
        styles_el,
        "TOC2",
        f'<w:style {nsdecls("w")} w:type="paragraph" w:styleId="TOC2">'
        f'  <w:name w:val="toc 2"/>'
        f'  <w:basedOn w:val="Normal"/>'
        f'  <w:uiPriority w:val="39"/>'
        f'  <w:unhideWhenUsed/>'
        f'  <w:pPr>'
        f'    <w:spacing w:before="40" w:after="40" w:line="288" w:lineRule="auto"/>'
        f'    <w:ind w:left="360"/>'
        f'    <w:tabs><w:tab w:val="right" w:leader="dot" w:pos="{CONTENT_WIDTH_DXA}"/></w:tabs>'
        f'  </w:pPr>'
        f'  <w:rPr>'
        f'    <w:rFonts w:ascii="{FONT_MAIN}" w:hAnsi="{FONT_MAIN}" w:cs="{FONT_MAIN}" w:eastAsia="{FONT_MAIN}"/>'
        f'    <w:b w:val="0"/><w:bCs w:val="0"/>'
        f'    <w:color w:val="000000"/>'
        f'    <w:sz w:val="22"/><w:szCs w:val="22"/>'
        f'    <w:u w:val="none"/>'
        f'  </w:rPr>'
        f'</w:style>',
    )
    _inject_native_style(
        styles_el,
        "TableofFigures",
        f'<w:style {nsdecls("w")} w:type="paragraph" w:styleId="TableofFigures">'
        f'  <w:name w:val="table of figures"/>'
        f'  <w:basedOn w:val="Normal"/>'
        f'  <w:uiPriority w:val="35"/>'
        f'  <w:unhideWhenUsed/>'
        f'  <w:pPr>'
        f'    <w:spacing w:before="60" w:after="60" w:line="300" w:lineRule="auto"/>'
        f'    <w:ind w:left="0"/>'
        f'    <w:tabs><w:tab w:val="right" w:leader="dot" w:pos="{CONTENT_WIDTH_DXA}"/></w:tabs>'
        f'  </w:pPr>'
        f'  <w:rPr>'
        f'    <w:rFonts w:ascii="{FONT_MAIN}" w:hAnsi="{FONT_MAIN}" w:cs="{FONT_MAIN}" w:eastAsia="{FONT_MAIN}"/>'
        f'    <w:b w:val="0"/><w:bCs w:val="0"/>'
        f'    <w:color w:val="000000"/>'
        f'    <w:sz w:val="22"/><w:szCs w:val="22"/>'
        f'    <w:u w:val="none"/>'
        f'  </w:rPr>'
        f'</w:style>',
    )
    _inject_native_style(
        styles_el,
        "Hyperlink",
        f'<w:style {nsdecls("w")} w:type="character" w:styleId="Hyperlink">'
        f'  <w:name w:val="Hyperlink"/>'
        f'  <w:basedOn w:val="DefaultParagraphFont"/>'
        f'  <w:rPr>'
        f'    <w:rFonts w:ascii="{FONT_MAIN}" w:hAnsi="{FONT_MAIN}" w:cs="{FONT_MAIN}" w:eastAsia="{FONT_MAIN}"/>'
        f'    <w:color w:val="000000"/>'
        f'    <w:u w:val="none"/>'
        f'  </w:rPr>'
        f'</w:style>',
    )


def add_field(
    paragraph: Paragraph,
    instr: str,
    placeholder: str = "",
    font_name: str = FONT_MAIN,
    size_pt: float = 11.0,
    bold: bool = False,
) -> None:
    """Append a canonical 5-run Word complex field to paragraph."""
    r_begin = paragraph.add_run()
    _set_run_font(r_begin, font_name, size_pt=size_pt, bold=bold)
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    fld_begin.set(qn("w:dirty"), "true")
    r_begin._r.append(fld_begin)

    r_instr = paragraph.add_run()
    _set_run_font(r_instr, font_name, size_pt=size_pt, bold=bold)
    instr_el = OxmlElement("w:instrText")
    instr_el.set(qn("xml:space"), "preserve")
    instr_el.text = f" {instr} "
    r_instr._r.append(instr_el)

    r_sep = paragraph.add_run()
    _set_run_font(r_sep, font_name, size_pt=size_pt, bold=bold)
    fld_sep = OxmlElement("w:fldChar")
    fld_sep.set(qn("w:fldCharType"), "separate")
    r_sep._r.append(fld_sep)

    r_val = paragraph.add_run(placeholder)
    _set_run_font(r_val, font_name, size_pt=size_pt, bold=bold)

    r_end = paragraph.add_run()
    _set_run_font(r_end, font_name, size_pt=size_pt, bold=bold)
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    r_end._r.append(fld_end)


def _apply_section_geometry(section) -> None:
    section.page_width = PAGE_WIDTH
    section.page_height = PAGE_HEIGHT
    section.top_margin = MARGIN
    section.bottom_margin = MARGIN
    section.left_margin = MARGIN
    section.right_margin = MARGIN
    section.header_distance = Inches(0.5)
    section.footer_distance = Inches(0.5)


def setup_section1(section) -> None:
    """Configure Section 1 (Cover + Indexes) with unnumbered empty header/footer."""
    _apply_section_geometry(section)
    hdr = section.header.paragraphs[0]
    hdr.text = ""
    ftr = section.footer.paragraphs[0]
    ftr.text = ""


def add_body_section(doc):
    """Add Section 2 (Body) on a new page, reset page numbering to 1, top-right PAGE header."""
    sec2 = doc.add_section(WD_SECTION.NEW_PAGE)
    _apply_section_geometry(sec2)
    sec2.header.is_linked_to_previous = False
    sec2.footer.is_linked_to_previous = False

    sect_pr = sec2._sectPr
    for old_pg in sect_pr.findall(qn("w:pgNumType")):
        sect_pr.remove(old_pg)
    pg_num = OxmlElement("w:pgNumType")
    pg_num.set(qn("w:fmt"), "decimal")
    pg_num.set(qn("w:start"), "1")
    cols_el = sect_pr.find(qn("w:cols"))
    if cols_el is not None:
        cols_el.addprevious(pg_num)
    else:
        sect_pr.append(pg_num)

    hdr_p = sec2.header.paragraphs[0]
    hdr_p.text = ""
    hdr_p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hdr_p.paragraph_format.space_before = Pt(0)
    hdr_p.paragraph_format.space_after = Pt(0)
    hdr_p.paragraph_format.line_spacing = 1.0
    add_field(hdr_p, "PAGE", placeholder="1", font_name=FONT_MAIN, size_pt=10.5, bold=False)

    ftr_p = sec2.footer.paragraphs[0]
    ftr_p.text = ""
    return sec2


def _append_runs(paragraph: Paragraph, parts, base_pt: float = 11.0, base_bold: bool = False) -> None:
    if isinstance(parts, str):
        items = [parts]
    elif (
        isinstance(parts, tuple)
        and len(parts) == 2
        and (str(parts[0]) in _SPAN_TAGS or str(parts[1]) in _SPAN_TAGS)
    ):
        items = [parts]
    else:
        items = list(parts)

    code_pt = 10.0 if base_pt >= 11.0 else max(8.5, base_pt - 0.5)

    for item in items:
        if isinstance(item, str):
            run = paragraph.add_run(item)
            _set_run_font(run, FONT_MAIN, size_pt=base_pt, bold=base_bold, italic=False)
            continue

        if not isinstance(item, (tuple, list)) or len(item) != 2:
            run = paragraph.add_run(str(item))
            _set_run_font(run, FONT_MAIN, size_pt=base_pt, bold=base_bold, italic=False)
            continue

        first, second = str(item[0]), str(item[1])
        if first in _SPAN_TAGS:
            tag, text = first, second
        elif second in _SPAN_TAGS:
            text, tag = first, second
        else:
            tag, text = first, second

        run = paragraph.add_run(text)
        if tag == "bold":
            _set_run_font(run, FONT_MAIN, size_pt=base_pt, bold=True, italic=False)
        elif tag == "italic":
            _set_run_font(run, FONT_MAIN, size_pt=base_pt, bold=base_bold, italic=True)
        elif tag == "bold_italic":
            _set_run_font(run, FONT_MAIN, size_pt=base_pt, bold=True, italic=True)
        elif tag == "code":
            _set_run_font(run, FONT_MONO, size_pt=code_pt, bold=base_bold, italic=False)
        elif tag == "bold_code":
            _set_run_font(run, FONT_MONO, size_pt=code_pt, bold=True, italic=False)
        else:
            _set_run_font(run, FONT_MAIN, size_pt=base_pt, bold=base_bold, italic=False)


def _first_part_text(parts) -> str:
    if isinstance(parts, str):
        return parts
    if not parts:
        return ""
    first = parts[0]
    if isinstance(first, str):
        return first
    if isinstance(first, (tuple, list)) and len(first) == 2:
        return str(first[1]) if str(first[0]) in _SPAN_TAGS else str(first[0])
    return str(first)


def add_h1(doc, text: str, page_break: bool = True) -> Paragraph:
    """Add a Heading 1 paragraph (Arial Bold 14pt, optional page break)."""
    p = doc.add_paragraph(style="Heading 1")
    p.paragraph_format.page_break_before = page_break
    r = p.add_run(text)
    _set_run_font(r, FONT_MAIN, size_pt=14.0, bold=True)
    return p


def add_h2(doc, text: str) -> Paragraph:
    """Add a Heading 2 paragraph (Arial Bold 12.5pt)."""
    p = doc.add_paragraph(style="Heading 2")
    r = p.add_run(text)
    _set_run_font(r, FONT_MAIN, size_pt=12.5, bold=True)
    return p


def add_body_para(doc, parts) -> Paragraph:
    """Add a justified double-spaced Body Text paragraph with 0.5 in first-line indent."""
    p = doc.add_paragraph(style="Body Text")
    _append_runs(p, parts, base_pt=11.0, base_bold=False)
    return p


def add_runin_para(doc, lead_in: str, parts) -> Paragraph:
    """Add a Body Text paragraph starting with a bold run-in lead-in (excluded from TOC)."""
    p = doc.add_paragraph(style="Body Text")
    if lead_in:
        first_txt = _first_part_text(parts)
        prefix = lead_in
        if first_txt and not prefix.endswith((" ", "\t", "\n")) and not first_txt.startswith((" ", "\t", "\n", ".", ",", ";", ":")):
            prefix += " "
        r_lead = p.add_run(prefix)
        _set_run_font(r_lead, FONT_MAIN, size_pt=11.0, bold=True)
    _append_runs(p, parts, base_pt=11.0, base_bold=False)
    return p


def add_numbered_item(doc, index: int, lead_in: str | None, parts) -> Paragraph:
    """Add a hanging-indent numbered list item (justified, 2.0 line spacing, Arial 11pt)."""
    p = doc.add_paragraph(style="Normal")
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 2.0
    p.paragraph_format.left_indent = Inches(0.5)
    p.paragraph_format.first_line_indent = Inches(-0.25)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)

    r_idx = p.add_run(f"{index}. ")
    _set_run_font(r_idx, FONT_MAIN, size_pt=11.0, bold=bool(lead_in))

    if lead_in:
        first_txt = _first_part_text(parts)
        prefix = lead_in
        if first_txt and not prefix.endswith((" ", "\t", "\n")) and not first_txt.startswith((" ", "\t", "\n", ".", ",", ";", ":")):
            prefix += " "
        r_lead = p.add_run(prefix)
        _set_run_font(r_lead, FONT_MAIN, size_pt=11.0, bold=True)

    _append_runs(p, parts, base_pt=11.0, base_bold=False)
    return p


def add_figure(
    doc,
    img_path: str | Path,
    title: str,
    width_in: float | None = None,
    height_in: float | None = None,
    border_hex: str | None = None,
) -> tuple[Paragraph, Paragraph]:
    """Add a centered figure with optional 0.5pt border and SEQ Ilustración caption below."""
    p_img = doc.add_paragraph(style="Normal")
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(4)
    p_img.paragraph_format.space_after = Pt(2)
    p_img.paragraph_format.line_spacing = 1.0
    p_img.paragraph_format.keep_with_next = True

    pic_kwargs: dict[str, Inches] = {}
    if width_in is not None:
        pic_kwargs["width"] = Inches(width_in)
    if height_in is not None:
        pic_kwargs["height"] = Inches(height_in)

    run = p_img.add_run()
    inline = run.add_picture(str(img_path), **pic_kwargs)

    if border_hex:
        ns = {
            "pic": "http://schemas.openxmlformats.org/drawingml/2006/picture",
            "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
        sp_pr_list = inline._inline.xpath(".//pic:spPr")
        if sp_pr_list:
            sp_pr = sp_pr_list[0]
            for old_ln in sp_pr.findall(f"{{{ns['a']}}}ln"):
                sp_pr.remove(old_ln)
            ln_el = parse_xml(
                f'<a:ln {nsdecls("a")} w="6350">'
                f'  <a:solidFill><a:srgbClr val="{border_hex}"/></a:solidFill>'
                f'</a:ln>'
            )
            sp_pr.append(ln_el)

    p_cap = doc.add_paragraph(style="Caption")
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(2)
    p_cap.paragraph_format.space_after = Pt(6)
    p_cap.paragraph_format.keep_with_next = False

    r1 = p_cap.add_run("Figura ")
    _set_run_font(r1, FONT_MAIN, size_pt=10.5, bold=True)
    add_field(p_cap, r"SEQ Figura \* ARABIC", placeholder="1", font_name=FONT_MAIN, size_pt=10.5, bold=True)
    r2 = p_cap.add_run(": ")
    _set_run_font(r2, FONT_MAIN, size_pt=10.5, bold=True)
    r3 = p_cap.add_run(title)
    _set_run_font(r3, FONT_MAIN, size_pt=10.5, bold=False)

    return p_img, p_cap


def _set_cell_shading(cell, fill_hex: str) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    for old in tc_pr.findall(qn("w:shd")):
        tc_pr.remove(old)
    tc_pr.append(parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{fill_hex}"/>'))


def _set_cell_width(cell, width_in: float) -> None:
    cell.width = Inches(width_in)
    tc_pr = cell._tc.get_or_add_tcPr()
    for old in tc_pr.findall(qn("w:tcW")):
        tc_pr.remove(old)
    tc_w = OxmlElement("w:tcW")
    tc_w.set(qn("w:w"), str(int(round(width_in * 1440))))
    tc_w.set(qn("w:type"), "dxa")
    tc_pr.append(tc_w)


def _set_table_borders_and_margins(tbl, border_hex: str, top: int, bottom: int, left: int, right: int, inside: bool = True) -> None:
    tbl_pr = tbl._tbl.tblPr
    for old in tbl_pr.findall(qn("w:tblBorders")):
        tbl_pr.remove(old)
    inside_xml = (
        f'  <w:insideH w:val="single" w:sz="4" w:space="0" w:color="{border_hex}"/>'
        f'  <w:insideV w:val="single" w:sz="4" w:space="0" w:color="{border_hex}"/>'
        if inside
        else ""
    )
    tbl_pr.append(
        parse_xml(
            f'<w:tblBorders {nsdecls("w")}>'
            f'  <w:top w:val="single" w:sz="4" w:space="0" w:color="{border_hex}"/>'
            f'  <w:left w:val="single" w:sz="4" w:space="0" w:color="{border_hex}"/>'
            f'  <w:bottom w:val="single" w:sz="4" w:space="0" w:color="{border_hex}"/>'
            f'  <w:right w:val="single" w:sz="4" w:space="0" w:color="{border_hex}"/>'
            f'{inside_xml}'
            f'</w:tblBorders>'
        )
    )
    for old in tbl_pr.findall(qn("w:tblCellMar")):
        tbl_pr.remove(old)
    tbl_pr.append(
        parse_xml(
            f'<w:tblCellMar {nsdecls("w")}>'
            f'  <w:top w:w="{top}" w:type="dxa"/>'
            f'  <w:left w:w="{left}" w:type="dxa"/>'
            f'  <w:bottom w:w="{bottom}" w:type="dxa"/>'
            f'  <w:right w:w="{right}" w:type="dxa"/>'
            f'</w:tblCellMar>'
        )
    )


def add_styled_table(
    doc,
    title: str,
    headers: list[str],
    rows: list[list],
    col_widths_in: Sequence[float] | None = None,
):
    """Add a caption-above table with repeating #D9D9D9 header, cantSplit rows, and 0.5pt grid."""
    p_cap = doc.add_paragraph(style="Caption")
    p_cap.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_cap.paragraph_format.space_before = Pt(8)
    p_cap.paragraph_format.space_after = Pt(4)
    p_cap.paragraph_format.keep_with_next = True

    r1 = p_cap.add_run("Tabla ")
    _set_run_font(r1, FONT_MAIN, size_pt=10.5, bold=True)
    add_field(p_cap, r"SEQ Tabla \* ARABIC", placeholder="1", font_name=FONT_MAIN, size_pt=10.5, bold=True)
    r2 = p_cap.add_run(": ")
    _set_run_font(r2, FONT_MAIN, size_pt=10.5, bold=True)
    r3 = p_cap.add_run(title)
    _set_run_font(r3, FONT_MAIN, size_pt=10.5, bold=False)

    num_cols = len(headers)
    widths = list(col_widths_in) if col_widths_in is not None else [6.5 / num_cols] * num_cols

    tbl = doc.add_table(rows=1 + len(rows), cols=num_cols)
    tbl.autofit = False
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    _set_table_borders_and_margins(tbl, "000000", top=70, bottom=70, left=110, right=110, inside=True)

    for c_idx, w_in in enumerate(widths):
        tbl.columns[c_idx].width = Inches(w_in)

    # Header row
    hdr_row = tbl.rows[0]
    hdr_trPr = hdr_row._tr.get_or_add_trPr()
    hdr_trPr.append(OxmlElement("w:tblHeader"))
    hdr_trPr.append(OxmlElement("w:cantSplit"))

    for c_idx, h_text in enumerate(headers):
        cell = hdr_row.cells[c_idx]
        _set_cell_width(cell, widths[c_idx])
        _set_cell_shading(cell, "D9D9D9")
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        p = cell.paragraphs[0]
        p.style = doc.styles["Normal"]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.left_indent = Inches(0)
        p.paragraph_format.first_line_indent = Inches(0)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(h_text)
        _set_run_font(r, FONT_MAIN, size_pt=10.0, bold=True)

    # Data rows
    for r_idx, row_data in enumerate(rows):
        row = tbl.rows[r_idx + 1]
        row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        for c_idx in range(num_cols):
            cell = row.cells[c_idx]
            _set_cell_width(cell, widths[c_idx])
            cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
            p = cell.paragraphs[0]
            p.style = doc.styles["Normal"]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.left_indent = Inches(0)
            p.paragraph_format.first_line_indent = Inches(0)
            val = row_data[c_idx] if c_idx < len(row_data) else ""
            _append_runs(p, val, base_pt=10.0, base_bold=False)

    # Small trailing breathing-room spacer
    spacer = doc.add_paragraph(style="Normal")
    spacer.paragraph_format.space_before = Pt(0)
    spacer.paragraph_format.space_after = Pt(4)
    spacer.paragraph_format.line_spacing = 1.0
    sr = spacer.add_run("")
    _set_run_font(sr, FONT_MAIN, size_pt=4.0)
    return tbl


def add_code_block(doc, label: str, code_text: str, font_pt: float = 8.0):
    """Add a labeled 1x1 shaded (#F5F5F5) code listing box in Consolas."""
    if label:
        p_lbl = doc.add_paragraph(style="ListingCaption")
        p_lbl.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p_lbl.paragraph_format.line_spacing = 1.15
        p_lbl.paragraph_format.space_before = Pt(6)
        p_lbl.paragraph_format.space_after = Pt(2)
        p_lbl.paragraph_format.left_indent = Inches(0)
        p_lbl.paragraph_format.first_line_indent = Inches(0)
        p_lbl.paragraph_format.keep_with_next = True
        rl = p_lbl.add_run(label)
        _set_run_font(rl, FONT_MAIN, size_pt=10.0, bold=True)

    tbl = doc.add_table(rows=1, cols=1)
    tbl.autofit = False
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    _set_table_borders_and_margins(tbl, "CCCCCC", top=70, bottom=70, left=120, right=120, inside=False)
    tbl.columns[0].width = Inches(6.5)

    row = tbl.rows[0]
    row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
    cell = row.cells[0]
    _set_cell_width(cell, 6.5)
    _set_cell_shading(cell, "F5F5F5")

    p = cell.paragraphs[0]
    p.style = doc.styles["Normal"]
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.left_indent = Inches(0)
    p.paragraph_format.first_line_indent = Inches(0)
    p.paragraph_format.keep_together = True

    r = p.add_run(code_text.strip("\n"))
    _set_run_font(r, FONT_MONO, size_pt=font_pt, bold=False)

    spacer = doc.add_paragraph(style="Normal")
    spacer.paragraph_format.space_before = Pt(0)
    spacer.paragraph_format.space_after = Pt(4)
    spacer.paragraph_format.line_spacing = 1.0
    sr = spacer.add_run("")
    _set_run_font(sr, FONT_MAIN, size_pt=4.0)
    return tbl


def add_apa_reference(doc, author_year_prefix: str, italic_title: str, suffix_and_url: str) -> Paragraph:
    """Add an APA 7th reference entry (10.5pt, 1.5 spacing, 0.5 in hanging indent, 2pt after)."""
    p = doc.add_paragraph(style="APA_Reference")
    if author_year_prefix:
        r1 = p.add_run(author_year_prefix)
        _set_run_font(r1, FONT_MAIN, size_pt=10.5, bold=False, italic=False)
    if italic_title:
        r2 = p.add_run(italic_title)
        _set_run_font(r2, FONT_MAIN, size_pt=10.5, bold=False, italic=True)
    if suffix_and_url:
        r3 = p.add_run(suffix_and_url)
        _set_run_font(r3, FONT_MAIN, size_pt=10.5, bold=False, italic=False)
    return p
