# -*- coding: utf-8 -*-
"""Convertit les livrables Markdown en documents Word structurés."""

import os
import re
import sys

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from PIL import Image, ImageDraw

INK = RGBColor(0x0B, 0x1F, 0x33)
NAVY = RGBColor(0x16, 0x3C, 0x5A)
OCHRE = RGBColor(0x8A, 0x5A, 0x1E)
MUTED = RGBColor(0x5B, 0x6B, 0x7A)
SAND = "FBF7EF"
SAND2 = "F4ECDD"

BASE = os.path.dirname(os.path.abspath(__file__))


def shade(element, color):
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), color)
    element.append(shd)


def set_cell_shading(cell, color):
    shade(cell._tc.get_or_add_tcPr(), color)


def set_cell_margins(cell, top=80, bottom=80, left=110, right=110):
    tcPr = cell._tc.get_or_add_tcPr()
    mar = OxmlElement("w:tcMar")
    for tag, val in (("top", top), ("bottom", bottom), ("start", left), ("end", right)):
        el = OxmlElement(f"w:{tag}")
        el.set(qn("w:w"), str(val))
        el.set(qn("w:type"), "dxa")
        mar.append(el)
    tcPr.append(mar)


def set_table_borders(table, color="E5DAC7", sz=4):
    tbl = table._tbl
    tblPr = tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), str(sz))
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), color)
        borders.append(el)
    tblPr.append(borders)


def add_page_number(paragraph):
    run = paragraph.add_run()
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = " PAGE "
    fld_sep = OxmlElement("w:fldChar")
    fld_sep.set(qn("w:fldCharType"), "separate")
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    run._r.append(fld_begin)
    run._r.append(instr)
    run._r.append(fld_sep)
    run._r.append(fld_end)


def add_logo(path):
    im = Image.new("RGBA", (420, 420), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.arc((40, 40, 380, 380), start=-38, end=322, fill=(11, 31, 51, 255), width=34)
    d.line((210, 210, 320, 210), fill=(11, 31, 51, 255), width=34)
    d.ellipse((320, 180, 362, 222), fill=(196, 136, 60, 255))
    d.ellipse((192, 192, 228, 228), fill=(11, 31, 51, 255))
    im.save(path)


def inline(paragraph, text, base_size=None, color=None, bold=False, italic=False):
    pattern = re.compile(r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)")
    pos = 0
    for m in pattern.finditer(text):
        if m.start() > pos:
            r = paragraph.add_run(text[pos:m.start()])
            r.bold = bold
            r.italic = italic
            if base_size: r.font.size = Pt(base_size)
            if color: r.font.color.rgb = color
        token = m.group(0)
        if token.startswith("**"):
            r = paragraph.add_run(token[2:-2]); r.bold = True
        elif token.startswith("`"):
            r = paragraph.add_run(token[1:-1]); r.font.name = "Consolas"; r.font.size = Pt(8.5)
        else:
            r = paragraph.add_run(token[1:-1]); r.italic = True
        if base_size: r.font.size = Pt(base_size)
        if color: r.font.color.rgb = color
        pos = m.end()
    if pos < len(text):
        r = paragraph.add_run(text[pos:])
        r.bold = bold
        r.italic = italic
        if base_size: r.font.size = Pt(base_size)
        if color: r.font.color.rgb = color


def parse_markdown(md):
    lines = md.splitlines()
    blocks = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.strip().startswith("```"):
            i += 1
            code = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code.append(lines[i])
                i += 1
            i += 1
            blocks.append(("code", "\n".join(code)))
            continue
        if re.match(r"^#{1,4}\s", line):
            m = re.match(r"^(#{1,4})\s+(.*)$", line)
            blocks.append(("h" + str(len(m.group(1))), m.group(2).strip()))
            i += 1
            continue
        if line.strip() == "---":
            blocks.append(("hr", ""))
            i += 1
            continue
        if line.strip().startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|$", lines[i + 1].strip()):
            header = [c.strip() for c in line.strip().strip("|").split("|")]
            i += 2
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            blocks.append(("table", (header, rows)))
            continue
        if re.match(r"^[-*]\s+", line):
            items = []
            while i < len(lines) and re.match(r"^[-*]\s+", lines[i]):
                items.append(re.sub(r"^[-*]\s+", "", lines[i]).strip())
                i += 1
            blocks.append(("ul", items))
            continue
        if re.match(r"^\d+\.\s+", line):
            items = []
            while i < len(lines) and re.match(r"^\d+\.\s+", lines[i]):
                m = re.match(r"^(\d+)\.\s+(.*)$", lines[i])
                items.append((int(m.group(1)), m.group(2).strip()))
                i += 1
            blocks.append(("ol", items))
            continue
        if line.strip().startswith(">"):
            quote = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quote.append(lines[i].strip().lstrip(">").strip())
                i += 1
            blocks.append(("quote", " ".join(quote)))
            continue
        if line.strip() == "":
            i += 1
            continue
        para = [line.strip()]
        i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#{1,4}\s|[-*]\s|\d+\.\s|\||>|```|---$)", lines[i].strip()):
            para.append(lines[i].strip())
            i += 1
        blocks.append(("p", " ".join(para)))
    return blocks


def build(md_path, out_path, title, subtitle, meta):
    md = open(md_path, encoding="utf-8").read()
    blocks = parse_markdown(md)
    doc = Document()

    section = doc.sections[0]
    section.page_width = Cm(21)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.0)
    section.bottom_margin = Cm(2.0)
    section.left_margin = Cm(2.2)
    section.right_margin = Cm(2.2)

    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = "Segoe UI"
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = INK
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.18
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), "Segoe UI")

    # Header / footer
    header = section.header
    hp = header.paragraphs[0]
    hp.text = ""
    hp.paragraph_format.tab_stops.add_tab_stop(Cm(16.6), WD_ALIGN_PARAGRAPH.RIGHT)
    r = hp.add_run("GSD-HUB  ·  Cahier des charges")
    r.font.size = Pt(7.5); r.font.color.rgb = MUTED
    r = hp.add_run("\tv1.1 — Décembre 2026")
    r.font.size = Pt(7.5); r.font.color.rgb = MUTED
    pPr = hp._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single"); bottom.set(qn("w:sz"), "4")
    bottom.set(qn("w:space"), "4"); bottom.set(qn("w:color"), "E5DAC7")
    pBdr.append(bottom); pPr.append(pBdr)

    footer = section.footer
    fp = footer.paragraphs[0]
    fp.text = ""
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = fp.add_run("GSD-HUB  ·  Document de travail  ·  ")
    r.font.size = Pt(7.5); r.font.color.rgb = MUTED
    add_page_number(fp)
    for run in fp.runs:
        run.font.size = Pt(7.5)
        run.font.color.rgb = MUTED

    # Cover
    band = doc.add_table(rows=1, cols=2)
    band.autofit = False
    c0, c1 = band.rows[0].cells
    c0.width = Cm(10.5); c1.width = Cm(6.1)
    set_cell_shading(c0, "0B1F33"); set_cell_shading(c1, "0B1F33")
    set_cell_margins(c0, 170, 170, 200, 120); set_cell_margins(c1, 170, 170, 120, 200)
    p = c0.paragraphs[0]
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("GSD-HUB")
    r.font.name = "Georgia"; r.font.size = Pt(18); r.font.bold = True
    r.font.color.rgb = RGBColor(0xFB, 0xF7, 0xEF)
    p2 = c1.paragraphs[0]
    p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = p2.add_run("DOSSIER DE CONCEPTION")
    r.font.size = Pt(7.5); r.font.bold = True; r.font.color.rgb = RGBColor(0xC4, 0x88, 0x3C)
    r = p2.add_run("\nDécembre 2026")
    r.font.size = Pt(8); r.font.color.rgb = RGBColor(0xFB, 0xF7, 0xEF)
    p3 = c0.add_paragraph()
    r = p3.add_run("CONSEIL & TRANSFORMATION")
    r.font.size = Pt(7); r.font.color.rgb = RGBColor(0xC4, 0x88, 0x3C)

    doc.add_paragraph().paragraph_format.space_after = Pt(40)
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    inline(p, "CAHIER DES CHARGES", base_size=11, color=OCHRE, bold=True)
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(8)
    r = p.add_run(title)
    r.font.name = "Georgia"; r.font.size = Pt(30); r.font.color.rgb = INK; r.font.bold = False
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(30)
    r = p.add_run(subtitle)
    r.font.name = "Georgia"; r.font.size = Pt(15); r.font.color.rgb = NAVY; r.font.italic = True

    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(22)
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single"); bottom.set(qn("w:sz"), "12")
    bottom.set(qn("w:space"), "1"); bottom.set(qn("w:color"), "C4883C")
    pBdr.append(bottom); pPr.append(pBdr)

    for label, value in meta:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run(label.upper() + "  ")
        r.font.size = Pt(7); r.font.bold = True; r.font.color.rgb = MUTED
        r = p.add_run(value)
        r.font.size = Pt(10); r.font.color.rgb = INK

    for _ in range(3):
        doc.add_paragraph()
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(18)
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run("« De l'intention à la preuve. »")
    r.font.name = "Georgia"; r.font.size = Pt(17); r.font.italic = True; r.font.color.rgb = OCHRE
    p = doc.add_paragraph()
    r = p.add_run("39 pages  ·  9 services  ·  8 secteurs  ·  4 études de cas  ·  1 design system")
    r.font.size = Pt(8.5); r.font.color.rgb = MUTED
    for _ in range(2):
        doc.add_paragraph()
    p = doc.add_paragraph()
    r = p.add_run("Document de travail — diffusion restreinte\nDakar, Sénégal · Décembre 2026")
    r.font.size = Pt(8); r.font.color.rgb = MUTED

    doc.add_page_break()

    # Sommaire
    doc.add_heading("Sommaire", level=1)
    p = doc.add_paragraph()
    r = p.add_run("La navigation Word (Affichage > Volet de navigation) reprend tous les titres. Les numéros renvoient aux sections du document.")
    r.font.size = Pt(8.5); r.font.color.rgb = MUTED; r.italic = True
    for kind, val in blocks:
        if kind in ("h1", "h2"):
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.left_indent = Cm(0 if kind == "h1" else 0.7)
            r = p.add_run(val)
            r.font.size = Pt(9.5 if kind == "h1" else 8.8)
            r.font.bold = kind == "h1"
            r.font.color.rgb = INK if kind == "h1" else MUTED
    doc.add_page_break()

    # Body
    for kind, val in blocks:
        if kind == "h1":
            p = doc.add_paragraph()
            p.paragraph_format.page_break_before = True
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(6)
            r = p.add_run(val)
            r.font.name = "Georgia"; r.font.size = Pt(22); r.font.color.rgb = INK
        elif kind == "h2":
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(16)
            p.paragraph_format.space_after = Pt(6)
            p.paragraph_format.keep_with_next = True
            r = p.add_run(val)
            r.font.name = "Georgia"; r.font.size = Pt(14.5); r.font.color.rgb = NAVY
        elif kind == "h3":
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(12)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.keep_with_next = True
            r = p.add_run(val)
            r.font.size = Pt(11); r.font.bold = True; r.font.color.rgb = OCHRE
        elif kind == "h4":
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(10)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.keep_with_next = True
            r = p.add_run(val)
            r.font.size = Pt(10.5); r.font.bold = True; r.font.color.rgb = INK
        elif kind == "p":
            p = doc.add_paragraph()
            inline(p, val)
            p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
        elif kind == "quote":
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.6)
            p.paragraph_format.right_indent = Cm(0.4)
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after = Pt(10)
            pPr = p._p.get_or_add_pPr()
            shade(pPr, SAND2)
            pBdr = OxmlElement("w:pBdr")
            left = OxmlElement("w:left")
            left.set(qn("w:val"), "single"); left.set(qn("w:sz"), "18")
            left.set(qn("w:space"), "8"); left.set(qn("w:color"), "C4883C")
            pBdr.append(left); pPr.append(pBdr)
            inline(p, val, base_size=10, color=NAVY, italic=True)
        elif kind == "ul":
            for item in val:
                p = doc.add_paragraph(style="List Bullet")
                p.paragraph_format.space_after = Pt(2)
                inline(p, item)
        elif kind == "ol":
            for num, item in val:
                p = doc.add_paragraph()
                p.paragraph_format.left_indent = Cm(0.75)
                p.paragraph_format.first_line_indent = Cm(-0.55)
                p.paragraph_format.space_after = Pt(2)
                r = p.add_run(f"{num}.  ")
                r.font.bold = True
                r.font.color.rgb = OCHRE
                inline(p, item)
        elif kind == "hr":
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(6)
            pPr = p._p.get_or_add_pPr()
            pBdr = OxmlElement("w:pBdr")
            bottom = OxmlElement("w:bottom")
            bottom.set(qn("w:val"), "single"); bottom.set(qn("w:sz"), "6")
            bottom.set(qn("w:space"), "1"); bottom.set(qn("w:color"), "E5DAC7")
            pBdr.append(bottom); pPr.append(pBdr)
        elif kind == "code":
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after = Pt(10)
            p.paragraph_format.left_indent = Cm(0.2)
            pPr = p._p.get_or_add_pPr()
            shade(pPr, "F4ECDD")
            lines = val.split("\n")
            for idx, ln in enumerate(lines):
                r = p.add_run(ln)
                r.font.name = "Consolas"; r.font.size = Pt(7.2); r.font.color.rgb = INK
                if idx < len(lines) - 1:
                    r.add_break()
        elif kind == "table":
            header, rows = val
            table = doc.add_table(rows=1, cols=len(header))
            table.alignment = WD_TABLE_ALIGNMENT.CENTER
            table.autofit = True
            set_table_borders(table)
            trPr = table.rows[0]._tr.get_or_add_trPr()
            tblHeader = OxmlElement("w:tblHeader")
            tblHeader.set(qn("w:val"), "true")
            trPr.append(tblHeader)
            hdr = table.rows[0].cells
            for j, h in enumerate(header):
                set_cell_shading(hdr[j], "0B1F33")
                set_cell_margins(hdr[j])
                p = hdr[j].paragraphs[0]
                p.paragraph_format.space_after = Pt(0)
                r = p.add_run(h)
                r.font.size = Pt(8); r.font.bold = True
                r.font.color.rgb = RGBColor(0xFB, 0xF7, 0xEF)
            for k, row in enumerate(rows):
                new_row = table.add_row()
                trPr = new_row._tr.get_or_add_trPr()
                cant = OxmlElement("w:cantSplit")
                cant.set(qn("w:val"), "true")
                trPr.append(cant)
                cells = new_row.cells
                for j in range(len(header)):
                    cell = cells[j]
                    if k % 2 == 1:
                        set_cell_shading(cell, SAND)
                    set_cell_margins(cell)
                    p = cell.paragraphs[0]
                    p.paragraph_format.space_after = Pt(0)
                    inline(p, row[j] if j < len(row) else "", base_size=8.3)
            doc.add_paragraph().paragraph_format.space_after = Pt(2)

    doc.save(out_path)
    return len(blocks)


if __name__ == "__main__":
    base = os.path.dirname(os.path.abspath(__file__))
    jobs = [
        ("01_CAHIER_DES_CHARGES_GSD-HUB.md", "GSD-HUB_Cahier_des_charges_v1.1.docx",
         "Site institutionnel GSD-HUB", "Architecture, contenus, design system et plan de production",
         [("Maître d'ouvrage", "Gorgui Sène Diallo, fondateur"),
          ("Document de référence", "GSD-HUB — Document d'orientation stratégique 2026-2029, v2.0"),
          ("Référence de design", "magnific.com/fr"),
          ("Version", "1.1 — Décembre 2026")]),
        ("02_ANALYSE_SITE_REFERENCE_MAGNIFIC.md", "GSD-HUB_Analyse_site_reference_v1.1.docx",
         "Analyse du site de référence", "Magnific.com/fr : ce qu'on garde, ce qu'on améliore, ce qu'on adapte",
         [("Maître d'ouvrage", "Gorgui Sène Diallo, fondateur"),
          ("Objet", "Transposition d'une grammaire de design"),
          ("Version", "1.1 — Décembre 2026")]),
        ("03_CONTENUS_ET_COPY_DECK.md", "GSD-HUB_Copy_deck_v1.1.docx",
         "Copy deck", "Tous les textes, CTA et micro-textes du site",
         [("Maître d'ouvrage", "Gorgui Sène Diallo, fondateur"),
          ("Périmètre", "39 pages, emails, réseaux sociaux"),
          ("Version", "1.1 — Décembre 2026")]),
    ]
    for src, dst, title, subtitle, meta in jobs:
        n = build(os.path.join(base, src), os.path.join(base, dst), title, subtitle, meta)
        print("OK", dst, n, "blocs")
