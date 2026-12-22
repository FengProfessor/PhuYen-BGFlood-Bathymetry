# -*- coding: utf-8 -*-
r"""
Build the complete Vietnam Journal of Earth Sciences (VJES) submission manuscript
(`text-Vo_et_al_2026_VJES.docx`), companion cover letter & checklist
(`Cover_Letter_and_Submission_Checklist.docx`), and submission ZIP archive
(`VJES_Submission_Vo_et_al.zip`) strictly conforming to:
  - https://vjs.ac.vn/jse/about/submissions (VJES Author Guidelines)
  - Example-for-VJES.zip (text-Chi et al 2015.doc + separate Figure 1..9.jpg)
"""
from __future__ import annotations

import argparse
from copy import deepcopy
import os
from pathlib import Path
import re
import sys
import zipfile

from docx import Document
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Pt, RGBColor
from lxml import etree as E

from vjes_manuscript_content import (
    ABBREV_FOOTNOTE,
    ABSTRACT,
    ACKNOWLEDGMENTS,
    AFFILIATIONS,
    AUTHOR_CONTRIBUTIONS,
    AUTHORS,
    CONFLICT_OF_INTEREST,
    CORRESPONDING_LINE,
    DATA_AVAILABILITY,
    FIGURE_CAPTIONS,
    KEYWORDS,
    REFERENCE_CITE_KEYS,
    REFERENCES,
    SECTIONS,
    TABLES,
    TITLE,
)

sys.stdout.reconfigure(encoding="utf-8")

PAPER_ROOT = Path(__file__).resolve().parents[1]
FIG_DIR = Path(os.environ.get("VJES_FIGURES_DIR", str(PAPER_ROOT / "figures")))
OUT_DIR = Path(os.environ.get("VJES_OUTPUT_DIR", str(PAPER_ROOT / "output")))
OMML_XML = Path(os.environ.get("VJES_OMML_XML", str(Path(__file__).resolve().parent / "vjes_omml_equations.xml")))

NS = {
    "w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
    "m": "http://schemas.openxmlformats.org/officeDocument/2006/math",
}
W = "{" + NS["w"] + "}"
M = "{" + NS["m"] + "}"


def _omml_ctrl_pr() -> E._Element:
    cpr = E.Element(M + "ctrlPr")
    rpr = E.SubElement(cpr, W + "rPr")
    E.SubElement(rpr, W + "rFonts", {W + "ascii": "Cambria Math", W + "hAnsi": "Cambria Math"})
    E.SubElement(rpr, W + "sz", {W + "val": "24"})
    E.SubElement(rpr, W + "szCs", {W + "val": "24"})
    return cpr


def _omml_run(text: str, preserve_space: bool = False, normal: bool = False) -> E._Element:
    r = E.Element(M + "r")
    if normal:
        mrpr = E.SubElement(r, M + "rPr")
        E.SubElement(mrpr, M + "nor")
    rpr = E.SubElement(r, W + "rPr")
    E.SubElement(rpr, W + "rFonts", {W + "ascii": "Cambria Math", W + "hAnsi": "Cambria Math"})
    t = E.SubElement(r, M + "t")
    if preserve_space or text.startswith(" ") or text.endswith(" "):
        t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
    t.text = text
    return r


def _omml_script(tag: str, base_txt: str, script_tag: str, script_txt: str, base_normal: bool = False) -> E._Element:
    el = E.Element(M + tag)
    pr = E.SubElement(el, M + f"{tag}Pr")
    pr.append(_omml_ctrl_pr())
    e_el = E.SubElement(el, M + "e")
    e_el.append(_omml_run(base_txt, normal=base_normal))
    s_el = E.SubElement(el, M + script_tag)
    s_el.append(_omml_run(script_txt))
    return el


def _omml_sub_sup(base_txt: str, sub_txt: str, sup_txt: str, sub_normal: bool = True) -> E._Element:
    el = E.Element(M + "sSubSup")
    pr = E.SubElement(el, M + "sSubSupPr")
    pr.append(_omml_ctrl_pr())
    e_el = E.SubElement(el, M + "e")
    e_el.append(_omml_run(base_txt))
    sub_el = E.SubElement(el, M + "sub")
    sub_el.append(_omml_run(sub_txt, normal=sub_normal))
    sup_el = E.SubElement(el, M + "sup")
    sup_el.append(_omml_run(sup_txt))
    return el


def _omml_frac(num_nodes: list[E._Element], den_nodes: list[E._Element]) -> E._Element:
    f = E.Element(M + "f")
    fpr = E.SubElement(f, M + "fPr")
    fpr.append(_omml_ctrl_pr())
    num = E.SubElement(f, M + "num")
    for n in num_nodes:
        num.append(n)
    den = E.SubElement(f, M + "den")
    for d in den_nodes:
        den.append(d)
    return f


def _omml_delim(children_groups: list[list[E._Element]], beg: str = "(", end: str = ")", sep: str = ",") -> E._Element:
    d = E.Element(M + "d")
    dpr = E.SubElement(d, M + "dPr")
    E.SubElement(dpr, M + "begChr", {M + "val": beg})
    if len(children_groups) > 1:
        E.SubElement(dpr, M + "sepChr", {M + "val": sep})
    E.SubElement(dpr, M + "endChr", {M + "val": end})
    dpr.append(_omml_ctrl_pr())
    for grp in children_groups:
        e_el = E.SubElement(d, M + "e")
        for node in grp:
            e_el.append(node)
    return d


def _omml_rad(expr_nodes: list[E._Element]) -> E._Element:
    rad = E.Element(M + "rad")
    rpr = E.SubElement(rad, M + "radPr")
    E.SubElement(rpr, M + "degHide", {M + "val": "1"})
    rpr.append(_omml_ctrl_pr())
    E.SubElement(rad, M + "deg")
    e_el = E.SubElement(rad, M + "e")
    for node in expr_nodes:
        e_el.append(node)
    return rad


def extract_thesis_omml_equations(omml_xml_path: Path | None = None) -> dict[int, E._Element]:
    """
    Load the 10 verified, native editable Word OMML equations (Eqs. 1..10) from the
    standalone ``vjes_omml_equations.xml`` asset shipped alongside this script.
    """
    xml_path = Path(omml_xml_path) if omml_xml_path is not None else OMML_XML
    root = E.parse(str(xml_path)).getroot()
    eq_map: dict[int, E._Element] = {}
    for eq_el in root.findall("equation"):
        idx = int(eq_el.attrib["index"])
        om = eq_el.find(M + "oMath")
        assert om is not None, f"Missing <m:oMath> inside <equation index='{idx}'>"
        eq_map[idx] = deepcopy(om)
    assert sorted(eq_map.keys()) == list(range(1, 11)), f"Expected equations 1..10, found {sorted(eq_map.keys())}"

    eq1_plain = "".join(eq_map[1].xpath(".//m:t/text()", namespaces=NS))
    assert "Q = 1n A Rh2/3 S" in eq1_plain and "WdW + 2d" in eq1_plain, f"Unexpected Eq. (1) OMML text: {eq1_plain!r}"
    eq2_plain = "".join(eq_map[2].xpath(".//m:t/text()", namespaces=NS))
    assert eq2_plain == "d = c · Qmeanf = 0.27 · Qmean0.30", f"Unexpected Eq. (2) OMML text: {eq2_plain!r}"
    eq3_plain = "".join(eq_map[3].xpath(".//m:t/text()", namespaces=NS))
    assert "cos2π2 min" in eq3_plain and "δz = d · w(s)" in eq3_plain, f"Unexpected Eq. (3) OMML text: {eq3_plain!r}"
    eq5_plain = "".join(eq_map[5].xpath(".//m:t/text()", namespaces=NS))
    assert eq5_plain.endswith(" = R − I + Sr"), f"Unexpected Eq. (5) OMML text: {eq5_plain!r}"
    eq8_plain = "".join(eq_map[8].xpath(".//m:t/text()", namespaces=NS))
    assert "Δt ≤ C · mini, jΔx|u| + gh" in eq8_plain, f"Unexpected Eq. (8) OMML text: {eq8_plain!r}"
    return eq_map


def set_run_font(run, size_pt: float = 12.0, bold: bool = False, italic: bool = False,
                 sup: bool = False, sub: bool = False, font_name: str = "Times New Roman"):
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.font.color.rgb = RGBColor(0, 0, 0)
    run.bold = bold
    run.italic = italic
    if sup:
        run.font.superscript = True
    if sub:
        run.font.subscript = True
    rpr = run._r.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.insert(0, rfonts)
    rfonts.set(qn("w:ascii"), font_name)
    rfonts.set(qn("w:hAnsi"), font_name)
    rfonts.set(qn("w:eastAsia"), font_name)
    rfonts.set(qn("w:cs"), font_name)


# Inline token parser:
#   __VJES_FN_ABBREV__ -> dedicated run replaced by native Word Page-1 footnote reference
#   *italic*           -> italic variable
#   ^exp               -> superscript exponent (e.g., ^2, ^3, ^6, ^1/3, ^4/3, ^−4)
#   ~sub~              -> subscript (e.g., ~min~, ~fx~, ~floor~, ~s,init~)
TOKEN_RE = re.compile(r"(__VJES_FN_ABBREV__|\*[^*\s][^*]*?\*|\^(?:−?\d+/\d+|−?\d+)|~[A-Za-z][A-Za-z0-9,]*~)")


def add_formatted_runs(p, text: str, size_pt: float = 12.0, base_bold: bool = False, base_italic: bool = False):
    pos = 0
    for m in TOKEN_RE.finditer(text):
        if m.start() > pos:
            r = p.add_run(text[pos : m.start()])
            set_run_font(r, size_pt=size_pt, bold=base_bold, italic=base_italic)
        tok = m.group(1)
        if tok == "__VJES_FN_ABBREV__":
            r = p.add_run(tok)
            set_run_font(r, size_pt=size_pt, bold=base_bold, italic=base_italic)
        elif tok.startswith("*"):
            r = p.add_run(tok[1:-1])
            set_run_font(r, size_pt=size_pt, bold=base_bold, italic=True)
        elif tok.startswith("^"):
            r = p.add_run(tok[1:])
            set_run_font(r, size_pt=size_pt, bold=base_bold, italic=base_italic, sup=True)
        elif tok.startswith("~"):
            r = p.add_run(tok[1:-1])
            set_run_font(r, size_pt=size_pt, bold=base_bold, italic=base_italic, sub=True)
        pos = m.end()
    if pos < len(text):
        r = p.add_run(text[pos:])
        set_run_font(r, size_pt=size_pt, bold=base_bold, italic=base_italic)


def set_paragraph_format(p, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing: float = 2.0,
                         first_line_cm: float = 0.0, hanging_cm: float = 0.0,
                         space_before_pt: float = 0.0, space_after_pt: float = 0.0,
                         keep_with_next: bool = False, keep_together: bool = False):
    pf = p.paragraph_format
    pf.alignment = align
    pf.line_spacing = line_spacing
    pf.space_before = Pt(space_before_pt)
    pf.space_after = Pt(space_after_pt)
    pf.keep_with_next = keep_with_next
    pf.keep_together = keep_together
    if hanging_cm > 0:
        pf.left_indent = Cm(hanging_cm)
        pf.first_line_indent = Cm(-hanging_cm)
    elif first_line_cm > 0:
        pf.first_line_indent = Cm(first_line_cm)
    else:
        pf.first_line_indent = Cm(0.0)
    # Disable automatic word hyphenation per VJES guidelines
    ppr = p._p.get_or_add_pPr()
    if ppr.find(qn("w:suppressAutoHyphens")) is None:
        ppr.append(OxmlElement("w:suppressAutoHyphens"))


def add_page_number_footer(section):
    footer = section.footer
    p = footer.paragraphs[0]
    set_paragraph_format(p, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.0)
    r_beg = p.add_run()
    set_run_font(r_beg, size_pt=12.0)
    fld_beg = OxmlElement("w:fldChar")
    fld_beg.set(qn("w:fldCharType"), "begin")
    r_beg._r.append(fld_beg)

    r_instr = p.add_run()
    set_run_font(r_instr, size_pt=12.0)
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = " PAGE "
    r_instr._r.append(instr)

    r_sep = p.add_run()
    set_run_font(r_sep, size_pt=12.0)
    fld_sep = OxmlElement("w:fldChar")
    fld_sep.set(qn("w:fldCharType"), "separate")
    r_sep._r.append(fld_sep)

    r_val = p.add_run("1")
    set_run_font(r_val, size_pt=12.0)

    r_end = p.add_run()
    set_run_font(r_end, size_pt=12.0)
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    r_end._r.append(fld_end)


def set_cell_borders(cell, top=None, bottom=None, left=None, right=None):
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = tcPr.find(qn("w:tcBorders"))
    if tcBorders is None:
        tcBorders = OxmlElement("w:tcBorders")
        tcPr.append(tcBorders)
    for side, spec in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        if spec is None:
            continue
        old = tcBorders.find(qn(f"w:{side}"))
        if old is not None:
            tcBorders.remove(old)
        el = OxmlElement(f"w:{side}")
        val, sz, color = spec
        el.set(qn("w:val"), val)
        el.set(qn("w:sz"), str(sz))
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), color)
        tcBorders.append(el)


def set_table_no_borders(table):
    tblPr = table._tbl.tblPr
    old = tblPr.find(qn("w:tblBorders"))
    if old is not None:
        tblPr.remove(old)
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '<w:top w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        '<w:left w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        '<w:bottom w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        '<w:right w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        '<w:insideH w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        '<w:insideV w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        "</w:tblBorders>"
    )
    tblPr.append(borders)


def add_equation_row(doc: Document, omml_elem: E._Element, eq_num: int, keep_with_next: bool = False):
    """
    Insert a borderless 3-column table holding the native editable OMML equation
    centered across the page with the consecutive equation number (eq_num) flush right.
    Total width = 9,050 dxa (~15.96 cm, matching A4 21.0 cm - 2 * 2.54 cm = 15.92 cm).
    """
    tbl = doc.add_table(rows=1, cols=3)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    set_table_no_borders(tbl)
    tblPr = tbl._tbl.tblPr
    tblLayout = OxmlElement("w:tblLayout")
    tblLayout.set(qn("w:type"), "fixed")
    tblPr.append(tblLayout)

    widths = (850, 7350, 850)
    tblGrid = tbl._tbl.tblGrid
    for ch in list(tblGrid):
        tblGrid.remove(ch)
    for w_dxa in widths:
        gc = OxmlElement("w:gridCol")
        gc.set(qn("w:w"), str(w_dxa))
        tblGrid.append(gc)

    tr = tbl.rows[0]
    trPr = tr._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:cantSplit"))

    for idx, (cell, w_dxa) in enumerate(zip(tr.cells, widths)):
        tcPr = cell._tc.get_or_add_tcPr()
        tcW = tcPr.find(qn("w:tcW"))
        if tcW is None:
            tcW = OxmlElement("w:tcW")
            tcPr.append(tcW)
        tcW.set(qn("w:w"), str(w_dxa))
        tcW.set(qn("w:type"), "dxa")
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        p = cell.paragraphs[0]
        if idx == 0:
            set_paragraph_format(p, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=1.0, space_before_pt=6, space_after_pt=6, keep_with_next=keep_with_next)
        elif idx == 1:
            set_paragraph_format(p, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.0, space_before_pt=6, space_after_pt=6, keep_with_next=keep_with_next)
            p._p.append(deepcopy(omml_elem))
        else:
            set_paragraph_format(p, align=WD_ALIGN_PARAGRAPH.RIGHT, line_spacing=1.0, space_before_pt=6, space_after_pt=6, keep_with_next=keep_with_next)
            r = p.add_run(f"({eq_num})")
            set_run_font(r, size_pt=12.0)


def add_three_line_table(doc: Document, tspec: dict):
    """
    Editable scientific table strictly WITHOUT vertical rules (VJES guidelines:
    'Please avoid using vertical rules. Place any table notes below the table body.').
    """
    rows_data = tspec["rows"]
    widths = tspec["widths"]
    center_cols = tspec.get("center_cols", set())
    part_b_left_cols = tspec.get("part_b_left_cols", set())
    nrows = len(rows_data)
    ncols = len(widths)
    is_dense = nrows >= 16

    p_cap = doc.add_paragraph()
    set_paragraph_format(
        p_cap,
        align=WD_ALIGN_PARAGRAPH.LEFT,
        line_spacing=1.5 if is_dense else 2.0,
        space_before_pt=0,
        space_after_pt=3 if is_dense else 4,
        keep_with_next=True,
    )
    r_lbl = p_cap.add_run(f"Table {tspec['num']}. ")
    set_run_font(r_lbl, size_pt=12.0, bold=True)
    add_formatted_runs(p_cap, tspec["title"], size_pt=12.0, base_bold=False)

    tbl = doc.add_table(rows=nrows, cols=ncols)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    set_table_no_borders(tbl)
    tblPr = tbl._tbl.tblPr
    tblLayout = OxmlElement("w:tblLayout")
    tblLayout.set(qn("w:type"), "fixed")
    tblPr.append(tblLayout)
    v_pad = "32" if is_dense else "55"
    tblCellMar = parse_xml(
        f'<w:tblCellMar {nsdecls("w")}>'
        f'<w:top w:w="{v_pad}" w:type="dxa"/><w:bottom w:w="{v_pad}" w:type="dxa"/>'
        '<w:left w:w="75" w:type="dxa"/><w:right w:w="75" w:type="dxa"/>'
        "</w:tblCellMar>"
    )
    tblPr.append(tblCellMar)

    tblGrid = tbl._tbl.tblGrid
    for ch in list(tblGrid):
        tblGrid.remove(ch)
    for w_dxa in widths:
        gc = OxmlElement("w:gridCol")
        gc.set(qn("w:w"), str(w_dxa))
        tblGrid.append(gc)

    in_part_b = False
    cell_font_pt = 9.2 if is_dense else 10.0
    cell_ls = 1.06 if is_dense else 1.15
    cell_sp = 0.7 if is_dense else 1.5
    for r_idx, row_vals in enumerate(rows_data):
        tr = tbl.rows[r_idx]
        trPr = tr._tr.get_or_add_trPr()
        trPr.append(OxmlElement("w:cantSplit"))
        is_hdr = r_idx == 0
        is_last = r_idx == nrows - 1
        is_part_row = (r_idx > 0) and (row_vals[0].startswith("Part ") or row_vals[0].startswith("Track "))
        if row_vals[0].startswith("Part B"):
            in_part_b = True
        elif is_part_row:
            in_part_b = False
        if is_hdr:
            trPr.append(OxmlElement("w:tblHeader"))

        # Merge full row for "Part A/B/C" or "Track 1/2" subheaders if remaining cells are empty
        if is_part_row and all(v == "" for v in row_vals[1:]):
            merged_cell = tr.cells[0]
            for c_m in range(1, ncols):
                merged_cell = merged_cell.merge(tr.cells[c_m])
            merged_cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            set_cell_borders(
                merged_cell,
                top=("single", 4, "555555"),
                bottom=("single", 4, "888888"),
                left=("none", 0, "auto"),
                right=("none", 0, "auto"),
            )
            p_m = merged_cell.paragraphs[0]
            set_paragraph_format(p_m, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=cell_ls, space_before_pt=1.0 if is_dense else 2.0, space_after_pt=1.0 if is_dense else 2.0)
            add_formatted_runs(p_m, row_vals[0], size_pt=cell_font_pt, base_bold=True, base_italic=True)
            continue

        for c_idx, (val, w_dxa) in enumerate(zip(row_vals, widths)):
            cell = tr.cells[c_idx]
            tcPr = cell._tc.get_or_add_tcPr()
            tcW = tcPr.find(qn("w:tcW"))
            if tcW is None:
                tcW = OxmlElement("w:tcW")
                tcPr.append(tcW)
            tcW.set(qn("w:w"), str(w_dxa))
            tcW.set(qn("w:type"), "dxa")
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER

            top_b = ("single", 10, "000000") if is_hdr else (("single", 4, "666666") if is_part_row else ("none", 0, "auto"))
            bot_b = ("single", 6, "000000") if is_hdr else (("single", 10, "000000") if is_last else (("single", 4, "888888") if is_part_row else ("none", 0, "auto")))
            set_cell_borders(cell, top=top_b, bottom=bot_b, left=("none", 0, "auto"), right=("none", 0, "auto"))

            p = cell.paragraphs[0]
            force_left = in_part_b and (not is_part_row) and (c_idx in part_b_left_cols)
            align = WD_ALIGN_PARAGRAPH.LEFT if force_left else (WD_ALIGN_PARAGRAPH.CENTER if (is_hdr or c_idx in center_cols) else WD_ALIGN_PARAGRAPH.LEFT)
            set_paragraph_format(p, align=align, line_spacing=cell_ls, space_before_pt=cell_sp, space_after_pt=cell_sp)
            add_formatted_runs(p, val, size_pt=cell_font_pt, base_bold=(is_hdr or is_part_row), base_italic=is_part_row)

    if tspec.get("note"):
        p_note = doc.add_paragraph()
        set_paragraph_format(p_note, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=1.15 if is_dense else 1.25, space_before_pt=2.5 if is_dense else 3, space_after_pt=4 if is_dense else 8)
        add_formatted_runs(p_note, tspec["note"], size_pt=9.2 if is_dense else 10.0, base_italic=True)


def inject_real_footnote(docx_path: Path, anchor_marker: str, footnote_text: str):
    """
    Inject a genuine OOXML Word footnote (word/footnotes.xml) anchored at the
    marker token on Page 1 so Word renders the Abbreviations footnote cleanly
    at the bottom of Page 1 per VJES Author Guidelines.
    """
    with zipfile.ZipFile(docx_path, "r") as zin:
        pkg = {n: zin.read(n) for n in zin.namelist()}

    doc_root = E.fromstring(pkg["word/document.xml"])
    found = False
    for r_el in doc_root.xpath(".//w:r", namespaces=NS):
        t_el = r_el.find(W + "t")
        if t_el is not None and t_el.text == anchor_marker:
            # Replace placeholder run with genuine w:footnoteReference
            t_el.getparent().remove(t_el)
            rpr = r_el.find(W + "rPr")
            if rpr is None:
                rpr = E.Element(W + "rPr")
                r_el.insert(0, rpr)
            E.SubElement(rpr, W + "vertAlign", {W + "val": "superscript"})
            E.SubElement(r_el, W + "footnoteReference", {W + "id": "1"})
            found = True
            break
    assert found, f"Footnote anchor {anchor_marker!r} not found in document.xml"
    pkg["word/document.xml"] = E.tostring(doc_root, xml_declaration=True, encoding="UTF-8", standalone=True)

    # Create word/footnotes.xml
    fn_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:footnotes xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        '<w:footnote w:type="separator" w:id="-1">'
        '<w:p><w:pPr><w:spacing w:after="0" w:line="240" w:lineRule="auto"/></w:pPr>'
        '<w:r><w:separator/></w:r></w:p></w:footnote>'
        '<w:footnote w:type="continuationSeparator" w:id="0">'
        '<w:p><w:pPr><w:spacing w:after="0" w:line="240" w:lineRule="auto"/></w:pPr>'
        '<w:r><w:continuationSeparator/></w:r></w:p></w:footnote>'
        '<w:footnote w:id="1">'
        '<w:p><w:pPr><w:spacing w:before="40" w:after="0" w:line="240" w:lineRule="auto"/>'
        '<w:suppressAutoHyphens/></w:pPr>'
        '<w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>'
        '<w:sz w:val="18"/><w:szCs w:val="18"/><w:vertAlign w:val="superscript"/></w:rPr>'
        '<w:footnoteRef/></w:r>'
        '<w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>'
        '<w:sz w:val="18"/><w:szCs w:val="18"/></w:rPr>'
        f'<w:t xml:space="preserve"> {footnote_text}</w:t></w:r>'
        '</w:p></w:footnote>'
        '</w:footnotes>'
    ).encode("utf-8")
    pkg["word/footnotes.xml"] = fn_xml

    # Register relationship in word/_rels/document.xml.rels
    rels_root = E.fromstring(pkg["word/_rels/document.xml.rels"])
    REL_NS = "{http://schemas.openxmlformats.org/package/2006/relationships}"
    if not any("footnotes.xml" in (el.get("Target") or "") for el in rels_root):
        E.SubElement(
            rels_root,
            REL_NS + "Relationship",
            {
                "Id": "rIdVjesFootnotes1",
                "Type": "http://schemas.openxmlformats.org/officeDocument/2006/relationships/footnotes",
                "Target": "footnotes.xml",
            },
        )
    pkg["word/_rels/document.xml.rels"] = E.tostring(rels_root, xml_declaration=True, encoding="UTF-8", standalone=True)

    # Register content type in [Content_Types].xml
    ct_root = E.fromstring(pkg["[Content_Types].xml"])
    CT_NS = "{http://schemas.openxmlformats.org/package/2006/content-types}"
    if not any(el.get("PartName") == "/word/footnotes.xml" for el in ct_root):
        E.SubElement(
            ct_root,
            CT_NS + "Override",
            {
                "PartName": "/word/footnotes.xml",
                "ContentType": "application/vnd.openxmlformats-officedocument.wordprocessingml.footnotes+xml",
            },
        )
    pkg["[Content_Types].xml"] = E.tostring(ct_root, xml_declaration=True, encoding="UTF-8", standalone=True)

    with zipfile.ZipFile(docx_path, "w", zipfile.ZIP_DEFLATED) as zout:
        for k, v in pkg.items():
            zout.writestr(k, v)


def verify_scientific_integrity(fig_dir: Path | None = None):
    """Verify 1-to-1 citation parity, alphabetical order, consecutive Figs/Tables/Eqs, and no Vietnamese leakage."""
    figures_root = Path(fig_dir) if fig_dir is not None else FIG_DIR
    # Collect full body + table text
    body_chunks = [ABSTRACT, KEYWORDS]
    eq_nums_seen = []
    for _sec_title, subsecs in SECTIONS:
        for _sub_title, items in subsecs:
            for item in items:
                if isinstance(item, tuple) and item[0] == "EQ":
                    eq_nums_seen.append(item[1])
                else:
                    body_chunks.append(item)
    for t in TABLES:
        body_chunks.append(t["title"])
        body_chunks.append(t.get("note", ""))
        for row in t["rows"]:
            body_chunks.extend(row)
    full_text = "\n".join(body_chunks)

    # 1. Check equations 1..10
    assert eq_nums_seen == list(range(1, 11)), f"Equation sequence mismatch: {eq_nums_seen}"

    # 2. Check all references have 1-to-1 cite keys and are cited in body/tables
    assert len(REFERENCES) == len(REFERENCE_CITE_KEYS), (
        f"REFERENCES ({len(REFERENCES)}) vs REFERENCE_CITE_KEYS ({len(REFERENCE_CITE_KEYS)}) count mismatch"
    )
    missing_cites = []
    for key in REFERENCE_CITE_KEYS:
        # Match either "(... key ...)" or narrative "Author (Year)"
        author_part, year_part = key.rsplit(", ", 1)
        pat_paren = re.escape(key)
        pat_narr = re.escape(author_part) + r"\s*\(" + re.escape(year_part) + r"\)"
        if not (re.search(pat_paren, full_text) or re.search(pat_narr, full_text)):
            missing_cites.append(key)
    assert not missing_cites, f"Uncited references in list: {missing_cites}"

    # 3. Check strictly alphabetical reference list (VJES/Harvard: surname, single-author before multi-author, then initials)
    def _harvard_ref_key(ref_str: str) -> tuple[str, int, str]:
        surname = ref_str.split(",")[0].lower().strip()
        is_single = bool(
            re.match(r"^[^,]+,\s*(?:[A-Z]\.(?:-[A-Z]\.)*)+\s*,\s*(?:19|20)\d{2}\b", ref_str)
            or re.match(r"^[^,]+,\s*(?:19|20)\d{2}\b", ref_str)
        )
        second_part = ref_str.split(",")[1].lower().strip() if "," in ref_str else ""
        return (surname, 0 if is_single else 1, second_part)

    for i in range(len(REFERENCES) - 1):
        ka = _harvard_ref_key(REFERENCES[i])
        kb = _harvard_ref_key(REFERENCES[i + 1])
        assert ka <= kb, f"References out of VJES/Harvard order: {ka!r} > {kb!r}"

    # 4. Check all 11 Figures and 9 Tables are cited in prose
    prose_only = "\n".join(
        item for _, subsecs in SECTIONS for _, items in subsecs for item in items if isinstance(item, str)
    )
    for fnum in range(1, 12):
        assert re.search(rf"\bFig\.\s*{fnum}(?:[a-f]|\b)", prose_only), f"Fig. {fnum} not cited in main text!"
        fig_jpg = figures_root / f"Figure {fnum}.jpg"
        assert fig_jpg.exists(), f"Missing separate figure file: {fig_jpg}"
    for tnum in range(1, 10):
        assert re.search(rf"\bTable\s+{tnum}\b", prose_only), f"Table {tnum} not cited in main text!"

    # 5. Check zero Vietnamese diacritics leaked into English manuscript
    vn_chars = re.findall(r"[ăâđêôơưàáảãạằắẳẵặầấẩẫậèéẻẽẹềếểễệìíỉĩịòóỏõọồốổỗộờớởỡợùúủũụừứửữựỳýỷỹỵ]", prose_only, flags=re.I)
    assert not vn_chars, f"Vietnamese characters detected in English prose: {set(vn_chars)}"

    # 6. Check in-text parenthetical citation groups are strictly alphabetical then chronological
    for m in re.finditer(r"\([^()]*\b(?:19|20)\d{2}\b[^()]*\)", full_text):
        grp = m.group(0)
        if ";" in grp:
            parts = [p.strip() for p in grp[1:-1].split(";")]
            cites = [p for p in parts if re.search(r"(?:19|20)\d{2}[a-z]?$", p)]
            if len(cites) >= 2:
                keys = []
                for c in cites:
                    cm = re.match(r"^([A-Za-z][A-Za-z\s.\-']+?)(?:\s+et al\.?)?,?\s*((?:19|20)\d{2})", c)
                    if cm:
                        keys.append((cm.group(1).strip().lower(), int(cm.group(2))))
                assert keys == sorted(keys), f"Out-of-order parenthetical citation group: {grp}"

    # 7. Check zero stray inline markup characters (incl. Markdown backticks) across body, tables, captions
    all_markup_chunks = list(body_chunks) + [desc for _, desc in FIGURE_CAPTIONS]
    for ch in all_markup_chunks:
        stripped = TOKEN_RE.sub("", ch)
        bad = [c for c in ("*", "^", "`") if c in stripped]
        if re.search(r"~[A-Za-z]", stripped):
            bad.append("~alpha")
        assert not bad, f"Stray inline markup {bad} in: {ch[:120]!r}"

    # 8. Regression checks against stale over-claims and dropped finalized-thesis anchors
    prose_low = prose_only.lower()
    for stale in ("scientifically telling", "precision reversal", "crucially", "global 30 m hand"):
        assert stale not in prose_low, f"Stale phrase still present in body prose: {stale!r}"
    for anchor in ("913,522", "3,079.03", "41348477", "Q*~mean~", "ST_Within", "15 × 15", "0.12 mm"):
        assert anchor in prose_only, f"Missing finalized-thesis anchor in body prose: {anchor!r}"

    n_refs = len(REFERENCES)
    print(f"[INTEGRITY AUDIT OK] {n_refs}/{n_refs} refs cited & Harvard-alphabetized, parenthetical groups ordered, 10/10 OMML eqs, 11/11 Figs & 9/9 Tables verified, 0 stray markup/backticks, 0 stale claims, 7/7 anchors present, 0 VN leakage.")


def build_main_manuscript(
    out_dir: Path | None = None,
    fig_dir: Path | None = None,
    omml_xml: Path | None = None,
) -> Path:
    target_out = Path(out_dir) if out_dir is not None else OUT_DIR
    target_figs = Path(fig_dir) if fig_dir is not None else FIG_DIR
    target_out.mkdir(parents=True, exist_ok=True)
    verify_scientific_integrity(target_figs)
    eq_map = extract_thesis_omml_equations(omml_xml)

    doc = Document()

    # Configure Normal style: Times New Roman 12 pt, double spacing, left-aligned, no hyphenation
    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(12.0)
    normal.font.color.rgb = RGBColor(0, 0, 0)
    normal.paragraph_format.line_spacing = 2.0
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.space_after = Pt(0)
    normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    nppr = normal.element.get_or_add_pPr()
    if nppr.find(qn("w:suppressAutoHyphens")) is None:
        nppr.append(OxmlElement("w:suppressAutoHyphens"))

    # A4 page setup with wide margins (>= 2.5 cm -> 2.54 cm = 1 inch)
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(2.54)
    sec.bottom_margin = Cm(2.54)
    sec.left_margin = Cm(2.54)
    sec.right_margin = Cm(2.54)
    add_page_number_footer(sec)

    # ==================== TITLE PAGE (TITLE, AUTHORS, AFFILIATIONS, ABSTRACT, KEYWORDS, FOOTNOTE) ====================
    p_tit = doc.add_paragraph()
    set_paragraph_format(p_tit, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=2.0, space_before_pt=0, space_after_pt=4)
    rt = p_tit.add_run(TITLE)
    set_run_font(rt, size_pt=12.0, bold=True)

    p_auth = doc.add_paragraph()
    set_paragraph_format(p_auth, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=2.0, space_before_pt=0, space_after_pt=2)
    for i, (nm, sup_tag) in enumerate(AUTHORS):
        if i > 0:
            rc = p_auth.add_run(", ")
            set_run_font(rc, size_pt=12.0)
        rn = p_auth.add_run(nm)
        set_run_font(rn, size_pt=12.0)
        rs = p_auth.add_run(sup_tag)
        set_run_font(rs, size_pt=12.0, sup=True)

    for aff_num, aff_txt in AFFILIATIONS:
        p_aff = doc.add_paragraph()
        set_paragraph_format(p_aff, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=2.0, space_before_pt=0, space_after_pt=0)
        r1 = p_aff.add_run(aff_num)
        set_run_font(r1, size_pt=12.0, sup=True)
        r2 = p_aff.add_run(" " + aff_txt)
        set_run_font(r2, size_pt=12.0, italic=True)

    p_corr = doc.add_paragraph()
    set_paragraph_format(p_corr, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=2.0, space_before_pt=0, space_after_pt=4)
    add_formatted_runs(p_corr, CORRESPONDING_LINE, size_pt=12.0)

    p_abs_h = doc.add_paragraph()
    set_paragraph_format(p_abs_h, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=2.0, space_before_pt=2, space_after_pt=0, keep_with_next=True)
    rah = p_abs_h.add_run("Abstract")
    set_run_font(rah, size_pt=12.0, bold=True)

    p_abs = doc.add_paragraph()
    set_paragraph_format(p_abs, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=2.0, first_line_cm=0.65)
    add_formatted_runs(p_abs, ABSTRACT, size_pt=12.0)

    p_kw = doc.add_paragraph()
    set_paragraph_format(p_kw, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=2.0, space_before_pt=4, space_after_pt=0)
    rkl = p_kw.add_run("Keywords: ")
    set_run_font(rkl, size_pt=12.0, bold=True, italic=True)
    rkv = p_kw.add_run(KEYWORDS)
    set_run_font(rkv, size_pt=12.0, italic=True)

    doc.add_page_break()

    # ==================== NUMBERED SECTIONS (1..6) ====================
    for sec_title, subsecs in SECTIONS:
        p_h1 = doc.add_paragraph()
        set_paragraph_format(p_h1, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=2.0, space_before_pt=8, space_after_pt=0, keep_with_next=True)
        r_h1 = p_h1.add_run(sec_title)
        set_run_font(r_h1, size_pt=12.0, bold=True)

        for sub_title, items in subsecs:
            if sub_title:
                p_h2 = doc.add_paragraph()
                set_paragraph_format(p_h2, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=2.0, space_before_pt=4, space_after_pt=0, keep_with_next=True)
                r_h2 = p_h2.add_run(sub_title)
                set_run_font(r_h2, size_pt=12.0, bold=True, italic=True)

            for item in items:
                if isinstance(item, tuple) and item[0] == "EQ":
                    # Keep grouped momentum/mass equations (5)-(7) and metric pairs (9)-(10) together
                    kwn = item[1] in (5, 6, 9)
                    add_equation_row(doc, eq_map[item[1]], item[1], keep_with_next=kwn)
                else:
                    p_body = doc.add_paragraph()
                    indent_cm = 0.0 if item.startswith("where ") else 0.65
                    set_paragraph_format(p_body, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=2.0, first_line_cm=indent_cm)
                    add_formatted_runs(p_body, item, size_pt=12.0)

    # ==================== UNNUMBERED BACK-MATTER DISCLOSURES ====================
    for hdr_txt, body_txt in [
        ("Acknowledgments", ACKNOWLEDGMENTS),
        ("Author contributions", AUTHOR_CONTRIBUTIONS),
        ("Conflict of interest", CONFLICT_OF_INTEREST),
        ("Data availability", DATA_AVAILABILITY),
    ]:
        p_bh = doc.add_paragraph()
        set_paragraph_format(p_bh, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=2.0, space_before_pt=8, space_after_pt=0, keep_with_next=True)
        rbh = p_bh.add_run(hdr_txt)
        set_run_font(rbh, size_pt=12.0, bold=True)

        p_bt = doc.add_paragraph()
        set_paragraph_format(p_bt, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=2.0, first_line_cm=0.65)
        add_formatted_runs(p_bt, body_txt, size_pt=12.0)

    # ==================== REFERENCES (ALPHABETICAL, NO NUMBERS, DOUBLE-SPACED) ====================
    doc.add_page_break()
    p_ref_h = doc.add_paragraph()
    set_paragraph_format(p_ref_h, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=2.0, space_before_pt=0, space_after_pt=6, keep_with_next=True)
    rrh = p_ref_h.add_run("References")
    set_run_font(rrh, size_pt=12.0, bold=True)

    for ref_txt in REFERENCES:
        p_r = doc.add_paragraph()
        # Double line spacing within and double line space (12 pt after) between references per VJES guidelines;
        # keep_together=True ensures no reference or URL splits mid-entry across a page boundary.
        set_paragraph_format(p_r, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=2.0, hanging_cm=0.75, space_after_pt=12.0, keep_together=True)
        rr = p_r.add_run(ref_txt)
        set_run_font(rr, size_pt=12.0)

    # ==================== TABLES (SEPARATE SHEETS AT END, NO VERTICAL RULES) ====================
    doc.add_page_break()
    p_tbl_h = doc.add_paragraph()
    set_paragraph_format(p_tbl_h, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=2.0, space_before_pt=0, space_after_pt=4, keep_with_next=True)
    rth = p_tbl_h.add_run("TABLES")
    set_run_font(rth, size_pt=12.0, bold=True)

    for idx_t, tspec in enumerate(TABLES):
        if idx_t > 0:
            doc.add_page_break()
        add_three_line_table(doc, tspec)

    # ==================== FIGURE CAPTIONS (SEPARATE PAGE AT END, MATCHING EXAMPLE-FOR-VJES) ====================
    doc.add_page_break()
    p_fc_h = doc.add_paragraph()
    set_paragraph_format(p_fc_h, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=2.0, space_before_pt=0, space_after_pt=6, keep_with_next=True)
    rfch = p_fc_h.add_run("FIGURE CAPTIONS")
    set_run_font(rfch, size_pt=12.0, bold=True)

    for fig_lbl, fig_desc in FIGURE_CAPTIONS:
        p_fc = doc.add_paragraph()
        set_paragraph_format(p_fc, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=2.0, space_after_pt=6.0)
        rfl = p_fc.add_run(fig_lbl + " ")
        set_run_font(rfl, size_pt=12.0, bold=True)
        add_formatted_runs(p_fc, fig_desc, size_pt=12.0)

    out_docx = target_out / "text-Vo_et_al_2026_VJES.docx"
    doc.save(out_docx)
    inject_real_footnote(out_docx, "__VJES_FN_ABBREV__", ABBREV_FOOTNOTE)
    print(f"[DOCX OK] Built VJES manuscript: {out_docx}")
    return out_docx


def build_cover_letter_and_checklist(out_dir: Path | None = None) -> Path:
    target_out = Path(out_dir) if out_dir is not None else OUT_DIR
    target_out.mkdir(parents=True, exist_ok=True)
    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = sec.bottom_margin = Cm(2.0)
    sec.left_margin = sec.right_margin = Cm(2.54)

    def add_p(txt: str, bold: bool = False, align=WD_ALIGN_PARAGRAPH.LEFT, sa: float = 4.5, ls: float = 1.2):
        p = doc.add_paragraph()
        set_paragraph_format(p, align=align, line_spacing=ls, space_after_pt=sa)
        r = p.add_run(txt)
        set_run_font(r, size_pt=10.5, bold=bold)
        return p

    add_p("COVER LETTER AND SUBMISSION CHECKLIST", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, sa=8)
    add_p("To: Editor-in-Chief, Vietnam Journal of Earth Sciences (VJES)", bold=True, sa=2)
    add_p("Date: December 23, 2026", sa=5)
    add_p("Dear Editor-in-Chief,", sa=4)
    add_p(
        f"We are pleased to submit our original research manuscript entitled \"{TITLE}\" "
        "by Ta-Phong Vo, Minh-Cuong Ha, and Tich-Phuc Hoang for consideration for publication "
        "in Vietnam Journal of Earth Sciences."
    )
    add_p(
        "This study addresses a key methodological challenge in coastal flood hazard modeling "
        "in data-scarce regions of Vietnam: open global Digital Elevation Models (such as "
        "Copernicus DEM GLO-30) omit submerged river bathymetry, while unconstrained channel "
        "burning risks distorting hydraulic diversion structures and breaching coastal solver "
        "masks. We introduce a geometry- and structure-constrained raised-cosine bathymetric "
        "correction workflow coupled with the GPU-accelerated 2D Shallow Water Equations solver "
        "BG_Flood at 30 m resolution, packaged into a standardized OGC GeoPackage "
        "(PhuYen_Flood_BGFlood_2021.gpkg) with open-source configuration scripts "
        "(https://github.com/FengProfessor/PhuYen-BGFlood-Bathymetry), benchmarked on synthetic "
        "channels, and validated across Phu Yen Province during the November 26–30, 2021 extreme "
        "flood along two complementary tracks: author-processed Sentinel-1A SAR imagery "
        "(including 30 m D8 HAND ≤ 15 m mountain-shadow filtering diagnostics, achieving "
        "42.63–42.93% full-swath CSI and 62.85–62.91% lowland Precision) and published field "
        "benchmarks (a 109-point GPS/RTK flood map and 20 surveyed flood-mark records)."
    )
    add_p(
        "Submission Declaration: We confirm that this manuscript is original, has not been "
        "published previously (other than as part of an academic undergraduate thesis), is not "
        "under consideration by any other journal, and has been approved by all co-authors. "
        "The authors declare no conflicts of interest."
    )
    add_p(
        "Color Artwork & Permissions Declaration: Figures 1–11 (and Tables 1–9) are original works by the authors "
        "built solely from cited open-access public datasets (requiring no third-party copyright "
        "permissions), supplied as separate 500 dpi JPEG files (Arial font, print-sized to "
        "≤18.0 × 23.5 cm), and intended for color reproduction online (free of charge) and in "
        "color (or grayscale per journal print policy) in print."
    )

    add_p("Suggested Potential Referees (5 Required by VJES Guidelines — Please Complete Before Uploading):", bold=True, sa=3)
    ref_tbl = doc.add_table(rows=6, cols=4)
    ref_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_no_borders(ref_tbl)
    headers = ["No.", "Full Name & Title", "Affiliation & Postal Address", "E-mail Address"]
    col_ws = (600, 2300, 3850, 2300)
    for r_i in range(6):
        tr = ref_tbl.rows[r_i]
        for c_i, w_d in enumerate(col_ws):
            cell = tr.cells[c_i]
            tcPr = cell._tc.get_or_add_tcPr()
            tcW = OxmlElement("w:tcW")
            tcW.set(qn("w:w"), str(w_d))
            tcW.set(qn("w:type"), "dxa")
            tcPr.append(tcW)
            top_b = ("single", 8, "000000") if r_i == 0 else ("none", 0, "auto")
            bot_b = ("single", 6, "000000") if r_i == 0 else (("single", 8, "000000") if r_i == 5 else ("single", 4, "CCCCCC"))
            set_cell_borders(cell, top=top_b, bottom=bot_b, left=("none", 0, "auto"), right=("none", 0, "auto"))
            p = cell.paragraphs[0]
            set_paragraph_format(p, align=WD_ALIGN_PARAGRAPH.CENTER if c_i == 0 else WD_ALIGN_PARAGRAPH.LEFT, line_spacing=1.12, space_before_pt=1.5, space_after_pt=1.5)
            txt = headers[c_i] if r_i == 0 else (str(r_i) if c_i == 0 else "[To be filled by author]")
            r = p.add_run(txt)
            set_run_font(r, size_pt=10.0, bold=(r_i == 0))

    add_p("", sa=2, ls=1.0)
    add_p("Sincerely,", sa=1.5)
    add_p("Minh-Cuong Ha (Corresponding author, on behalf of Ta-Phong Vo, Minh-Cuong Ha, and Tich-Phuc Hoang)", bold=True, sa=1.5)
    add_p("School of Aerospace Engineering, VNU University of Engineering and Technology, 144 Xuan Thuy, Cau Giay, Hanoi, Vietnam", sa=1.5)
    add_p("E-mail: cuonghm@vnu.edu.vn", sa=0)

    out_cl = target_out / "Cover_Letter_and_Submission_Checklist.docx"
    doc.save(out_cl)
    print(f"[DOCX OK] Built cover letter & referee template: {out_cl}")
    return out_cl


def package_submission_zip(out_dir: Path, fig_dir: Path) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    zip_path = out_dir / "vjes_manuscript_bundle.zip"
    docx_path = out_dir / "text-Vo_et_al_2026_VJES.docx"
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(docx_path, arcname=f"vjes_manuscript_bundle/{docx_path.name}")
        for fnum in range(1, 12):
            fig_p = fig_dir / f"Figure {fnum}.jpg"
            zf.write(fig_p, arcname=f"vjes_manuscript_bundle/{fig_p.name}")
    print(f"[ZIP OK] Packaged submission bundle: {zip_path} ({zip_path.stat().st_size / (1024*1024):.2f} MB)")
    return zip_path


def main():
    parser = argparse.ArgumentParser(description="Build VJES manuscript DOCX and cover letter.")
    parser.add_argument("--output-dir", type=Path, default=OUT_DIR, help="Output directory for generated DOCX files.")
    parser.add_argument("--figures-dir", type=Path, default=FIG_DIR, help="Directory containing Figure 1..11.jpg.")
    parser.add_argument("--omml-xml", type=Path, default=OMML_XML, help="Path to standalone OMML equations XML.")
    parser.add_argument("--zip", action="store_true", help="Also package DOCX + Figures into vjes_manuscript_bundle.zip.")
    args = parser.parse_args()

    build_main_manuscript(out_dir=args.output_dir, fig_dir=args.figures_dir, omml_xml=args.omml_xml)
    build_cover_letter_and_checklist(out_dir=args.output_dir)
    if args.zip:
        package_submission_zip(out_dir=args.output_dir, fig_dir=args.figures_dir)


if __name__ == "__main__":
    main()
