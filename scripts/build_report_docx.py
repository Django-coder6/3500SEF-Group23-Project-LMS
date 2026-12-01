"""Build the final DOCX report from the Markdown source.

The DOCX is a rendering of `docs/07-report/report-draft.md`; the Markdown stays
the editable source.  Run with the bundled Python:

    python scripts/build_report_docx.py
"""

from __future__ import annotations

import re
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parents[1]
REPORT_DIR = ROOT / "docs" / "07-report"
SOURCE = REPORT_DIR / "report-draft.md"
TARGET = REPORT_DIR / "report.docx"

NAVY = RGBColor(0x1F, 0x2A, 0x44)
TEAL = RGBColor(0x0F, 0x76, 0x6E)
GREY = RGBColor(0x6B, 0x72, 0x80)
LIGHT_GREY = RGBColor(0x9C, 0xA3, 0xAF)


def set_cell_border(paragraph, edge: str = "bottom", color: str = "CBD5E1", sz: str = "6") -> None:
    p = paragraph._p
    pPr = p.get_or_add_pPr()
    pBdr = pPr.find(qn("w:pBdr"))
    if pBdr is None:
        pBdr = OxmlElement("w:pBdr")
        pPr.append(pBdr)
    element = OxmlElement(f"w:{edge}")
    element.set(qn("w:val"), "single")
    element.set(qn("w:sz"), sz)
    element.set(qn("w:space"), "4")
    element.set(qn("w:color"), color)
    pBdr.append(element)


def add_page_number(paragraph) -> None:
    run = paragraph.add_run()
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = " PAGE "
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    run._r.append(fld_begin)
    run._r.append(instr)
    run._r.append(fld_end)


def add_rich_text(paragraph, value: str) -> None:
    """Render inline code and bold spans without turning the paragraph into plain text."""
    parts = re.split(r"(`[^`]+`|\*\*[^*]+\*\*)", value)
    for part in parts:
        if not part:
            continue
        if part.startswith("`") and part.endswith("`") and len(part) > 2:
            run = paragraph.add_run(part[1:-1])
            run.font.name = "Consolas"
            run.font.size = Pt(9)
            run.font.color.rgb = TEAL
        elif part.startswith("**") and part.endswith("**") and len(part) > 4:
            run = paragraph.add_run(part[2:-2])
            run.bold = True
        else:
            paragraph.add_run(part)


def add_markdown_table(document: Document, rows: list[list[str]]) -> None:
    """Add a compact appendix table. The report body has no tables."""
    if not rows:
        return
    cols = len(rows[0])
    table = document.add_table(rows=len(rows), cols=cols)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = True

    widths = {
        3: [1.5, 11.2, 3.9],
        4: [1.6, 7.0, 2.8, 5.2],
        6: [2.2, 2.0, 1.2, 1.2, 2.2, 7.8],
    }.get(cols)
    header = [cell.lower() for cell in rows[0]]
    if cols == 4 and "requirement (short)" in header:
        widths = [1.4, 2.0, 9.0, 4.2]
    elif cols == 4 and "category" in header:
        widths = [3.2, 4.8, 1.4, 7.2]
    if widths:
        for row in table.rows:
            for index, width in enumerate(widths):
                row.cells[index].width = Cm(width)

    # Repeat the header when a long appendix table crosses a page boundary.
    header_props = table.rows[0]._tr.get_or_add_trPr()
    repeat = OxmlElement("w:tblHeader")
    repeat.set(qn("w:val"), "true")
    header_props.append(repeat)
    for row in table.rows:
        row_props = row._tr.get_or_add_trPr()
        cant_split = OxmlElement("w:cantSplit")
        row_props.append(cant_split)

    for row_index, row in enumerate(rows):
        for col_index, value in enumerate(row):
            cell = table.cell(row_index, col_index)
            cell.text = ""
            paragraph = cell.paragraphs[0]
            paragraph.paragraph_format.space_after = Pt(0)
            paragraph.paragraph_format.line_spacing = 1.0
            add_rich_text(paragraph, value)
            for run in paragraph.runs:
                run.font.size = Pt(8.2)
                if row_index == 0:
                    run.bold = True
            if row_index == 0:
                shade = OxmlElement("w:shd")
                shade.set(qn("w:fill"), "E8EEF7")
                cell._tc.get_or_add_tcPr().append(shade)
    document.add_paragraph().paragraph_format.space_after = Pt(2)


def build() -> None:
    document = Document()
    section = document.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.0)
    section.bottom_margin = Cm(1.9)
    section.left_margin = Cm(2.2)
    section.right_margin = Cm(2.2)
    section.header_distance = Cm(1.0)
    section.footer_distance = Cm(0.9)
    # The course requires the GitHub URL to be the first line of the report.
    # Keep the running header off page 1 so the URL is literally the first text.
    section.different_first_page_header_footer = True

    styles = document.styles
    normal = styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10.5)
    normal.paragraph_format.space_after = Pt(5)
    normal.paragraph_format.line_spacing = 1.12

    for name, size, color, before, after in [
        ("Heading 1", 13, NAVY, 12, 4),
        ("Heading 2", 11.5, NAVY, 9, 3),
    ]:
        style = styles[name]
        style.font.name = "Calibri"
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.color.rgb = color
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)
        style.paragraph_format.keep_with_next = True

    # Header
    header = section.header
    hp = header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.LEFT
    hr = hp.add_run("COMP 3500SEF Group 23  |  Project Report")
    hr.font.name = "Calibri"
    hr.font.size = Pt(8)
    hr.font.color.rgb = LIGHT_GREY

    # Footer with page number
    footer = section.footer
    fp = footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    fr = fp.add_run("Community Parcel Collection Point Management System  |  Page ")
    fr.font.name = "Calibri"
    fr.font.size = Pt(8)
    fr.font.color.rgb = LIGHT_GREY
    add_page_number(fp)
    for run in fp.runs:
        run.font.name = "Calibri"
        run.font.size = Pt(8)
        run.font.color.rgb = LIGHT_GREY

    lines = SOURCE.read_text(encoding="utf-8").splitlines()
    title_done = False
    subtitle_done = False

    i = 0
    while i < len(lines):
        raw = lines[i].rstrip()
        line = raw.strip()
        i += 1

        if not line:
            continue

        # GitHub link must be the first line of the report.
        if line.startswith("http") and not title_done:
            p = document.add_paragraph()
            p.paragraph_format.space_after = Pt(2)
            run = p.add_run(line)
            run.font.size = Pt(8.5)
            run.font.color.rgb = GREY
            run.font.name = "Calibri"
            continue

        if line.startswith("# "):
            value = line[2:].strip()
            if not title_done:
                p = document.add_paragraph()
                p.paragraph_format.space_before = Pt(4)
                p.paragraph_format.space_after = Pt(2)
                run = p.add_run(value)
                run.bold = True
                run.font.size = Pt(22)
                run.font.name = "Calibri"
                run.font.color.rgb = NAVY
                title_done = True
            else:
                if value.startswith("Appendix "):
                    document.add_page_break()
                document.add_heading(value, level=1)
            continue

        if line.startswith("## "):
            heading = line[3:].strip()
            if heading.startswith("A.3"):
                document.add_page_break()
            document.add_heading(heading, level=2)
            continue

        if line.startswith("**COMP "):
            p = document.add_paragraph()
            p.paragraph_format.space_after = Pt(8)
            run = p.add_run(line.strip("*"))
            run.font.size = Pt(10)
            run.font.color.rgb = GREY
            set_cell_border(p, "bottom")
            subtitle_done = True
            continue

        image = re.match(r"!\[[^\]]*\]\(([^)]+)\)", line)
        if image:
            path = (REPORT_DIR / image.group(1)).resolve()
            p = document.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(2)
            run = p.add_run()
            run.add_picture(str(path), width=Cm(16.2))
            continue

        if line.startswith("*Figure"):
            p = document.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_after = Pt(8)
            run = p.add_run(line.strip("*"))
            run.italic = True
            run.font.size = Pt(8.5)
            run.font.color.rgb = GREY
            continue

        if line.startswith("|"):
            table_lines = [line]
            while i < len(lines) and lines[i].strip().startswith("|"):
                table_lines.append(lines[i].strip())
                i += 1
            rows: list[list[str]] = []
            for table_line in table_lines:
                cells = [cell.strip() for cell in table_line.strip().strip("|").split("|")]
                if cells and all(cell and set(cell) <= set("-: ") for cell in cells):
                    continue
                rows.append(cells)
            add_markdown_table(document, rows)
            continue

        if line.startswith("*") and line.endswith("*") and not line.startswith("**"):
            p = document.add_paragraph()
            p.paragraph_format.space_after = Pt(4)
            run = p.add_run(line.strip("*"))
            run.italic = True
            run.font.size = Pt(9)
            run.font.color.rgb = GREY
            continue

        # Body paragraph
        p = document.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        add_rich_text(p, line)

    document.core_properties.title = "Community Parcel Collection Point Management System"
    document.core_properties.subject = "COMP 3500SEF Group 23 project report"
    document.core_properties.author = "Group 23"
    document.save(TARGET)
    print(f"Wrote {TARGET}")


if __name__ == "__main__":
    build()
