"""Shared helpers: MSS document look (matches the PMO Support master templates)."""
import copy, os
import docx
from docx.shared import Pt, RGBColor, Inches, Emu
from docx.enum.section import WD_ORIENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

MASTERS = "/home/claude/masters"
NAVY = RGBColor(0x1F, 0x38, 0x64)
GOLD = RGBColor(0xB8, 0x86, 0x0B)
GREY = RGBColor(0x44, 0x4F, 0x5A)
FONT = "Calibri"


def master(name):
    return os.path.join(MASTERS, name)


def _set_header(sec, text):
    for part in (sec.header,):
        p = part.paragraphs[0]
        if p.runs:
            p.runs[0].text = text
            for r in p.runs[1:]:
                r.text = ""
        else:
            p.add_run(text)


def blank_doc(base_name, header_text, landscape=None):
    """Open a master as the base so header/footer/styles match, then empty the body."""
    d = docx.Document(master(base_name))
    body = d.element.body
    for el in list(body):
        if el.tag != qn("w:sectPr"):
            body.remove(el)
    sec = d.sections[0]
    if landscape is not None:
        is_land = sec.orientation == WD_ORIENT.LANDSCAPE
        if landscape != is_land:
            sec.orientation = WD_ORIENT.LANDSCAPE if landscape else WD_ORIENT.PORTRAIT
            sec.page_width, sec.page_height = sec.page_height, sec.page_width
    _set_header(sec, header_text)
    st = d.styles["Normal"]
    st.font.name = FONT
    st.font.size = Pt(10.5)
    return d


def run(p, text, size=10.5, bold=False, color=None, italic=False):
    r = p.add_run(text)
    r.font.name = FONT
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.italic = italic
    if color is not None:
        r.font.color.rgb = color
    return r


def label(d, text):
    p = d.add_paragraph()
    run(p, text, 9, True, GOLD)
    p.paragraph_format.space_after = Pt(2)
    return p


def title(d, text):
    p = d.add_paragraph()
    run(p, text, 18, True, NAVY)
    p.paragraph_format.space_after = Pt(4)
    return p


def h2(d, text):
    p = d.add_paragraph()
    run(p, text, 13, True, NAVY)
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    return p


def h3(d, text):
    p = d.add_paragraph()
    run(p, text, 11, True, NAVY)
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    return p


def para(d, text, size=10.5, italic=False, color=None, bold_lead=None):
    p = d.add_paragraph()
    if bold_lead:
        run(p, bold_lead, size, True)
    run(p, text, size, italic=italic, color=color)
    p.paragraph_format.space_after = Pt(4)
    return p


def bullets(d, items, size=10.5):
    for it in items:
        p = d.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.25)
        p.paragraph_format.first_line_indent = Inches(-0.18)
        p.paragraph_format.space_after = Pt(2)
        if isinstance(it, tuple):
            run(p, "•  ", size)
            run(p, it[0], size, True)
            run(p, it[1], size)
        else:
            run(p, "•  " + it, size)


def numbered(d, items, size=10.5):
    for i, it in enumerate(items, 1):
        p = d.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.3)
        p.paragraph_format.first_line_indent = Inches(-0.22)
        p.paragraph_format.space_after = Pt(2)
        run(p, f"{i}.  ", size, True)
        if isinstance(it, tuple):
            run(p, it[0], size, True)
            run(p, it[1], size)
        else:
            run(p, it, size)


def _shade(cell, hexfill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hexfill)
    tcPr.append(shd)


def _borders(tbl):
    tblPr = tbl._tbl.tblPr
    b = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{edge}")
        e.set(qn("w:val"), "single")
        e.set(qn("w:sz"), "4")
        e.set(qn("w:space"), "0")
        e.set(qn("w:color"), "A6B3C2")
        b.append(e)
    tblPr.append(b)


def _fix_widths(t, widths):
    from docx.shared import Inches
    tbl = t._tbl
    tblPr = tbl.tblPr
    lay = OxmlElement("w:tblLayout"); lay.set(qn("w:type"), "fixed"); tblPr.append(lay)
    grid = tbl.tblGrid
    cols = grid.findall(qn("w:gridCol"))
    for gc, w in zip(cols, widths):
        gc.set(qn("w:w"), str(int(w * 1440)))
    for row in t.rows:
        for i, w in enumerate(widths):
            if i < len(row.cells):
                row.cells[i].width = Inches(w)


def table(d, header, rows, widths=None, size=9.5, first_col_bold=False, header_fill="1F3864", zebra=True):
    t = d.add_table(rows=1, cols=len(header))
    _borders(t)
    t.autofit = False if widths else True
    for i, h in enumerate(header):
        c = t.rows[0].cells[i]
        c.text = ""
        run(c.paragraphs[0], str(h), size, True, RGBColor(0xFF, 0xFF, 0xFF))
        _shade(c, header_fill)
    # repeat header row
    trPr = t.rows[0]._tr.get_or_add_trPr()
    th = OxmlElement("w:tblHeader")
    th.set(qn("w:val"), "true")
    trPr.append(th)
    for ri, r in enumerate(rows):
        cells = t.add_row().cells
        for i, v in enumerate(r):
            cells[i].text = ""
            run(cells[i].paragraphs[0], "" if v is None else str(v), size, bold=(first_col_bold and i == 0))
            if zebra and ri % 2 == 1:
                _shade(cells[i], "F2F5F9")
    if widths:
        _fix_widths(t, widths)
    d.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


def kv_table(d, pairs, widths=(2.0, 4.5), size=9.5):
    t = d.add_table(rows=0, cols=2)
    _borders(t)
    for k, v in pairs:
        cells = t.add_row().cells
        cells[0].text = ""
        cells[1].text = ""
        run(cells[0].paragraphs[0], k, size, True)
        _shade(cells[0], "E8EDF3")
        run(cells[1].paragraphs[0], v, size)
    _fix_widths(t, widths)
    d.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


def picture(d, path, width_in):
    p = d.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(path, width=Inches(width_in))
    return p


def doc_control(d, owner):
    p = d.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    run(p, f"Document control: Version [1.0]  |  Owner {owner}  |  Last updated [MM/DD/YYYY]", 9, color=GREY)


def page_break(d):
    from docx.enum.text import WD_BREAK
    d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
