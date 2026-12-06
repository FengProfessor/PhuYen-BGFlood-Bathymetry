# -*- coding: utf-8 -*-
"""
Xây dựng Đồ án tốt nghiệp hoàn chỉnh theo thể thức chuẩn ĐHQGHN – ĐH Công nghệ (VNU-UET):
- Hỗ trợ `--mode phuc` (bản gọn tiêu chuẩn) hoặc `--mode cuong` (bản mở rộng kèm phân tích phơi nhiễm).
- Cho phép truyền `--figures-dir` và `--output-dir` để dựng độc lập từ thư mục hình ảnh của bạn.
- Thể thức OOXML chuẩn:
  1) Căn đều Justify (`jc="both"`) cho style Normal và toàn bộ văn xuôi.
  2) Hai trang bìa chuẩn VNU-UET (`Hà Nội - 2026`).
  3) Bảng chữ ký 2 cột ẩn viền ở LỜI CAM ĐOAN.
  4) Bảng Danh mục từ viết tắt ẩn viền (`HAND`, `IL`, `CL`, `RTK`, ...).
  5) Đánh số công thức OMML `(1)..(10)` căn giữa, số thứ tự sát lề phải bằng bảng 3 cột ẩn viền.
  6) Nhúng trích dẫn IEEE thật của Word (`w:citation` + `customXml/item1.xml` 24 nguồn mở + `w:bibliography`).
"""
from __future__ import annotations

import argparse
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import re
import sys
import uuid
import zipfile

from docx import Document
from docx.shared import Cm
from lxml import etree as E
from PIL import Image as PILImage

from chap1 import (
    LOI_CAM_DOAN,
    LOI_CAM_ON,
    ABBREV_ROWS,
    get_tom_tat,
    get_mo_dau,
    CHUONG_1_BEFORE_FIG1_1,
    CHUONG_1_AFTER_FIG1_1_TO_EQ1,
    CHUONG_1_PART2,
)
from chap2 import (
    SEC_2_1_INTRO,
    get_sec_2_1_after_fig,
    SEC_2_2_INTRO,
    SEC_2_2_1,
    SEC_2_2_2,
    SEC_2_2_3,
    SEC_2_3_INTRO,
    SEC_2_3_1,
    SEC_2_3_2_BEFORE_EQ10,
    SEC_2_3_2_AFTER_EQ10_BEFORE_FIG,
    SEC_2_3_2_AFTER_FIG,
    SEC_2_3_3_SYNTHETIC,
    TAB_R3_EQVOL,
    SEC_2_3_3_AFTER_TAB,
    SEC_2_4_1,
    get_sec_2_4_2,
)
from chap3 import build_chap3_and_conclusion
from sources_open_access import OPEN_ACCESS_SOURCES

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent
FIG_DIR = ROOT / "figures"
OUT_DIR = ROOT / "output"

SOURCE_TEMPLATE = ROOT / "templates" / "uet_thesis_template.docx"

NS = {
    "w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
    "m": "http://schemas.openxmlformats.org/officeDocument/2006/math",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "wp": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
}
W = "{" + NS["w"] + "}"
M = "{" + NS["m"] + "}"
R = "{" + NS["r"] + "}"
REL = "{http://schemas.openxmlformats.org/package/2006/relationships}"
XML_SPACE = "{http://www.w3.org/XML/1998/namespace}space"

SINGLE_COMPACT_PNGS = {
    "ch3_ban_do_nham_manning_30m.png",
    "ch3_zoom_van_toc_tuyhoa_102h.png",
    "ch3_zoom_luu_luong_don_vi_tuyhoa_102h.png",
    "ch3_ban_do_do_sau_toan_mien_102h.png",
    "ch3_zoom_do_sau_dong_bang_tuyhoa_102h.png",
    "ch3_ban_do_ngap_dancu_caytrong_tuyhoa.png",
    "ch3_ban_do_4cap_canh_bao_lu_lut.png",
}
PANEL_2X2_PNGS = {
    "ch3_bon_lop_mat_dem_dau_vao.png",
    "ch3_dien_bien_lan_truyen_lu_4moc.png",
}


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def accept_revisions_clean(elem: E._Element) -> E._Element:
    """Chấp nhận sạch mọi vết Track Changes (w:ins, w:del, *Change) và gỡ bỏ comment markers trên bản sao XML trong bộ nhớ."""
    node = deepcopy(elem)
    # 1. Xóa hoàn toàn các phần tử bị xóa w:del và comment markers
    rm_tags = {
        W + "del",
        W + "pPrChange",
        W + "rPrChange",
        W + "tblPrChange",
        W + "tblGridChange",
        W + "trPrChange",
        W + "tcPrChange",
        W + "sectPrChange",
        W + "commentRangeStart",
        W + "commentRangeEnd",
        W + "commentReference",
    }
    for bad in list(node.iter()):
        if bad.tag in rm_tags and bad.getparent() is not None:
            bad.getparent().remove(bad)

    # 2. Mở gói w:ins: nếu nằm trong w:rPr hoặc w:pPr hoặc w:trPr thì xóa thẻ đánh dấu rỗng; nếu bọc các w:r thì đẩy con ra ngoài
    for ins in list(node.xpath(".//w:ins", namespaces=NS)):
        parent = ins.getparent()
        if parent is None:
            continue
        if len(ins) == 0:
            parent.remove(ins)
        else:
            idx = list(parent).index(ins)
            for offset, ch in enumerate(list(ins)):
                parent.insert(idx + offset, ch)
            parent.remove(ins)
    return node


def build_stage_for_mode(mode: str) -> dict:
    assert mode in ("phuc", "cuong")
    include_exposure = mode == "cuong"

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    stage_docx = OUT_DIR / f"stage_{mode}_build.docx"
    target_docx = OUT_DIR / (
        "Do_an_Vo_Ta_Phong_Ban_Gon_Theo_Thay_Phuc_20261126_HAND.docx"
        if mode == "phuc"
        else "Do_an_Vo_Ta_Phong_Ban_Co_Anh_Huong_Hoi_Thay_Cuong_20261126_HAND.docx"
    )
    manifest_json = OUT_DIR / f"build_manifest_{mode}.json"

    sha_tpl_before = sha256(SOURCE_TEMPLATE)

    with zipfile.ZipFile(SOURCE_TEMPLATE, "r") as z:
        package = {name: z.read(name) for name in z.namelist()}

    PPR_ORDER = [
        "pStyle", "keepNext", "keepLines", "pageBreakBefore", "framePr", "widowControl",
        "numPr", "suppressLineNumbers", "pBdr", "shd", "tabs", "suppressAutoHyphens",
        "kinsoku", "wordWrap", "overflowPunct", "topLinePunct", "autoSpaceDE", "autoSpaceDN",
        "bidi", "adjustRightInd", "snapToGrid", "spacing", "ind", "contextualSpacing",
        "mirrorIndents", "suppressOverlap", "jc", "textDirection", "textAlignment",
        "textboxTightWrap", "outlineLvl", "divId", "cnfStyle", "rPr", "sectPr",
    ]
    RPR_ORDER = [
        "rStyle", "rFonts", "b", "bCs", "i", "iCs", "caps", "smallCaps", "strike", "dstrike",
        "outline", "shadow", "emboss", "imprint", "noProof", "snapToGrid", "vanish", "webHidden",
        "color", "spacing", "w", "kern", "position", "sz", "szCs", "highlight", "u", "effect",
        "bdr", "shd", "fitText", "vertAlign", "rtl", "cs", "em", "lang", "eastAsianLayout",
        "specVanish", "oMath",
    ]
    TBLPR_ORDER = [
        "tblStyle", "tblpPr", "tblOverlap", "bidiVisual", "tblStyleRowBandSize", "tblStyleColBandSize",
        "tblW", "jc", "tblCellSpacing", "tblInd", "tblBorders", "shd", "tblLayout", "tblCellMar",
        "tblLook", "tblCaption", "tblDescription",
    ]
    TCPR_ORDER = [
        "cnfStyle", "tcW", "gridSpan", "hMerge", "vMerge", "tcBorders", "shd", "noWrap",
        "tcMar", "textDirection", "tcFitText", "vAlign", "hideMark",
    ]

    def insert_schema_ordered(parent: E._Element, new_el: E._Element, order_list: list[str]) -> E._Element:
        local_name = new_el.tag.split("}")[-1]
        for old_c in list(parent.findall(new_el.tag)):
            parent.remove(old_c)
        target_rank = order_list.index(local_name) if local_name in order_list else len(order_list)
        for idx_c, ch in enumerate(list(parent)):
            ch_local = ch.tag.split("}")[-1]
            ch_rank = order_list.index(ch_local) if ch_local in order_list else len(order_list)
            if ch_rank > target_rank:
                parent.insert(idx_c, new_el)
                return new_el
        parent.append(new_el)
        return new_el

    def set_ordered_child(parent: E._Element, order_list: list[str], tag_local: str, attrib: dict | None = None) -> E._Element:
        el = E.Element(W + tag_local, attrib or {})
        return insert_schema_ordered(parent, el, order_list)

    # Cập nhật style Normal trong word/styles.xml sang căn đều Justify (jc="both"), đồng thời khóa Heading1/2/3 ở jc="left" để tiêu đề nhiều dòng không bị kéo giãn khoảng trắng
    styles_root = E.fromstring(package["word/styles.xml"])
    for st in styles_root.findall("w:style", NS):
        sid = st.get(W + "styleId")
        if sid == "Normal":
            st_ppr = st.find("w:pPr", NS)
            if st_ppr is None:
                st_ppr = E.SubElement(st, W + "pPr")
            set_ordered_child(st_ppr, PPR_ORDER, "widowControl")
            set_ordered_child(st_ppr, PPR_ORDER, "jc", {W + "val": "both"})
        elif sid in ("Heading1", "Heading2", "Heading3"):
            st_ppr = st.find("w:pPr", NS)
            if st_ppr is None:
                st_ppr = E.SubElement(st, W + "pPr")
            set_ordered_child(st_ppr, PPR_ORDER, "jc", {W + "val": "left"})
            if sid == "Heading1":
                set_ordered_child(st_ppr, PPR_ORDER, "spacing", {W + "before": "120", W + "after": "160", W + "line": "240", W + "lineRule": "auto"})
            st_rpr = st.find("w:rPr", NS)
            if st_rpr is None:
                st_rpr = E.SubElement(st, W + "rPr")
            set_ordered_child(st_rpr, RPR_ORDER, "b")
            set_ordered_child(st_rpr, RPR_ORDER, "bCs")
            if sid == "Heading1":
                set_ordered_child(st_rpr, RPR_ORDER, "sz", {W + "val": "32"})
                set_ordered_child(st_rpr, RPR_ORDER, "szCs", {W + "val": "32"})
        elif sid == "TableofFigures":
            st_ppr = st.find("w:pPr", NS)
            if st_ppr is None:
                st_ppr = E.SubElement(st, W + "pPr")
            tabs_el = set_ordered_child(st_ppr, PPR_ORDER, "tabs")
            E.SubElement(tabs_el, W + "tab", {W + "val": "right", W + "leader": "dot", W + "pos": "9071"})
            set_ordered_child(st_ppr, PPR_ORDER, "spacing", {W + "before": "0", W + "after": "0", W + "line": "218", W + "lineRule": "auto"})
            set_ordered_child(st_ppr, PPR_ORDER, "ind", {W + "left": "0", W + "right": "560", W + "firstLine": "0"})
            set_ordered_child(st_ppr, PPR_ORDER, "jc", {W + "val": "left"})
        elif sid == "TOC1":
            st_ppr = st.find("w:pPr", NS)
            if st_ppr is None:
                st_ppr = E.SubElement(st, W + "pPr")
            tabs_el = set_ordered_child(st_ppr, PPR_ORDER, "tabs")
            E.SubElement(tabs_el, W + "tab", {W + "val": "right", W + "leader": "dot", W + "pos": "9071"})
            set_ordered_child(st_ppr, PPR_ORDER, "spacing", {W + "before": "60", W + "after": "20", W + "line": "252", W + "lineRule": "auto"})
            set_ordered_child(st_ppr, PPR_ORDER, "ind", {W + "left": "0", W + "right": "560", W + "firstLine": "0"})
            set_ordered_child(st_ppr, PPR_ORDER, "jc", {W + "val": "left"})
            st_rpr = st.find("w:rPr", NS)
            if st_rpr is None:
                st_rpr = E.SubElement(st, W + "rPr")
            set_ordered_child(st_rpr, RPR_ORDER, "b")
            set_ordered_child(st_rpr, RPR_ORDER, "bCs")
        elif sid in ("TOC2", "TOC3"):
            st_ppr = st.find("w:pPr", NS)
            if st_ppr is None:
                st_ppr = E.SubElement(st, W + "pPr")
            tabs_el = set_ordered_child(st_ppr, PPR_ORDER, "tabs")
            E.SubElement(tabs_el, W + "tab", {W + "val": "right", W + "leader": "dot", W + "pos": "9071"})
            set_ordered_child(st_ppr, PPR_ORDER, "jc", {W + "val": "left"})
            set_ordered_child(st_ppr, PPR_ORDER, "ind", {W + "left": ("510" if sid == "TOC3" else "260"), W + "right": "560", W + "firstLine": "0"})
            st_rpr = st.find("w:rPr", NS)
            if st_rpr is None:
                st_rpr = E.SubElement(st, W + "rPr")
            set_ordered_child(st_rpr, RPR_ORDER, "b", {W + "val": "0"})
            set_ordered_child(st_rpr, RPR_ORDER, "bCs", {W + "val": "0"})
    package["word/styles.xml"] = E.tostring(styles_root, xml_declaration=True, encoding="UTF-8", standalone=True)

    doc = E.fromstring(package["word/document.xml"])
    rels = E.fromstring(package["word/_rels/document.xml.rels"])
    body = doc.find("w:body", NS)
    original = list(body)
    paras = doc.xpath(".//w:body//w:p", namespaces=NS)
    index = {p_el: i for i, p_el in enumerate(paras)}
    first_idx = {}
    for el in original:
        children = [el] if el.tag == W + "p" else el.xpath(".//w:p", namespaces=NS)
        if children:
            first_idx[el] = index[children[0]]

    result: list[E._Element] = []

    def text(el) -> str:
        return "".join(el.xpath(".//w:t/text()", namespaces=NS))

    def set_text_justified(el, value: str) -> None:
        rpr = el.find("w:r/w:rPr", NS)
        ppr = el.find("w:pPr", NS)
        if ppr is None:
            ppr = E.Element(W + "pPr")
            el.insert(0, ppr)
        set_ordered_child(ppr, PPR_ORDER, "jc", {W + "val": "both"})
        for child in list(el):
            if child.tag not in (W + "pPr", W + "bookmarkStart", W + "bookmarkEnd"):
                el.remove(child)
        run = E.SubElement(el, W + "r")
        if rpr is not None:
            run.append(deepcopy(rpr))
        node_text = E.SubElement(run, W + "t")
        if value.startswith(" ") or value.endswith(" "):
            node_text.set(XML_SPACE, "preserve")
        node_text.text = value

    def make_run(txt_val: str, sz_halfpt: str = "26", bold: bool = False, sub: bool = False, italic: bool = False) -> E._Element:
        r = E.Element(W + "r")
        rp = E.SubElement(r, W + "rPr")
        set_ordered_child(rp, RPR_ORDER, "rFonts", {W + "ascii": "Times New Roman", W + "hAnsi": "Times New Roman", W + "eastAsia": "Times New Roman"})
        if bold:
            set_ordered_child(rp, RPR_ORDER, "b")
            set_ordered_child(rp, RPR_ORDER, "bCs")
        if italic:
            set_ordered_child(rp, RPR_ORDER, "i")
            set_ordered_child(rp, RPR_ORDER, "iCs")
        set_ordered_child(rp, RPR_ORDER, "color", {W + "val": "000000"})
        set_ordered_child(rp, RPR_ORDER, "sz", {W + "val": sz_halfpt})
        set_ordered_child(rp, RPR_ORDER, "szCs", {W + "val": sz_halfpt})
        if sub:
            set_ordered_child(rp, RPR_ORDER, "vertAlign", {W + "val": "subscript"})
        t_el = E.SubElement(r, W + "t")
        if txt_val.startswith(" ") or txt_val.endswith(" "):
            t_el.set(XML_SPACE, "preserve")
        t_el.text = txt_val
        return r

    VIDEO1_URL = "https://drive.google.com/file/d/1mwCa2fAPXqKZsdQdVqtF0Rnj1dr_Zicw/view?usp=drive_link"
    VIDEO2_URL = "https://drive.google.com/file/d/100hFUMLZqdM36JLQiULbRVHQ1RQlWiBR/view?usp=drive_link"

    def make_ext_hyperlink(url: str, label: str, rid: str, sz_halfpt: str = "22", wrap_url: bool = False) -> E._Element:
        if not any(el.get("Id") == rid for el in rels):
            E.SubElement(rels, REL + "Relationship", {
                "Id": rid,
                "Type": NS["r"] + "/hyperlink",
                "Target": url,
                "TargetMode": "External",
            })
        hl = E.Element(W + "hyperlink", {R + "id": rid, W + "history": "1"})
        r_hl = E.SubElement(hl, W + "r")
        rpr_hl = E.SubElement(r_hl, W + "rPr")
        set_ordered_child(rpr_hl, RPR_ORDER, "rStyle", {W + "val": "Hyperlink"})
        set_ordered_child(rpr_hl, RPR_ORDER, "rFonts", {W + "ascii": "Times New Roman", W + "hAnsi": "Times New Roman", W + "eastAsia": "Times New Roman"})
        set_ordered_child(rpr_hl, RPR_ORDER, "noProof")
        set_ordered_child(rpr_hl, RPR_ORDER, "color", {W + "val": "0563C1"})
        set_ordered_child(rpr_hl, RPR_ORDER, "sz", {W + "val": sz_halfpt})
        set_ordered_child(rpr_hl, RPR_ORDER, "szCs", {W + "val": sz_halfpt})
        set_ordered_child(rpr_hl, RPR_ORDER, "u", {W + "val": "single"})
        t_hl = E.SubElement(r_hl, W + "t")
        disp = label
        if wrap_url:
            for sep in ("/", "-", "_", "?", "&"):
                disp = disp.replace(sep, sep + "\u200b")
        if disp.startswith(" ") or disp.endswith(" "):
            t_hl.set(XML_SPACE, "preserve")
        t_hl.text = disp
        return hl

    def p(value: str, kind: str = "Normal", level: int | None = None, align: str | None = None) -> E._Element:
        node = E.Element(W + "p")
        pr = E.SubElement(node, W + "pPr")
        set_ordered_child(pr, PPR_ORDER, "pStyle", {W + "val": kind})
        if kind.startswith("Heading"):
            set_ordered_child(pr, PPR_ORDER, "keepNext")
            set_ordered_child(pr, PPR_ORDER, "keepLines")
            if kind == "Heading1":
                set_ordered_child(pr, PPR_ORDER, "pageBreakBefore")
            set_ordered_child(pr, PPR_ORDER, "ind", {W + "firstLine": "0"})
            set_ordered_child(pr, PPR_ORDER, "jc", {W + "val": align or "left"})
            set_ordered_child(pr, PPR_ORDER, "outlineLvl", {W + "val": str(level if level is not None else int(kind[-1]) - 1)})
        else:
            set_ordered_child(pr, PPR_ORDER, "widowControl")
            set_ordered_child(pr, PPR_ORDER, "jc", {W + "val": align or "both"})
        sz_hp = "32" if kind == "Heading1" else "26"
        eff_val = value
        if not kind.startswith("Heading") and (align or "both") == "both" and "PhuYen_Flood_BGFlood_2021" in eff_val:
            eff_val = eff_val.replace("PhuYen_Flood_BGFlood_2021", "PhuYen_\u200bFlood_\u200bBGFlood_\u200b2021")
        node.append(make_run(eff_val, sz_halfpt=sz_hp, bold=False if kind.startswith("Heading") else False))
        return node

    def p_bold_prefix(bold_part: str, rest_part: str) -> E._Element:
        node = E.Element(W + "p")
        pr = E.SubElement(node, W + "pPr")
        set_ordered_child(pr, PPR_ORDER, "pStyle", {W + "val": "Normal"})
        set_ordered_child(pr, PPR_ORDER, "jc", {W + "val": "both"})
        node.append(make_run(bold_part, sz_halfpt="26", bold=True))
        node.append(make_run(rest_part, sz_halfpt="26", bold=False))
        return node

    def add(value) -> None:
        if isinstance(value, list):
            for v in value:
                add(v)
        elif isinstance(value, tuple) and len(value) == 3 and value[0] == "BOLD_PREFIX":
            result.append(p_bold_prefix(value[1], value[2]))
        else:
            result.append(p(value))

    current_chap_prefix = "1"
    chap_seq_counts = {"Hình": 0, "Bảng": 0}
    all_caption_numbers = {"Hình": [], "Bảng": []}

    def h(value: str, level: int = 2, align: str | None = None) -> None:
        nonlocal current_chap_prefix
        if level == 1:
            m_ch = re.match(r"^Chương\s+(\d+):", value)
            m_ap = re.match(r"^PHỤ LỤC\s+([A-Z])\.", value)
            if m_ch:
                current_chap_prefix = m_ch.group(1)
                chap_seq_counts["Hình"] = 0
                chap_seq_counts["Bảng"] = 0
            elif m_ap:
                current_chap_prefix = m_ap.group(1)
                chap_seq_counts["Hình"] = 0
                chap_seq_counts["Bảng"] = 0
        result.append(p(value, f"Heading{level}", align=align))

    def cap(label: str, value: str) -> E._Element:
        chap_seq_counts[label] += 1
        seq_in_chap = chap_seq_counts[label]
        full_num_str = f"{current_chap_prefix}.{seq_in_chap}"
        all_caption_numbers[label].append(full_num_str)

        node = E.Element(W + "p")
        pr = E.SubElement(node, W + "pPr")
        set_ordered_child(pr, PPR_ORDER, "pStyle", {W + "val": "Normal"})
        if label == "Bảng":
            set_ordered_child(pr, PPR_ORDER, "keepNext")
        sp_after = "80" if label == "Bảng" else "120"
        set_ordered_child(pr, PPR_ORDER, "spacing", {W + "before": "90", W + "after": sp_after, W + "line": "240", W + "lineRule": "auto"})
        set_ordered_child(pr, PPR_ORDER, "ind", {W + "firstLine": "0"})
        set_ordered_child(pr, PPR_ORDER, "jc", {W + "val": "center"})

        node.append(make_run(f"{label} {current_chap_prefix}.", sz_halfpt="24"))
        seq_instr = f" SEQ {label} \\* ARABIC \\r 1 " if seq_in_chap == 1 else f" SEQ {label} \\* ARABIC "
        fld = E.SubElement(node, W + "fldSimple", {W + "instr": seq_instr})
        fld.append(make_run(str(seq_in_chap), sz_halfpt="24"))
        node.append(make_run(": " + value.rstrip("."), sz_halfpt="24"))
        return node

    def make_omml_run(txt_val: str, preserve: bool = False, upright: bool = False):
        mr = E.Element(M + "r")
        if upright:
            mrpr = E.SubElement(mr, M + "rPr")
            E.SubElement(mrpr, M + "sty", {M + "val": "p"})
        wrpr = E.SubElement(mr, W + "rPr")
        E.SubElement(wrpr, W + "rFonts", {W + "ascii": "Cambria Math", W + "hAnsi": "Cambria Math"})
        mt = E.SubElement(mr, M + "t")
        if preserve:
            mt.set(XML_SPACE, "preserve")
        mt.text = txt_val
        return mr

    def _omml_ctrl_rpr(pr_el: E._Element) -> None:
        ctrl = E.SubElement(pr_el, M + "ctrlPr")
        wrpr = E.SubElement(ctrl, W + "rPr")
        E.SubElement(wrpr, W + "rFonts", {W + "ascii": "Cambria Math", W + "hAnsi": "Cambria Math"})

    def make_omml_sub(base: str, sub: str) -> E._Element:
        ssub = E.Element(M + "sSub")
        _omml_ctrl_rpr(E.SubElement(ssub, M + "sSubPr"))
        E.SubElement(ssub, M + "e").append(make_omml_run(base))
        E.SubElement(ssub, M + "sub").append(make_omml_run(sub))
        return ssub

    def make_omml_sup(base: str, sup: str) -> E._Element:
        ssup = E.Element(M + "sSup")
        _omml_ctrl_rpr(E.SubElement(ssup, M + "sSupPr"))
        E.SubElement(ssup, M + "e").append(make_omml_run(base))
        E.SubElement(ssup, M + "sup").append(make_omml_run(sup))
        return ssup

    def make_omml_sqrt(inner: str) -> E._Element:
        rad = E.Element(M + "rad")
        rpr = E.SubElement(rad, M + "radPr")
        E.SubElement(rpr, M + "degHide", {M + "val": "1"})
        _omml_ctrl_rpr(rpr)
        E.SubElement(rad, M + "deg")
        E.SubElement(rad, M + "e").append(make_omml_run(inner))
        return rad

    def make_omml_delim(inner_nodes: list[E._Element], beg: str = "(", end: str = ")") -> E._Element:
        d_el = E.Element(M + "d")
        dpr = E.SubElement(d_el, M + "dPr")
        E.SubElement(dpr, M + "begChr", {M + "val": beg})
        E.SubElement(dpr, M + "endChr", {M + "val": end})
        _omml_ctrl_rpr(dpr)
        e_el = E.SubElement(d_el, M + "e")
        for n in inner_nodes:
            e_el.append(n)
        return d_el

    def fix_eq2_omml(om: E._Element) -> None:
        for mr in list(om.findall("m:r", NS)):
            mt = mr.find("m:t", NS)
            if mt is not None and mt.text and "R - I" in mt.text:
                mt.text = " = R − I + "
                mt.set(XML_SPACE, "preserve")
                idx = list(om).index(mr)
                om.insert(idx + 1, make_omml_sub("q", "r"))
                break

    def fix_eq5_omml(om: E._Element) -> None:
        for den in om.xpath(".//m:den", namespaces=NS):
            d_txt = "".join(den.xpath(".//m:t/text()", namespaces=NS))
            if "√(gh)" in d_txt:
                prefix = d_txt.split("√(gh)", 1)[0]
                for ch in list(den):
                    den.remove(ch)
                den.append(make_omml_run(prefix, preserve=True))
                den.append(make_omml_sqrt("gh"))
        fracs = om.findall("m:f", NS)
        if len(fracs) == 2:
            f_x, f_y = fracs[0], fracs[1]
            for ch in list(om):
                om.remove(ch)
            om.append(make_omml_run("Δt ≤ C · ", preserve=True))
            ssub = E.Element(M + "sSub")
            _omml_ctrl_rpr(E.SubElement(ssub, M + "sSubPr"))
            E.SubElement(ssub, M + "e").append(make_omml_run("min", upright=True))
            E.SubElement(ssub, M + "sub").append(make_omml_run("i, j"))
            om.append(ssub)
            om.append(make_omml_delim([f_x, make_omml_run(", ", preserve=True), f_y]))

    def fix_eq10_omml(om: E._Element) -> None:
        ssups = om.findall("m:sSup", NS)
        fracs = om.findall("m:f", NS)
        if ssups and len(fracs) == 2:
            ssup_cos = ssups[0]
            e_run = ssup_cos.find("./m:e/m:r", NS)
            if e_run is not None and e_run.find("m:rPr", NS) is None:
                mrpr = E.Element(M + "rPr")
                E.SubElement(mrpr, M + "sty", {M + "val": "p"})
                e_run.insert(0, mrpr)
            f_pi2, f_sw = fracs[0], fracs[1]
            for ch in list(om):
                om.remove(ch)
            om.append(make_omml_run("w(s) = ", preserve=True))
            om.append(ssup_cos)
            inner_min = make_omml_delim([f_sw, make_omml_run(", 1", preserve=True)])
            outer_arg = make_omml_delim([
                f_pi2,
                make_omml_run(" ", preserve=True),
                make_omml_run("min", upright=True),
                inner_min,
            ])
            om.append(outer_arg)
            om.append(make_omml_run(";     δz = d · w(s)", preserve=True))

    def fix_eq7_omml(om: E._Element) -> None:
        for mr in list(om.findall("m:r", NS)):
            mt = mr.find("m:t", NS)
            if mt is not None and mt.text and "d = 0,27" in mt.text:
                mt.text = "d = c · "
                mt.set(XML_SPACE, "preserve")
                idx = list(om).index(mr)
                om.insert(idx + 1, make_omml_sup("Q", "f"))
                om.insert(idx + 2, make_omml_run(" = 0,27 · ", preserve=True))
                break

    def fix_eq89_omml_upright(om: E._Element) -> None:
        for mr in om.xpath(".//m:r", namespaces=NS):
            if mr.find("m:rPr", NS) is None:
                mrpr = E.Element(M + "rPr")
                E.SubElement(mrpr, M + "sty", {M + "val": "p"})
                mr.insert(0, mrpr)

    def fix_eq6_omml_rh(om: E._Element) -> None:
        for ssup in list(om.findall("m:sSup", NS)):
            e_txt = "".join(ssup.xpath("./m:e//m:t/text()", namespaces=NS))
            sup_txt = "".join(ssup.xpath("./m:sup//m:t/text()", namespaces=NS))
            if e_txt == "Rh":
                ssubsup = E.Element(M + "sSubSup")
                pr = E.SubElement(ssubsup, M + "sSubSupPr")
                ctrl = E.SubElement(pr, M + "ctrlPr")
                wrpr = E.SubElement(ctrl, W + "rPr")
                E.SubElement(wrpr, W + "rFonts", {W + "ascii": "Cambria Math", W + "hAnsi": "Cambria Math"})
                e_el = E.SubElement(ssubsup, M + "e")
                e_el.append(make_omml_run("R"))
                sub_el = E.SubElement(ssubsup, M + "sub")
                sub_el.append(make_omml_run("h"))
                sup_el = E.SubElement(ssubsup, M + "sup")
                sup_el.append(make_omml_run(sup_txt))
                idx = list(om).index(ssup)
                om.remove(ssup)
                om.insert(idx, ssubsup)

        for mr in list(om.findall("m:r", NS)):
            mt = mr.find("m:t", NS)
            if mt is not None and mt.text and "Rh = " in mt.text:
                left_part, right_part = mt.text.split("Rh = ", 1)
                mt.text = left_part
                mt.set(XML_SPACE, "preserve")
                ssub = E.Element(M + "sSub")
                pr = E.SubElement(ssub, M + "sSubPr")
                ctrl = E.SubElement(pr, M + "ctrlPr")
                wrpr = E.SubElement(ctrl, W + "rPr")
                E.SubElement(wrpr, W + "rFonts", {W + "ascii": "Cambria Math", W + "hAnsi": "Cambria Math"})
                e_el = E.SubElement(ssub, M + "e")
                e_el.append(make_omml_run("R"))
                sub_el = E.SubElement(ssub, M + "sub")
                sub_el.append(make_omml_run("h"))
                eq_run = make_omml_run(" = " + right_part, preserve=True)
                idx = list(om).index(mr)
                om.insert(idx + 1, ssub)
                om.insert(idx + 2, eq_run)

    def set_borders_none(parent_pr, tag_name: str):
        b_el = E.Element(W + tag_name)
        sides = ("top", "left", "bottom", "right", "insideH", "insideV") if tag_name == "tblBorders" else ("top", "left", "bottom", "right")
        for side in sides:
            E.SubElement(b_el, W + side, {W + "val": "none", W + "sz": "0", W + "space": "0", W + "color": "auto"})
        insert_schema_ordered(parent_pr, b_el, TBLPR_ORDER if tag_name == "tblBorders" else TCPR_ORDER)

    eq_counter = 0

    def add_centered_equation_row(p_index: int) -> None:
        """
        Đặt công thức OMML chính giữa trang (cột giữa 7371 dxa, tâm tại 4535,5 dxa) và số thứ tự (1)..(10)
        sát khít lề phải (cột phải 850 dxa, jc=right) bằng bảng 3 cột ẩn viền chuẩn học thuật.
        """
        nonlocal eq_counter
        eq_counter += 1
        src_p = deepcopy(paras[p_index])
        om = src_p.find(".//m:oMath", NS)
        assert om is not None, f"Missing m:oMath at p_index={p_index}"
        om_copy = deepcopy(om)
        if p_index == 312:
            fix_eq2_omml(om_copy)
        elif p_index == 320:
            fix_eq5_omml(om_copy)
        elif p_index == 358:
            fix_eq6_omml_rh(om_copy)
        elif p_index == 363:
            fix_eq7_omml(om_copy)
        elif p_index in (1027, 1028):
            fix_eq89_omml_upright(om_copy)
        elif p_index == 631:
            fix_eq10_omml(om_copy)
        for mt_node in om_copy.xpath(".//m:t", namespaces=NS):
            if mt_node.text and "-" in mt_node.text:
                mt_node.text = mt_node.text.replace("-", "−")

        tbl = E.Element(W + "tbl")
        tbl_pr = E.SubElement(tbl, W + "tblPr")
        set_ordered_child(tbl_pr, TBLPR_ORDER, "tblW", {W + "w": "9071", W + "type": "dxa"})
        set_ordered_child(tbl_pr, TBLPR_ORDER, "jc", {W + "val": "center"})
        set_borders_none(tbl_pr, "tblBorders")
        set_ordered_child(tbl_pr, TBLPR_ORDER, "tblLayout", {W + "type": "fixed"})
        cmar = set_ordered_child(tbl_pr, TBLPR_ORDER, "tblCellMar")
        for side in ("top", "left", "bottom", "right"):
            E.SubElement(cmar, W + side, {W + "w": "0", W + "type": "dxa"})

        grid = E.SubElement(tbl, W + "tblGrid")
        for w_col in ("850", "7371", "850"):
            E.SubElement(grid, W + "gridCol", {W + "w": w_col})

        tr = E.SubElement(tbl, W + "tr")
        tr_pr = E.SubElement(tr, W + "trPr")
        E.SubElement(tr_pr, W + "cantSplit")

        # Cột 1 (850 dxa): đối xứng trái rỗng
        tc0 = E.SubElement(tr, W + "tc")
        tc0_pr = E.SubElement(tc0, W + "tcPr")
        set_ordered_child(tc0_pr, TCPR_ORDER, "tcW", {W + "w": "850", W + "type": "dxa"})
        set_borders_none(tc0_pr, "tcBorders")
        set_ordered_child(tc0_pr, TCPR_ORDER, "vAlign", {W + "val": "center"})
        p0 = E.SubElement(tc0, W + "p")
        p0_pr = E.SubElement(p0, W + "pPr")
        set_ordered_child(p0_pr, PPR_ORDER, "spacing", {W + "before": "60", W + "after": "60"})
        set_ordered_child(p0_pr, PPR_ORDER, "ind", {W + "firstLine": "0"})

        # Cột 2 (7371 dxa): phương trình OMML căn chính giữa trang
        tc1 = E.SubElement(tr, W + "tc")
        tc1_pr = E.SubElement(tc1, W + "tcPr")
        set_ordered_child(tc1_pr, TCPR_ORDER, "tcW", {W + "w": "7371", W + "type": "dxa"})
        set_borders_none(tc1_pr, "tcBorders")
        set_ordered_child(tc1_pr, TCPR_ORDER, "vAlign", {W + "val": "center"})
        p1 = E.SubElement(tc1, W + "p")
        p1_pr = E.SubElement(p1, W + "pPr")
        set_ordered_child(p1_pr, PPR_ORDER, "spacing", {W + "before": "80", W + "after": "80", W + "line": "240", W + "lineRule": "auto"})
        set_ordered_child(p1_pr, PPR_ORDER, "ind", {W + "firstLine": "0"})
        set_ordered_child(p1_pr, PPR_ORDER, "jc", {W + "val": "center"})
        p1.append(om_copy)

        # Cột 3 (850 dxa): số thứ tự (1)..(10) sát khít lề phải
        tc2 = E.SubElement(tr, W + "tc")
        tc2_pr = E.SubElement(tc2, W + "tcPr")
        set_ordered_child(tc2_pr, TCPR_ORDER, "tcW", {W + "w": "850", W + "type": "dxa"})
        set_borders_none(tc2_pr, "tcBorders")
        set_ordered_child(tc2_pr, TCPR_ORDER, "vAlign", {W + "val": "center"})
        p2 = E.SubElement(tc2, W + "p")
        p2_pr = E.SubElement(p2, W + "pPr")
        set_ordered_child(p2_pr, PPR_ORDER, "spacing", {W + "before": "80", W + "after": "80", W + "line": "240", W + "lineRule": "auto"})
        set_ordered_child(p2_pr, PPR_ORDER, "ind", {W + "firstLine": "0", W + "right": "0"})
        set_ordered_child(p2_pr, PPR_ORDER, "jc", {W + "val": "right"})
        p2.append(make_run(f"({eq_counter})", sz_halfpt="26"))

        result.append(tbl)

    def make_signature_table() -> E._Element:
        """Bảng chữ ký 2 cột ẩn viền ở LỜI CAM ĐOAN theo đúng sửa trực tiếp của thầy Phúc (TBL#0)."""
        tbl = E.Element(W + "tbl")
        tbl_pr = E.SubElement(tbl, W + "tblPr")
        set_ordered_child(tbl_pr, TBLPR_ORDER, "tblW", {W + "w": "9061", W + "type": "dxa"})
        set_ordered_child(tbl_pr, TBLPR_ORDER, "jc", {W + "val": "center"})
        set_borders_none(tbl_pr, "tblBorders")
        set_ordered_child(tbl_pr, TBLPR_ORDER, "tblLayout", {W + "type": "fixed"})

        grid = E.SubElement(tbl, W + "tblGrid")
        E.SubElement(grid, W + "gridCol", {W + "w": "4530"})
        E.SubElement(grid, W + "gridCol", {W + "w": "4531"})

        tr = E.SubElement(tbl, W + "tr")
        tr_pr = E.SubElement(tr, W + "trPr")
        E.SubElement(tr_pr, W + "cantSplit")

        tc_l = E.SubElement(tr, W + "tc")
        tc_l_pr = E.SubElement(tc_l, W + "tcPr")
        set_ordered_child(tc_l_pr, TCPR_ORDER, "tcW", {W + "w": "4530", W + "type": "dxa"})
        set_borders_none(tc_l_pr, "tcBorders")
        pl = E.SubElement(tc_l, W + "p")
        pl_pr = E.SubElement(pl, W + "pPr")
        set_ordered_child(pl_pr, PPR_ORDER, "ind", {W + "firstLine": "0"})

        tc_r = E.SubElement(tr, W + "tc")
        tc_r_pr = E.SubElement(tc_r, W + "tcPr")
        set_ordered_child(tc_r_pr, TCPR_ORDER, "tcW", {W + "w": "4531", W + "type": "dxa"})
        set_borders_none(tc_r_pr, "tcBorders")

        sig_lines = [
            ("Hà Nội, ngày … tháng … năm 2026", False, True),
            ("Sinh viên", True, False),
            ("", False, False),
            ("", False, False),
            ("", False, False),
            ("Võ Tá Phong", True, False),
        ]
        for s_txt, is_b, is_it in sig_lines:
            sp = E.SubElement(tc_r, W + "p")
            sp_pr = E.SubElement(sp, W + "pPr")
            set_ordered_child(sp_pr, PPR_ORDER, "spacing", {W + "before": "20", W + "after": "20", W + "line": "240", W + "lineRule": "auto"})
            set_ordered_child(sp_pr, PPR_ORDER, "ind", {W + "firstLine": "0"})
            set_ordered_child(sp_pr, PPR_ORDER, "jc", {W + "val": "center"})
            if s_txt:
                sp.append(make_run(s_txt, sz_halfpt="26", bold=is_b, italic=is_it))
        return tbl

    def embed_png(
        img_path: Path,
        rid: str,
        docpr_id: int,
        docpr_name: str,
        caption_text: str | None,
        width_cm: float | None = None,
        max_height_cm: float | None = None,
    ):
        with PILImage.open(img_path) as im:
            w_px, h_px = im.size
        ratio = h_px / max(w_px, 1)
        VJES_SIZE_MAP = {
            "ch1_nguyen_ly_sar_3bemat.png": (15.2, 8.7),
            "ch1_mat_cat_dem_va_day_song.png": (12.2, 8.8),
            "ch1_bien_thuy_luc_va_khoi_gpu.png": (13.6, 6.3),
            "01_BanDo_KhuVucNghienCuu_TinhPhuYen.png": (13.0, 11.8),
            "02_BanDo_MangLuoiSongSuoi_DapDongCam.png": (13.2, 12.6),
            "03_BanDo_BonLopDuLieuDiaHinh_MatDem_30m.png": (15.6, 17.8),
            "04_BanDo_LopPhuBeMat_WorldCover2021.png": (12.2, 13.2),
            "06_BanDo_LuoiMuaERA5_CuaBienXaLu.png": (10.8, 11.8),
            "07_BanDo_HienTrangNgap_Sentinel1A_SAR.png": (12.2, 13.2),
            "08_BanDo_ViTriKhaoSat_VetLu_VungRTK.png": (13.6, 11.0),
            "09_BieuDo_PhuongPhapHieuChinhDaySong.png": (15.6, 13.0),
            "10_BanDo_MienTinhToan_BienThuyVan_2021.png": (15.6, 19.2),
            "11_BanDo_HaThapDaySong_ChenhLechNgap.png": (15.8, 16.3),
            "12_BanDo_DienBienLanTruyenLu_6MocThoiGian.png": (15.8, 21.2),
            "13_BanDo_VanToc_LuuLuongDonVi_DoSauNgap_TuyHoa.png": (15.8, 18.5),
            "14_BanDo_HienTrangNgap_DanCu_CayTrong_TuyHoa.png": (15.4, 12.2),
            "15_BanDo_PhanVung_4CapCanhBaoNguyHiemLuLut_TuyHoa.png": (15.4, 12.2),
            "16_BanDo_KiemDinhKhongGian_Sentinel1A_SAR.png": (16.0, 9.6),
            "17_BieuDo_KiemDinhThucDia_RTK_20VetLu.png": (15.4, 9.0),
            "ch3_bieu_do_so_sanh_7nguong_base_central.png": (15.4, 8.8),
            "ch3_bieu_do_ngap_dancu_caytrong_8huyen.png": (16.0, 8.6),
            "ch3_so_sanh_sar_truoc_sau_hand.png": (15.8, 15.6),
            "ch3_geodatabase_kien_truc_4nhom.png": (15.6, 10.1),
            "ch3_geodatabase_qgis_truy_van.png": (16.0, 13.4),
            "so_do_quy_trinh_phuc.png": (14.6, 13.6),
            "so_do_quy_trinh_cuong.png": (15.4, 14.5),
            "video_thumb_lan_truyen_102h.png": (15.0, 8.5),
            "video_thumb_van_toc_102h.png": (15.0, 7.5),
        }
        if img_path.name in VJES_SIZE_MAP:
            w_def, h_def = VJES_SIZE_MAP[img_path.name]
            width_cm = w_def if width_cm is None else min(width_cm, w_def)
            if max_height_cm is None:
                max_height_cm = h_def
        elif img_path.name in SINGLE_COMPACT_PNGS or img_path.name in (
            "ch2_so_do_mien_tinh_va_4_diem_xa_lu.png",
            "ch2_ban_do_khu_vuc_nghien_cuu_phuyen.png",
        ):
            width_cm = 14.4 if width_cm is None else min(width_cm, 14.4)
            if max_height_cm is None:
                max_height_cm = 10.2
        elif img_path.name in PANEL_2X2_PNGS or img_path.name == "ch3_so_sanh_tong_quat_base_central_102h.png":
            width_cm = 14.6 if width_cm is None else min(width_cm, 14.6)
            if max_height_cm is None:
                max_height_cm = 11.2
        elif img_path.name in ("ch3_bien_thuy_van_va_mua_112021.png", "ch3_chuoi_dien_tich_ngap_35khung.png"):
            width_cm = 14.4 if width_cm is None else min(width_cm, 14.4)
            if max_height_cm is None:
                max_height_cm = 9.6
        elif ratio <= 0.60:
            width_cm = 15.6 if width_cm is None else width_cm
            if max_height_cm is None:
                max_height_cm = 9.2
        else:
            width_cm = 15.6 if width_cm is None else width_cm
            if max_height_cm is None:
                max_height_cm = 10.2
        final_w = min(float(width_cm), float(max_height_cm) * (w_px / max(h_px, 1)))
        helper = Document()
        helper.add_picture(str(img_path), width=Cm(final_w))
        hp = helper.paragraphs[-1]._p
        for el in hp.xpath(".//a:blip"):
            el.set(R + "embed", rid)
        for el in hp.xpath(".//wp:docPr"):
            el.set("id", str(docpr_id))
            el.set("name", docpr_name)
        media_name = f"phuc20261126_{mode}_{img_path.name}"
        package[f"word/media/{media_name}"] = img_path.read_bytes()
        E.SubElement(rels, REL + "Relationship", {"Id": rid, "Type": NS["r"] + "/image", "Target": f"media/{media_name}"})
        node = E.fromstring(E.tostring(hp))
        pr = E.Element(W + "pPr")
        node.insert(0, pr)
        if caption_text is not None:
            set_ordered_child(pr, PPR_ORDER, "keepNext")
        set_ordered_child(pr, PPR_ORDER, "spacing", {W + "before": "60", W + "after": "30", W + "line": "240", W + "lineRule": "auto"})
        set_ordered_child(pr, PPR_ORDER, "ind", {W + "firstLine": "0"})
        set_ordered_child(pr, PPR_ORDER, "jc", {W + "val": "center"})
        result.append(node)
        if caption_text is not None:
            result.append(cap("Hình", caption_text))

    def hcell(txt_val: str, span: int = 1, vmerge: str | None = None) -> dict:
        return {"text": txt_val, "span": span, "vmerge": vmerge}

    def vmerge_start(txt_val: str) -> dict:
        return {"text": txt_val, "span": 1, "vmerge": "restart"}

    def vmerge_cont() -> dict:
        return {"text": "", "span": 1, "vmerge": "continue"}

    def make_grid_table(
        rows: list[list[str]],
        widths: tuple[int, ...],
        center_cols: set[int] | None = None,
        header_spec: list[list[dict]] | None = None,
        borderless: bool = False,
        font_halfpt: str = "22",
        row_before_dxa: str = "24",
    ):
        ncols = len(widths)
        template = next(
            el for el in original
            if el.tag == W + "tbl" and first_idx.get(el, 0) > 302 and len(el.findall("w:tr", NS)[0].findall("w:tc", NS)) >= 3
        )
        table = deepcopy(template)
        tblpr = table.find("w:tblPr", NS)
        if borderless and tblpr is not None:
            tstyle = tblpr.find("w:tblStyle", NS)
            if tstyle is not None:
                tblpr.remove(tstyle)
            set_borders_none(tblpr, "tblBorders")

        grid = table.find("w:tblGrid", NS)
        for ch in list(grid):
            grid.remove(ch)
        for w_val in widths:
            E.SubElement(grid, W + "gridCol", {W + "w": str(w_val)})

        rowtemplates = table.findall("w:tr", NS)
        hdr_tpl = deepcopy(rowtemplates[0])
        body_tpl = deepcopy(rowtemplates[min(1, len(rowtemplates) - 1)])
        for r_el in rowtemplates:
            table.remove(r_el)

        def populate_cell_paragraphs(cell, val_str: str, is_header: bool, align: str):
            lines = val_str.split("\n") if val_str else [""]
            for ln in lines:
                new_p = E.Element(W + "p")
                newpr = E.SubElement(new_p, W + "pPr")
                set_ordered_child(newpr, PPR_ORDER, "pStyle", {W + "val": "Normal"})
                set_ordered_child(newpr, PPR_ORDER, "spacing", {W + "before": row_before_dxa, W + "after": "24", W + "line": "236", W + "lineRule": "auto"})
                set_ordered_child(newpr, PPR_ORDER, "ind", {W + "firstLine": "0"})
                set_ordered_child(newpr, PPR_ORDER, "jc", {W + "val": align})
                new_p.append(make_run(ln, sz_halfpt=font_halfpt, bold=is_header))
                cell.append(new_p)

        def build_spec_header_row(tpl, spec_items: list[dict]):
            row = deepcopy(tpl)
            trpr = row.find("w:trPr", NS)
            if trpr is None:
                trpr = E.Element(W + "trPr")
                row.insert(0, trpr)
            if trpr.find("w:cantSplit", NS) is None:
                E.SubElement(trpr, W + "cantSplit")
            if trpr.find("w:tblHeader", NS) is None:
                E.SubElement(trpr, W + "tblHeader")
            existing_cells = row.findall("w:tc", NS)
            cell_proto = deepcopy(existing_cells[0])
            for c_el in existing_cells:
                row.remove(c_el)

            col_cursor = 0
            for item in spec_items:
                span = int(item.get("span", 1))
                vm = item.get("vmerge")
                w_sum = sum(widths[col_cursor : col_cursor + span])
                col_cursor += span

                cell = deepcopy(cell_proto)
                cellpr = cell.find("w:tcPr", NS)
                for tag_rm in ("gridSpan", "vMerge", "vAlign"):
                    old_n = cellpr.find("w:" + tag_rm, NS)
                    if old_n is not None:
                        cellpr.remove(old_n)
                cellwidth = cellpr.find("w:tcW", NS)
                if cellwidth is not None:
                    cellwidth.set(W + "w", str(w_sum))
                if span > 1:
                    set_ordered_child(cellpr, TCPR_ORDER, "gridSpan", {W + "val": str(span)})
                if vm == "restart":
                    set_ordered_child(cellpr, TCPR_ORDER, "vMerge", {W + "val": "restart"})
                elif vm == "continue":
                    set_ordered_child(cellpr, TCPR_ORDER, "vMerge")
                if borderless:
                    old_shd = cellpr.find("w:shd", NS)
                    if old_shd is not None:
                        cellpr.remove(old_shd)
                    set_borders_none(cellpr, "tcBorders")
                else:
                    tcmar = set_ordered_child(cellpr, TCPR_ORDER, "tcMar")
                    E.SubElement(tcmar, W + "top", {W + "w": "45", W + "type": "dxa"})
                    E.SubElement(tcmar, W + "left", {W + "w": "85", W + "type": "dxa"})
                    E.SubElement(tcmar, W + "bottom", {W + "w": "45", W + "type": "dxa"})
                    E.SubElement(tcmar, W + "right", {W + "w": "85", W + "type": "dxa"})
                set_ordered_child(cellpr, TCPR_ORDER, "vAlign", {W + "val": "center"})

                for child in list(cell):
                    if child.tag != W + "tcPr":
                        cell.remove(child)
                populate_cell_paragraphs(cell, "" if vm == "continue" else item["text"], True, "center")
                row.append(cell)
            assert col_cursor == ncols
            for marker in row.xpath(".//w:bookmarkStart|.//w:bookmarkEnd", namespaces=NS):
                marker.getparent().remove(marker)
            return row

        def build_row(tpl, values, is_header: bool):
            row = deepcopy(tpl)
            trpr = row.find("w:trPr", NS)
            if trpr is None:
                trpr = E.Element(W + "trPr")
                row.insert(0, trpr)
            if trpr.find("w:cantSplit", NS) is None:
                E.SubElement(trpr, W + "cantSplit")
            if is_header and trpr.find("w:tblHeader", NS) is None:
                E.SubElement(trpr, W + "tblHeader")
            existing_cells = row.findall("w:tc", NS)
            cell_proto = deepcopy(existing_cells[0])
            for c_el in existing_cells:
                row.remove(c_el)
            for col_idx, (val, width) in enumerate(zip(values, widths)):
                cell = deepcopy(cell_proto)
                cellpr = cell.find("w:tcPr", NS)
                cellwidth = cellpr.find("w:tcW", NS)
                if cellwidth is not None:
                    cellwidth.set(W + "w", str(width))
                if borderless:
                    old_shd = cellpr.find("w:shd", NS)
                    if old_shd is not None:
                        cellpr.remove(old_shd)
                    set_borders_none(cellpr, "tcBorders")
                else:
                    tcmar = set_ordered_child(cellpr, TCPR_ORDER, "tcMar")
                    E.SubElement(tcmar, W + "top", {W + "w": "45", W + "type": "dxa"})
                    E.SubElement(tcmar, W + "left", {W + "w": "85", W + "type": "dxa"})
                    E.SubElement(tcmar, W + "bottom", {W + "w": "45", W + "type": "dxa"})
                    E.SubElement(tcmar, W + "right", {W + "w": "85", W + "type": "dxa"})
                set_ordered_child(cellpr, TCPR_ORDER, "vAlign", {W + "val": "center"})
                for child in list(cell):
                    if child.tag != W + "tcPr":
                        cell.remove(child)
                align = "left" if (borderless and not (center_cols and col_idx in center_cols)) else (
                    "center" if (is_header or (center_cols and col_idx in center_cols)) else "left"
                )
                populate_cell_paragraphs(cell, val, is_header, align)
                row.append(cell)
            for marker in row.xpath(".//w:bookmarkStart|.//w:bookmarkEnd", namespaces=NS):
                marker.getparent().remove(marker)
            return row

        if header_spec is not None:
            for h_row_spec in header_spec:
                table.append(build_spec_header_row(hdr_tpl, h_row_spec))
            for values in rows[1:]:
                table.append(build_row(body_tpl, values, False))
        else:
            for n, values in enumerate(rows):
                table.append(build_row(hdr_tpl if n == 0 else body_tpl, values, n == 0))
        if not borderless:
            tbl_rows = table.findall("w:tr", NS)
            hdr_rows_cnt = len(header_spec) if header_spec is not None else 1
            keep_limit = (len(tbl_rows) - 1) if len(rows) <= 6 else hdr_rows_cnt
            for row_el in tbl_rows[:keep_limit]:
                for p_el in row_el.xpath(".//w:p", namespaces=NS):
                    p_pr = p_el.find("w:pPr", NS)
                    if p_pr is None:
                        p_pr = E.Element(W + "pPr")
                        p_el.insert(0, p_pr)
                    if p_pr.find("w:keepNext", NS) is None:
                        set_ordered_child(p_pr, PPR_ORDER, "keepNext")
        return table

    def add_table(
        caption_text: str,
        rows: list[list[str]],
        widths: tuple[int, ...],
        center_cols: set[int] | None = None,
        header_spec: list[list[dict]] | None = None,
        font_halfpt: str = "22",
    ):
        result.append(cap("Bảng", caption_text))
        result.append(make_grid_table(rows, widths, center_cols, header_spec=header_spec, borderless=False, font_halfpt=font_halfpt))
        spacer = E.Element(W + "p")
        sp_pr = E.SubElement(spacer, W + "pPr")
        set_ordered_child(sp_pr, PPR_ORDER, "spacing", {W + "before": "30", W + "after": "40", W + "line": "120", W + "lineRule": "auto"})
        result.append(spacer)

    # ==================== 1. PHẦN ĐẦU TÀI LIỆU (BÌA + TÓM TẮT + CAM ĐOAN + CẢM ƠN + MỤC LỤC + VIẾT TẮT) ====================
    def ensure_ppr(p_el: E._Element) -> E._Element:
        ppr_el = p_el.find("w:pPr", NS)
        if ppr_el is None:
            ppr_el = E.Element(W + "pPr")
            p_el.insert(0, ppr_el)
        return ppr_el

    def split_cover_title_with_br(p_el: E._Element) -> None:
        cov_ppr = ensure_ppr(p_el)
        set_ordered_child(cov_ppr, PPR_ORDER, "ind", {W + "left": "240", W + "right": "240", W + "firstLine": "0"})
        rpr_cov = p_el.find("w:r/w:rPr", NS)
        for ch in list(p_el):
            if ch.tag not in (W + "pPr", W + "bookmarkStart", W + "bookmarkEnd"):
                p_el.remove(ch)
        r_el = E.SubElement(p_el, W + "r")
        if rpr_cov is not None:
            rpr_new = deepcopy(rpr_cov)
        else:
            rpr_new = E.Element(W + "rPr")
        set_ordered_child(rpr_new, RPR_ORDER, "sz", {W + "val": "32"})
        set_ordered_child(rpr_new, RPR_ORDER, "szCs", {W + "val": "32"})
        r_el.append(rpr_new)
        t1 = E.SubElement(r_el, W + "t")
        t1.text = "NGHIÊN CỨU ỨNG DỤNG MÔ HÌNH THỦY ĐỘNG LỰC KẾT HỢP HIỆU CHỈNH DEM TRONG THÀNH LẬP"
        E.SubElement(r_el, W + "br")
        t2 = E.SubElement(r_el, W + "t")
        t2.text = "BẢN ĐỒ ĐỘ SÂU NGẬP LỤT"

    # Áp dụng 100% chỉnh sửa trang bìa của thầy Phúc trực tiếp lên paras[0..50] của template chuẩn (bảo toàn sectPr & rId hợp lệ)
    set_ordered_child(ensure_ppr(paras[0]), PPR_ORDER, "spacing", {W + "before": "240", W + "after": "0"})
    set_ordered_child(ensure_ppr(paras[1]), PPR_ORDER, "spacing", {W + "after": "0"})
    split_cover_title_with_br(paras[8])
    for nganh_idx in (13, 35):
        rpr_ng = paras[nganh_idx].find("w:r/w:rPr", NS)
        for ch_ng in list(paras[nganh_idx]):
            if ch_ng.tag not in (W + "pPr", W + "bookmarkStart", W + "bookmarkEnd"):
                paras[nganh_idx].remove(ch_ng)
        rn_ng = E.SubElement(paras[nganh_idx], W + "r")
        if rpr_ng is not None:
            rn_ng.append(deepcopy(rpr_ng))
        E.SubElement(rn_ng, W + "t").text = "Ngành: Công nghệ Hàng không Vũ trụ"
    for t_cov in paras[22].findall(".//w:t", NS):
        if t_cov.text and "HÀ NỘI - 2026" in t_cov.text:
            t_cov.text = "Hà Nội - 2026"

    set_ordered_child(ensure_ppr(paras[24]), PPR_ORDER, "spacing", {W + "before": "240", W + "after": "0"})
    set_ordered_child(ensure_ppr(paras[25]), PPR_ORDER, "spacing", {W + "after": "0"})
    split_cover_title_with_br(paras[31])
    for sup_idx in (38, 42):
        sup_ppr = ensure_ppr(paras[sup_idx])
        set_ordered_child(sup_ppr, PPR_ORDER, "ind", {W + "firstLine": "851"})
        set_ordered_child(sup_ppr, PPR_ORDER, "jc", {W + "val": "left"})

    tom_tat_list = get_tom_tat(include_exposure)
    for idx_abs, val_abs in zip(range(52, 57), tom_tat_list):
        if idx_abs == 56 and val_abs.startswith("Từ khóa:"):
            kw_el = paras[idx_abs]
            kw_ppr = kw_el.find("w:pPr", NS)
            if kw_ppr is None:
                kw_ppr = E.Element(W + "pPr")
                kw_el.insert(0, kw_ppr)
            set_ordered_child(kw_ppr, PPR_ORDER, "jc", {W + "val": "both"})
            for child in list(kw_el):
                if child.tag not in (W + "pPr", W + "bookmarkStart", W + "bookmarkEnd"):
                    kw_el.remove(child)
            kw_el.append(make_run("Từ khóa:", sz_halfpt="26", bold=True))
            kw_el.append(make_run(val_abs[len("Từ khóa:"):], sz_halfpt="26", bold=False))
        else:
            set_text_justified(paras[idx_abs], val_abs)
    for idx_cam, val_cam in zip((58, 59), LOI_CAM_DOAN):
        set_text_justified(paras[idx_cam], val_cam)
    for idx_on, val_on in zip((62, 63, 64), LOI_CAM_ON):
        set_text_justified(paras[idx_on], val_on)

    # Sao chép từ Bìa ngoài (i=0) đến trước bảng Từ viết tắt (i < 227), thay chữ ký LỜI CAM ĐOAN (i=60) bằng bảng 2 cột ẩn viền
    for el in original:
        i = first_idx.get(el)
        if i is None or not (0 <= i < 227):
            continue
        if i in (40, 41):
            continue
        if i == 60:
            result.append(make_signature_table())
            continue
        cp = deepcopy(el)
        if i == 65 and cp.tag == W + "p" and text(cp).strip() == "MỤC LỤC":
            ml_pr = ensure_ppr(cp)
            set_ordered_child(ml_pr, PPR_ORDER, "pStyle", {W + "val": "Normal"})
            set_ordered_child(ml_pr, PPR_ORDER, "pageBreakBefore")
            set_ordered_child(ml_pr, PPR_ORDER, "spacing", {W + "before": "0", W + "after": "240", W + "line": "240", W + "lineRule": "auto"})
            set_ordered_child(ml_pr, PPR_ORDER, "ind", {W + "left": "0", W + "firstLine": "0"})
            set_ordered_child(ml_pr, PPR_ORDER, "jc", {W + "val": "center"})
            old_ol = ml_pr.find("w:outlineLvl", NS)
            if old_ol is not None:
                ml_pr.remove(old_ol)
            for ch in list(cp):
                if ch.tag != W + "pPr":
                    cp.remove(ch)
            cp.append(make_run("MỤC LỤC", sz_halfpt="32", bold=True))
            result.append(cp)
            continue
        if i == 226 and cp.tag == W + "p":
            runs_226 = cp.findall("w:r", NS)
            if runs_226:
                for extra_r in runs_226[1:]:
                    cp.remove(extra_r)
                t_226 = runs_226[0].find("w:t", NS)
                if t_226 is not None:
                    t_226.text = "DANH MỤC THUẬT NGỮ VÀ TỪ VIẾT TẮT"
        ps = cp.find("w:pPr/w:pStyle", NS)
        if ps is not None and ps.get(W + "val") == "Heading1":
            set_ordered_child(ensure_ppr(cp), PPR_ORDER, "jc", {W + "val": "center"})
        if cp.tag == W + "p" and cp.xpath(".//w:fldChar[@w:fldCharType='end']", namespaces=NS) and not text(cp).strip():
            cp_pr = ensure_ppr(cp)
            set_ordered_child(cp_pr, PPR_ORDER, "spacing", {W + "before": "0", W + "after": "0", W + "line": "20", W + "lineRule": "exact"})
            cp_rpr = cp_pr.find("w:rPr", NS)
            if cp_rpr is None:
                cp_rpr = set_ordered_child(cp_pr, PPR_ORDER, "rPr")
            set_ordered_child(cp_rpr, RPR_ORDER, "sz", {W + "val": "2"})
            set_ordered_child(cp_rpr, RPR_ORDER, "szCs", {W + "val": "2"})
        result.append(cp)

    # Bảng Danh mục thuật ngữ và từ viết tắt ẩn viền (vừa gọn 3 trang x–xii, kết thúc trước Mở đầu trang 1)
    result.append(make_grid_table(ABBREV_ROWS, (1850, 3921, 3300), center_cols=set(), borderless=True, font_halfpt="24", row_before_dxa="80"))
    result.append(deepcopy(paras[266]))  # section break kết thúc Section 3 (số trang La Mã)

    # Tiêu đề "Mở đầu" căn giữa theo vết sửa trực tiếp của thầy Phúc (P#253)
    mo_dau_h1 = deepcopy(paras[267])
    set_ordered_child(ensure_ppr(mo_dau_h1), PPR_ORDER, "jc", {W + "val": "center"})
    result.append(mo_dau_h1)

    main_start_block_idx = len(result)

    for title, paragraphs in get_mo_dau(include_exposure):
        h(title, 2)
        add(paragraphs)
    sect4_end = deepcopy(paras[302])
    pg4 = sect4_end.find(".//w:sectPr/w:pgNumType", NS)
    if pg4 is not None:
        pg4.attrib.clear()
        pg4.set(W + "start", "1")
    result.append(sect4_end)

    # ==================== 2. CHƯƠNG 1 ====================
    h("Chương 1: Tổng quan tài liệu và cơ sở lý thuyết", 1)
    for sec_title, sec_paras in CHUONG_1_BEFORE_FIG1_1:
        level = 2 if re.match(r"^1\.\d+\.\s", sec_title) else 3
        h(sec_title, level)
        if sec_paras:
            add(sec_paras)

    # Đặt Hình 1.1 ngay sau đoạn phản xạ gương/góc đôi và TRƯỚC đoạn thuật toán Otsu & chỉ số HAND (Comment 217)
    embed_png(
        FIG_DIR / "ch1_nguyen_ly_sar_3bemat.png",
        "rIdPhucCh1Sar01",
        601,
        "Co che tan xa song radar Sentinel-1",
        "Minh họa cơ chế tán xạ sóng radar Sentinel-1 trên mặt đất khô, mặt nước ngập phẳng và vùng nhà cửa, cây cao (Nguồn: Việt hóa từ [1]).",
        15.6,
    )

    for sec_title, sec_paras in CHUONG_1_AFTER_FIG1_1_TO_EQ1:
        if sec_title == "AFTER_FIG1_1":
            add(sec_paras)
            continue
        level = 2 if re.match(r"^1\.\d+\.\s", sec_title) else 3
        h(sec_title, level)
        if sec_paras:
            add(sec_paras)
        if sec_title.startswith("1.2.3."):
            embed_png(
                FIG_DIR / "ch1_mat_cat_dem_va_day_song.png",
                "rIdPhucCh1Dem02",
                602,
                "Mat cat DEM ve tinh va day song",
                "Mặt cắt ngang qua hạ lưu sông Ba (Đông WGS 84 / UTM 49N: 314,1 km) trích xuất từ Copernicus DEM 30 m gốc (BASE), đáy lòng máng cosin (CENTRAL) và mặt nước tại 102 giờ.",
                15.6,
            )

    part2 = dict(CHUONG_1_PART2)
    add_centered_equation_row(307)   # (1)
    add(part2["AFTER_EQ1"])
    add_centered_equation_row(312)   # (2)
    add(part2["AFTER_EQ2"])
    add_centered_equation_row(314)   # (3)
    add_centered_equation_row(315)   # (4)
    add(part2["AFTER_EQ34"])

    h("1.3.2. Lưới thể tích hữu hạn, điều kiện ổn định CFL và khối GPU của BG_Flood", 3)
    add(part2["1.3.2. Lưới thể tích hữu hạn, điều kiện ổn định CFL và khối GPU của BG_Flood"])
    add_centered_equation_row(320)   # (5)
    add(part2["AFTER_EQ5_AND_BLOCKS"])
    embed_png(
        FIG_DIR / "ch1_bien_thuy_luc_va_khoi_gpu.png",
        "rIdPhucCh1Gpu03",
        603,
        "Cac dai luong thuy luc va khoi GPU 16x16",
        "Biến trạng thái tại tâm ô 30 × 30 m kèm 4 thông lượng cạnh và cấu trúc khối 16 × 16 ô bọc viền đệm halo (18 × 18) trên GPU của BG_Flood (Biên soạn từ [4]).",
        15.8,
    )

    h("1.4. Cơ sở ước lượng độ sâu lòng sông và chỉ số đánh giá", 2)
    h("1.4.1. Quan hệ hình học thủy lực ước tính độ sâu lòng dẫn", 3)
    add(part2["1.4.1. Quan hệ hình học thủy lực ước tính độ sâu lòng dẫn"])
    add_centered_equation_row(358)   # (6)
    add(part2["AFTER_EQ6"])
    add_centered_equation_row(363)   # (7)
    add(part2["AFTER_EQ7"])

    h("1.4.2. Các chỉ số định lượng đánh giá kết quả mô phỏng", 3)
    add(part2["1.4.2. Các chỉ số định lượng đánh giá kết quả mô phỏng"])
    add_centered_equation_row(1027)  # (8)
    add_centered_equation_row(1028)  # (9)
    add(part2["AFTER_EQ8_9"])

    # ==================== 3. CHƯƠNG 2 ====================
    h("Chương 2: Phương pháp nghiên cứu và quy trình thực hiện", 1)

    h("2.1. Sơ đồ tổng thể quy trình nghiên cứu", 2)
    add(SEC_2_1_INTRO)
    flowchart_png = FIG_DIR / ("so_do_quy_trinh_cuong.png" if include_exposure else "so_do_quy_trinh_phuc.png")
    embed_png(
        flowchart_png,
        "rIdPhucFlowchart01",
        701,
        "So do quy trinh nghien cuu",
        "Sơ đồ tổng thể quy trình nghiên cứu và danh mục dữ liệu của đồ án.",
    )
    add(get_sec_2_1_after_fig(include_exposure))

    h("2.2. Quy trình biên tập, xử lý và đóng gói bộ dữ liệu trên GIS", 2)
    add(SEC_2_2_INTRO)
    h("2.2.1. Đồng bộ hệ tọa độ, khung quy chiếu lưới 30 m và địa hình nền", 3)
    add(SEC_2_2_1)
    h("2.2.2. Biên tập bản đồ nhám Manning, thấm tham chiếu và mặt nạ nước", 3)
    add(SEC_2_2_2)
    h("2.2.3. Chuẩn hóa biên thủy văn, ảnh radar và đóng gói GeoDatabase", 3)
    add(SEC_2_2_3)

    h("2.3. Phương pháp đào hạ thấp lòng sông (khoét đáy) trên DEM", 2)
    add(SEC_2_3_INTRO)
    h("2.3.1. Lọc đoạn sông lớn (phạm vi B1) và ước tính độ sâu lòng dẫn", 3)
    add(SEC_2_3_1)

    h("2.3.2. Đào mặt cắt ngang lòng máng cosin và ba điều kiện an toàn", 3)
    add(SEC_2_3_2_BEFORE_EQ10)
    add_centered_equation_row(631)   # (10)
    add(SEC_2_3_2_AFTER_EQ10_BEFORE_FIG)
    embed_png(
        FIG_DIR / "09_BieuDo_PhuongPhapHieuChinhDaySong.png",
        "rIdPhucCh2Cos05",
        605,
        "Phuong phap dao ha thap long song va kiem chung kenh mau",
        "Phương pháp đào hạ thấp lòng sông: (a) Hàm trọng số mặt cắt cosin; (b) Ngưỡng sàn an toàn (−3,50 m); (c) Mặt cắt ngang tại hạ lưu sông Ba; (d) Kết quả kiểm chứng trên kênh mẫu 8.192 ô.",
    )
    add(SEC_2_3_2_AFTER_FIG)

    h("2.3.3. Đối chứng lựa chọn mặt cắt lòng máng cosin trên kênh mẫu", 3)
    add(SEC_2_3_3_SYNTHETIC)
    add_table(
        "Kết quả đối chứng hình dáng mặt cắt ngang lòng dẫn trên kênh mẫu tại thời điểm 3.600 giây",
        TAB_R3_EQVOL,
        (2871, 1750, 1500, 1600, 1350),
        center_cols={1, 2, 3, 4},
        header_spec=[
            [vmerge_start("Phương án đào mặt cắt\ntrên kênh mẫu"), vmerge_start("Tổng thể tích đào\n(m³)"), hcell("Sai số RMSE độ sâu nước h (m)", span=2), vmerge_start("Độ trùng khớp IoU\n(h > 0,3\u00a0m)")],
            [vmerge_cont(), vmerge_cont(), hcell("Tại t = 3.600\u00a0s"), hcell("Cực đại theo t"), vmerge_cont()],
        ],
    )
    add(SEC_2_3_3_AFTER_TAB)

    h("2.4. Thiết lập mô hình BG_Flood trên GPU và phương pháp đánh giá", 2)
    h("2.4.1. Nguyên tắc thiết lập miền tính, điều kiện biên và nguồn xả lũ", 3)
    add(SEC_2_4_1)

    h("2.4.2. Phương pháp thành lập bản đồ độ sâu ngập và kiểm chứng thực tế", 3)
    add(get_sec_2_4_2(include_exposure))

    # ==================== 4. CHƯƠNG 3 ====================
    c3 = build_chap3_and_conclusion(include_exposure)
    h("Chương 3: Kết quả thực nghiệm và thảo luận", 1)

    h("3.1. Khu vực nghiên cứu hạ lưu sông Ba – tỉnh Phú Yên", 2)
    add(c3["sec_3_1_before_fig"])
    embed_png(
        FIG_DIR / "01_BanDo_KhuVucNghienCuu_TinhPhuYen.png",
        "rIdPhucStudyArea01",
        710,
        "Ban do dia hinh khu vuc nghien cuu Phu Yen",
        "Bản đồ vị trí và địa hình khu vực nghiên cứu hạ lưu sông Ba – tỉnh Phú Yên, khung miền tính 63 × 63 km, bốn nguồn cấp lưu lượng sông (1)–(4), đập Đồng Cam và 41 đoạn sông lớn phạm vi B1.",
    )
    add(c3["sec_3_1_after_fig"])

    h("3.2. Cơ sở dữ liệu", 2)
    add(c3["sec_3_2_intro"])
    add_table(
        "Danh mục các bộ dữ liệu sử dụng và chuẩn hóa trên GIS trong đồ án",
        c3["tab_datasets"],
        (650, 2600, 3421, 2400),
        center_cols={0, 3},
    )

    h("3.2.1. Dữ liệu địa hình và mạng lưới sông", 3)
    add(c3["sec_3_2_1_before_fig1"])
    embed_png(
        FIG_DIR / "03_BanDo_BonLopDuLieuDiaHinh_MatDem_30m.png",
        "rIdPhucInputs02",
        711,
        "Bon lop du lieu dia hinh va mat dem 30 m",
        "Bốn lớp dữ liệu địa hình và mặt đệm không gian 30 m sau chuẩn hóa GIS: (a) Độ cao Copernicus DEM 30 m; (b) Độ dốc địa hình; (c) Chỉ số HAND 30 m; (d) Hệ số nhám Manning cơ sở n.",
    )
    add(c3["sec_3_2_1_between_figs"])
    embed_png(
        FIG_DIR / "02_BanDo_MangLuoiSongSuoi_DapDongCam.png",
        "rIdPhucRiverNet03",
        712,
        "Ban do mang luoi song suoi va dap Dong Cam",
        "Bản đồ mạng lưới sông suối HydroRIVERS, mặt nước thường xuyên 30 m, 41 đoạn sông lớn hiệu chỉnh đáy phạm vi B1, đập Đồng Cam và bốn cửa biên lưu lượng xả lũ (1)–(4).",
    )
    add(c3["sec_3_2_1_after_fig2"])

    h("3.2.2. Dữ liệu lớp phủ bề mặt và tham số ma sát – thấm", 3)
    add(c3["sec_3_2_2_before_fig"])
    embed_png(
        FIG_DIR / "04_BanDo_LopPhuBeMat_WorldCover2021.png",
        "rIdPhucWorldCover04",
        730,
        "Ban do lop phu be mat ESA WorldCover 2021",
        "Bản đồ lớp phủ bề mặt khu vực nghiên cứu năm 2021 từ dữ liệu ESA WorldCover (quy về lưới 30 m, sáu nhóm đối tượng chính).",
    )
    add(c3["sec_3_2_2_between"])
    add_table(
        "Quy đổi mã lớp phủ ESA WorldCover sang hệ số nhám Manning n và tham số thấm IL/CL trên lưới 30 m",
        c3["tab_manning"],
        (1250, 2100, 1150, 1450, 1621, 1500),
        center_cols={0, 2, 3, 4, 5},
    )
    add(c3["sec_3_2_2_after_tab"])

    h("3.2.3. Dữ liệu khí tượng – thủy văn trận lũ tháng 11/2021", 3)
    add(c3["sec_3_2_3_before_fig1"])
    embed_png(
        FIG_DIR / "06_BanDo_LuoiMuaERA5_CuaBienXaLu.png",
        "rIdPhucEra5Grid05",
        731,
        "Ban do luoi trich xuat mua ERA5 va 4 cua bien xa lu",
        "Bản đồ phân bố 16 nút lưới trích xuất mưa giờ ERA5 (khung lưới 4 × 4 phủ vùng Nam Trung Bộ – Tây Nguyên) và vị trí bốn cửa biên lưu lượng xả lũ đầu vào.",
    )
    add(c3["sec_3_2_3_between_figs"])
    embed_png(
        FIG_DIR / "10_BanDo_MienTinhToan_BienThuyVan_2021.png",
        "rIdPhucForcing04",
        713,
        "Thiet lap bien mien tinh va dien bien thuy van 11-2021",
        "Thiết lập biên miền tính và diễn biến thủy văn đợt lũ tháng 11/2021: (a) Khung miền tính 63 × 63 km, điều kiện biên và bốn vùng cấp lưu lượng sông; (b) Đường quá trình lưu lượng tại bốn vùng cấp nước; (c) Mưa giờ và mưa tích lũy ERA5 hiệu chỉnh (×2,0).",
    )
    add_table(
        "Thống kê lưu lượng bốn nguồn sông và lượng mưa tích lũy giai đoạn 0–105 giờ",
        c3["tab_forcing"],
        (2850, 2250, 1750, 2221),
        center_cols={1, 2, 3},
        header_spec=[
            [vmerge_start("Nguồn biên nước đầu vào\n(0–105 giờ)"), hcell("Đặc trưng thủy văn – mưa giai đoạn 0–105 giờ", span=3)],
            [vmerge_cont(), hcell("Cực đại 0–105h (tại 102h)"), hcell("Thời điểm đỉnh"), hcell("Tổng lượng tích lũy")],
        ],
    )
    add(c3["sec_3_2_3_after_tab"])

    h("3.2.4. Dữ liệu viễn thám Sentinel-1A và dữ liệu thực địa sưu tầm phục vụ kiểm chứng", 3)
    add(c3["sec_3_2_4_before_figs"])
    embed_png(
        FIG_DIR / "07_BanDo_HienTrangNgap_Sentinel1A_SAR.png",
        "rIdPhucSarRaw07",
        732,
        "Ban do hien trang ngap anh ve tinh Sentinel-1A SAR",
        "Bản đồ hiện trạng vùng ngập lụt trích xuất bằng phân ngưỡng Otsu từ ảnh vệ tinh Sentinel-1A SAR chụp lúc 05:36 ICT ngày 30/11/2021 (trước khi lọc bóng sườn núi bằng HAND).",
    )
    add(c3["sec_3_2_4_between"])
    embed_png(
        FIG_DIR / "08_BanDo_ViTriKhaoSat_VetLu_VungRTK.png",
        "rIdPhucFieldHwm08",
        733,
        "Ban do 20 vi tri vet lu thuc dia va vung doi sanh RTK",
        "Bản đồ phân bố 20 bản ghi vết lũ (17 vị trí tọa độ) sưu tầm dọc bờ Nam hạ lưu sông Ba [8] và phạm vi vùng đối sánh số liệu ngập bốn địa phương đồng bằng Tuy Hòa [9].",
    )
    add(c3["sec_3_2_4_after"])

    h("3.3. Thiết lập mô hình BG_Flood và kết quả hiệu chỉnh DEM tại Phú Yên", 2)
    h("3.3.1. Cấu hình miền tính và bố trí bốn hộp nguồn xả lũ", 3)
    add(c3["sec_3_3_1_before_cfg"])
    add_table(
        "Các thông số cấu hình chính của mô hình BG_Flood trên miền tính Phú Yên",
        c3["tab_bgflood_config"],
        (2450, 2900, 3721),
        center_cols={1},
    )
    add(c3["sec_3_3_1_after_cfg_fig"])
    add_table(
        "Vị trí tọa độ, diện tích hộp nguồn và vai trò thủy văn của bốn nguồn xả lũ",
        c3["tab_river_boxes"],
        (1850, 2200, 1950, 3071),
        center_cols={1, 2},
    )
    add(c3["sec_3_3_1_boxes_explain"])
    add_table(
        "Thiết lập đối chứng hai phương án mô phỏng BASE và CENTRAL trên GPU",
        c3["tab_scenario_pair"],
        (2471, 3300, 3300),
        header_spec=[
            [vmerge_start("Hạng mục thiết lập"), hcell("Cặp kịch bản địa hình đối chứng trên lưới 30 m", span=2)],
            [vmerge_cont(), hcell("Phương án địa hình gốc (BASE)"), hcell("Phương án đào lòng dẫn (CENTRAL)")],
        ],
    )

    h("3.3.2. Kết quả hiệu chỉnh địa hình lòng dẫn (phương án CENTRAL) và tác động thủy lực", 3)
    add(c3["sec_3_3_2_before_tabs"])
    add_table(
        "Phân loại các phạm vi mạng sông khảo sát và tiêu chí chọn phạm vi B1 trên GIS",
        c3["tab_river_scopes"],
        (2000, 1550, 2921, 2600),
        center_cols={1},
    )
    add(c3["sec_3_3_2_between_tabs"])
    add_table(
        "Thống kê diện tích và thể tích lòng dẫn đào hạ theo ba mức tham số (41 đoạn B1)",
        c3["tab_dem_variants"],
        (3471, 1850, 1900, 1850),
        center_cols={1, 2, 3},
        header_spec=[
            [vmerge_start("Đại lượng hình học\n(riêng 41 đoạn sông B1)"), hcell("Phương án tham số độ sâu lòng dẫn", span=3)],
            [vmerge_cont(), hcell("Mức thấp (LOW)"), hcell("Mức trung tâm (CENTRAL)"), hcell("Mức cao (HIGH)")],
        ],
    )
    add(c3["sec_3_3_2_after_variants"])
    embed_png(
        FIG_DIR / "11_BanDo_HaThapDaySong_ChenhLechNgap.png",
        "rIdPhucBedLow05",
        714,
        "Ket qua hieu chinh day song CENTRAL va tac dong thuy luc 102h",
        "Kết quả hiệu chỉnh đáy sông CENTRAL và tác động thủy lực tại 102 giờ: (a) Phân bố mức hạ thấp đáy; (b) Biểu đồ tần suất 17.373 ô đào sâu trên 1 cm; (c) Chênh lệch độ sâu ngập Δh (CENTRAL − BASE); (d) Chênh lệch cao độ mặt nước Δη (CENTRAL − BASE).",
    )
    add(c3["sec_3_3_2_between_figs"])
    embed_png(
        FIG_DIR / "ch3_bieu_do_so_sanh_7nguong_base_central.png",
        "rIdPhucDiff7Chart",
        715,
        "Bieu do so sanh 7 nguong do sau BASE CENTRAL",
        "So sánh diện tích đất liền bị ngập giữa phương án BASE và CENTRAL theo 7 ngưỡng độ sâu tại mốc 102 giờ: (a) Diện tích ngập tuyệt đối; (b) Chênh lệch diện tích và tỷ lệ giảm ngập (CENTRAL − BASE).",
    )
    add(c3["sec_3_3_2_after_tab"])

    h("3.4. Kết quả mô phỏng truyền lũ và bản đồ độ sâu ngập lụt", 2)
    h("3.4.1. Diễn biến lan truyền sóng lũ qua 35 mốc thời gian (3–105 giờ)", 3)
    add(c3["sec_3_4_1_before"])
    embed_png(
        FIG_DIR / "12_BanDo_DienBienLanTruyenLu_6MocThoiGian.png",
        "rIdPhuc4Stage08",
        717,
        "Dien bien lan truyen lu va dien tich ngap 35 moc",
        "Diễn biến lan truyền sóng lũ của phương án CENTRAL: (a)–(f) Phân bố ngập qua 6 mốc thời gian (15h, 30h, 39h, 57h, 84h và 102h đồng bộ ảnh SAR); (g) Đường cong diện tích ngập 35 khung (3–105 giờ); (h) Chênh lệch diện tích ngập (CENTRAL − BASE).",
    )
    add_table(
        "Diễn biến diện tích ngập, thể tích nước, vận tốc và lưu lượng đơn vị lòng dẫn qua 9 mốc thời gian tiêu biểu",
        c3["milestone_rows"],
        (1921, 1450, 1450, 1450, 1400, 1400),
        center_cols={1, 2, 3, 4, 5},
        header_spec=[
            [vmerge_start("Khung xuất /\nThời gian"), hcell("Diện tích đất liền ngập CENTRAL (km²)", span=2), vmerge_start("Thể tích nước\ntrên đất (triệu m³)"), hcell("Đặc trưng dòng chảy lòng dẫn", span=2)],
            [vmerge_cont(), hcell("Ngập >\u00a00,3\u00a0m"), hcell("Ngập sâu\n>\u00a01,0\u00a0m"), vmerge_cont(), hcell("Vận tốc trung bình\n|U| (m/s)"), hcell("Lưu lượng đơn vị\nq (m²/s)")],
        ],
    )
    add(c3["sec_3_4_1_after"])

    h("3.4.2. Trường vận tốc dòng chảy và lưu lượng đơn vị tại Tuy Hòa", 3)
    add(c3["sec_3_4_2_before"])
    embed_png(
        FIG_DIR / "13_BanDo_VanToc_LuuLuongDonVi_DoSauNgap_TuyHoa.png",
        "rIdPhucZoomVel10",
        719,
        "Truong dong chay va ban do ngap 6 cap Tuy Hoa 102h",
        "Trường dòng chảy và bản đồ ngập khu vực đồng bằng Tuy Hòa tại thời điểm 102 giờ (phương án CENTRAL): (a) Độ lớn vận tốc |U| và hướng dòng; (b) Lưu lượng đơn vị q = h · |U|; (c) Bản đồ phân cấp 6 cấp độ sâu ngập lụt.",
    )
    add_table(
        "Đặc trưng độ sâu, vận tốc và lưu lượng đơn vị theo ba phân vùng dòng chảy tại 102 giờ",
        c3["regime_rows"],
        (2271, 1020, 1410, 1250, 1250, 1870),
        center_cols={1, 2, 3, 4, 5},
        header_spec=[
            [vmerge_start("Phân vùng dòng chảy\n(t ≈ 102 giờ)"), vmerge_start("Diện tích\n(km²)"), vmerge_start("Độ sâu TB\nCENTRAL (m)"), hcell("Vận tốc dòng chảy |U| (m/s)", span=2), vmerge_start("Lưu lượng đơn vị TB q\nBASE / CENTRAL (m²/s)")],
            [vmerge_cont(), vmerge_cont(), vmerge_cont(), hcell("Trung vị"), hcell("Phân vị 95%"), vmerge_cont()],
        ],
    )
    add(c3["sec_3_4_2_after"])

    h("3.4.3. Bản đồ phân cấp 6 cấp độ sâu ngập lụt tại thời điểm 102 giờ", 3)
    add(c3["sec_3_4_3_before"])
    add_table(
        "Thống kê diện tích đất ngập theo 6 cấp độ sâu của phương án BASE và CENTRAL tại 102 giờ",
        c3["tab_depth_6classes"],
        (2120, 1280, 1320, 1450, 2901),
        center_cols={1, 2, 3},
        header_spec=[
            [vmerge_start("Cấp độ sâu ngập trên đất liền\n(t ≈ 102 giờ)"), hcell("Diện tích đất ngập (km²)", span=2), vmerge_start("Tỷ trọng\nCENTRAL (%)"), vmerge_start("Khu vực phân bố chính")],
            [vmerge_cont(), hcell("BASE"), hcell("CENTRAL"), vmerge_cont(), vmerge_cont()],
        ],
    )
    add(c3["sec_3_4_3_after"])

    if include_exposure:
        h("3.4.4. Ảnh hưởng ngập lụt tới dân cư, cây trồng và phân vùng cảnh báo", 3)
        add(c3["sec_3_4_4_part1"])
        add_table(
            "Diện tích đất xây dựng dân cư và đất canh tác nông nghiệp bị ngập trên 0,3 m tại 102 giờ",
            c3["tab_exposure_lulc"],
            (3071, 2000, 2000, 2000),
            center_cols={1, 2, 3},
            header_spec=[
                [vmerge_start("Nhóm đất sử dụng theo WorldCover\n(ngưỡng ngập h >\u00a00,3\u00a0m)"), hcell("Diện tích ngập và mức thay đổi tại 102 giờ (km² / ha)", span=3)],
                [vmerge_cont(), hcell("Phương án BASE"), hcell("Phương án CENTRAL"), hcell("Chênh lệch\n(CENTRAL − BASE)")],
            ],
        )
        embed_png(
            FIG_DIR / "14_BanDo_HienTrangNgap_DanCu_CayTrong_TuyHoa.png",
            "rIdPhucExpMap14",
            723,
            "Ban do ngap khu dan cu va cay trong Tuy Hoa",
            "Bản đồ phân bố khu dân cư – đô thị và vùng đất canh tác cây trồng bị ngập lụt tại đồng bằng Tuy Hòa lúc 102 giờ (phương án CENTRAL).",
        )
        add(c3["sec_3_4_4_mid"])
        embed_png(
            FIG_DIR / "ch3_bieu_do_ngap_dancu_caytrong_8huyen.png",
            "rIdPhucExpChart15",
            724,
            "Bieu do ngap dan cu va cay trong theo 8 dia phuong",
            "Thống kê diện tích khu dân cư và vùng cây trồng bị ngập lụt phân theo 8 huyện, thị xã, thành phố thuộc tỉnh Phú Yên.",
        )
        add_table(
            "Thống kê diện tích đất ngập, dân cư và cây trồng bị ngập theo 8 huyện, thị xã, thành phố tại 102 giờ",
            c3["tab_district_exposure"],
            (1651, 1550, 1600, 1170, 1850, 1250),
            center_cols={1, 2, 3, 4, 5},
            header_spec=[
                [vmerge_start("Đơn vị hành chính\n(trong miền tính)"), vmerge_start("Tổng đất ngập\nh >\u00a00,3\u00a0m\n(km² / % đất)"), hcell("Khu dân cư bị ngập", span=2), hcell("Vùng đất cây trồng bị ngập", span=2)],
                [vmerge_cont(), vmerge_cont(), hcell("Ngập >\u00a00,3\u00a0m\n(ha / %)"), hcell("Ngập\n>\u00a01\u00a0m (ha)"), hcell("Ngập >\u00a00,3\u00a0m\n(ha / %)"), hcell("Ngập\n>\u00a01\u00a0m (ha)")],
            ],
        )
        add(c3["sec_3_4_4_part2"])
        embed_png(
            FIG_DIR / "15_BanDo_PhanVung_4CapCanhBaoNguyHiemLuLut_TuyHoa.png",
            "rIdPhucWarnMap16",
            725,
            "Ban do phan vung 4 cap canh bao nguy hiem lu lut",
            "Bản đồ phân vùng 4 cấp cảnh báo nguy hiểm lũ lụt (kết hợp độ sâu h và lưu lượng đơn vị q) tại đồng bằng Tuy Hòa.",
        )
        add_table(
            "Phân cấp 4 mức cảnh báo nguy hiểm lũ lụt kèm diện tích dân cư, cây trồng trong từng cấp",
            c3["tab_warning_4levels"],
            (1550, 1750, 1250, 1100, 1200, 2221),
            center_cols={2, 3, 4},
            header_spec=[
                [vmerge_start("Cấp cảnh báo lũ lụt"), vmerge_start("Tiêu chí thủy lực\n(h và q = h·|U|)"), hcell("Diện tích ảnh hưởng theo cấp", span=3), vmerge_start("Khuyến nghị ứng phó thực tế")],
                [vmerge_cont(), vmerge_cont(), hcell("Toàn vùng\n(km² / %)"), hcell("Dân cư\n(ha)"), hcell("Cây trồng\n(ha)"), vmerge_cont()],
            ],
        )
        add(c3["sec_3_4_4_part3"])

    h("3.5. Kiểm chứng kết quả mô phỏng với ảnh Sentinel-1 và số liệu thực địa sưu tầm", 2)
    h("3.5.1. Đối chiếu không gian vùng ngập với ảnh vệ tinh Sentinel-1A SAR", 3)
    add(c3["sec_3_5_1_before"])
    embed_png(
        FIG_DIR / "16_BanDo_KiemDinhKhongGian_Sentinel1A_SAR.png",
        "rIdPhucSarVal17",
        726,
        "Ban do doi chieu vung ngap voi anh Sentinel-1",
        "Đối chiếu không gian vùng ngập mô phỏng tại 102 giờ với ảnh vệ tinh Sentinel-1A SAR (05:36 ICT, 30/11/2021): (a) Mặt nạ ngập SAR; (b) Phương án BASE (CSI = 38,55%); (c) Phương án CENTRAL (CSI = 38,27%).",
    )
    add_table(
        "Kết quả đối chiếu vùng ngập mô phỏng BASE và CENTRAL với ảnh Sentinel-1A SAR trên 2.848.260 ô hợp lệ",
        c3["tab_sar"],
        (3271, 1950, 1950, 1900),
        center_cols={1, 2, 3},
        header_spec=[
            [vmerge_start("Chỉ tiêu đối chiếu vùng hợp lệ\n(2.848.260 ô = 2.563,43 km²)"), hcell("Kết quả đối chiếu với ảnh Sentinel-1A SAR (t ≈ 102 giờ)", span=3)],
            [vmerge_cont(), hcell("Phương án BASE"), hcell("Phương án CENTRAL"), hcell("Chênh lệch\n(CENTRAL − BASE)")],
        ],
    )
    add(c3["sec_3_5_1_after"])
    add(c3["sec_3_5_1_hand_before"])
    embed_png(
        FIG_DIR / "ch3_so_sanh_sar_truoc_sau_hand.png",
        "rIdPhucSarHand18",
        728,
        "Ban do so sanh SAR truoc va sau loc HAND",
        "So sánh mặt nạ ngập ảnh vệ tinh Sentinel-1A SAR trước và sau khi lọc nhiễu bóng sườn núi bằng chỉ số HAND (≤ 15 m) và kết quả đối chiếu phương án CENTRAL.",
        16.0,
    )
    add_table(
        "So sánh chỉ số đối chiếu vùng ngập BASE và CENTRAL với ảnh Sentinel-1A SAR trước và sau khi áp dụng bộ lọc HAND",
        c3["tab_sar_hand"],
        (3271, 1900, 1950, 1950),
        center_cols={1, 2, 3},
    )
    add(c3["sec_3_5_1_hand_after"])

    h("3.5.2. Đối sánh kết quả BASE và CENTRAL với số liệu thực địa sưu tầm năm 2021", 3)
    add(c3["sec_3_5_2_before"])
    add_table(
        "Đối sánh kết quả hai phương án BASE và CENTRAL với số liệu thực địa sưu tầm năm 2021",
        c3["tab_lit"],
        (2371, 2100, 2300, 2300),
        center_cols={1, 2, 3},
        header_spec=[
            [
                vmerge_start("Tiêu chí / Đơn vị đối sánh\n(Đợt lũ 26–30/11/2021)"),
                vmerge_start("Số liệu thực địa sưu tầm\n(Nguồn [8] và Nguồn [9])"),
                hcell("Kết quả mô phỏng đồ án BG_Flood tại 102 giờ (DEM 30 m)", span=2),
            ],
            [vmerge_cont(), vmerge_cont(), hcell("Phương án DEM gốc (BASE)"), hcell("Phương án đào DEM (CENTRAL)")],
        ],
    )
    embed_png(
        FIG_DIR / "17_BieuDo_KiemDinhThucDia_RTK_20VetLu.png",
        "rIdPhucLitComp18",
        727,
        "Bieu do doi sanh BASE va CENTRAL voi Nguon 1 va Nguon 2",
        "Đối sánh kết quả hai phương án BASE và CENTRAL với số liệu thực địa sưu tầm trận lũ 11/2021: (a) Diện tích ngập bốn địa phương đồng bằng Tuy Hòa [9]; (b) Cao độ mặt nước mô phỏng so với 20 vết lũ dọc sông Ba [8].",
    )
    add(c3["sec_3_5_2_after"])

    h("3.5.3. Thảo luận khoa học và nguồn bất định của mô hình", 3)
    add(c3["sec_3_5_3"])

    h("3.6. Kết quả xây dựng Cơ sở dữ liệu địa lý (GeoDatabase) tích hợp phục vụ truy vấn và phân tích ngập lụt", 2)
    h("3.6.1. Kiến trúc phân nhóm và thông số Cơ sở dữ liệu địa lý", 3)
    add(c3["sec_3_6_1_p1"])
    embed_png(
        FIG_DIR / "ch3_geodatabase_kien_truc_4nhom.png",
        "rIdPhucGdbArch19",
        745,
        "So do kien truc Co so du lieu dia ly 4 nhom",
        "Sơ đồ mô hình dữ liệu logic – quan hệ thực thể (UML/ERD) của Cơ sở dữ liệu địa lý PhuYen_Flood_BGFlood_2021 (OGC GeoPackage liên kết 19 lớp raster GeoTIFF 30 m trong QGIS 3.44).",
    )
    add(c3["sec_3_6_1_p2"])
    add_table(
        "Tổng hợp cấu trúc, thông số kỹ thuật và kết quả kiểm định chất lượng Cơ sở dữ liệu địa lý tích hợp (PhuYen_Flood_BGFlood_2021)",
        c3["tab_geodatabase_schema"],
        (1280, 2471, 1520, 1950, 1850),
        center_cols={2},
        font_halfpt="20",
    )

    h("3.6.2. Phân tích chất lượng tích hợp và cấu trúc bảng thuộc tính liên kết", 3)
    add(c3["sec_3_6_2"])

    h("3.6.3. Kết quả truy vấn phân tích thực tế và khả năng tái sử dụng dữ liệu", 3)
    add(c3["sec_3_6_3_before"])
    add_table(
        "Tổng hợp kết quả thực thi bốn phép truy vấn SQL và hai phép truy vấn không gian trực tiếp trên tệp PhuYen_Flood_BGFlood_2021.gpkg",
        c3["tab_geodatabase_queries"],
        (1850, 2550, 4671),
        font_halfpt="20",
    )
    embed_png(
        FIG_DIR / "ch3_geodatabase_qgis_truy_van.png",
        "rIdPhucGdbQgis20",
        746,
        "Minh hoa GeoDatabase tich hop trong QGIS va ket qua truy van SQL",
        "Kết quả tích hợp không gian và truy vấn phân tích từ Cơ sở dữ liệu địa lý trong QGIS 3.44: (a) Bản đồ chồng xếp kết quả mô phỏng, mạng 41 đoạn sông B1 và 20 vết lũ sau truy vấn ST_Within và ST_Intersects (WGS 84 / UTM 49N, EPSG:32649); (b) Truy vấn SQL 1 về diện tích ngập sâu và mức giảm ngập trên 8 huyện; (c) Truy vấn SQL 2 xếp hạng 8 đoạn sông B1 hạ mực nước mạnh nhất trên hệ thống sông Ba.",
    )
    add(c3["sec_3_6_3_after"])

    # ==================== 5. KẾT LUẬN VÀ KIẾN NGHỊ ====================
    h("Kết luận và kiến nghị", 1)
    h("1. Kết luận", 2)
    add(c3["ket_luan_1"])
    h("2. Kiến nghị hướng phát triển", 2)
    add(c3["ket_luan_2"])

    main_end_block_idx = len(result)
    sect5_end = deepcopy(paras[1247])
    pg5 = sect5_end.find(".//w:sectPr/w:pgNumType", NS)
    if pg5 is not None:
        pg5.getparent().remove(pg5)
    result.append(sect5_end)

    # ==================== 6. TÀI LIỆU THAM KHẢO (10 PT + JUSTIFY THEO THẦY PHÚC) ====================
    ref_h1 = p("Tài liệu tham khảo", "Heading1")
    pb_el = ref_h1.find("w:pPr/w:pageBreakBefore", NS)
    if pb_el is not None:
        pb_el.getparent().remove(pb_el)
    result.append(ref_h1)

    bib_sdt = E.Element(W + "sdt")
    bib_pr = E.SubElement(bib_sdt, W + "sdtPr")
    bib_rpr = E.SubElement(bib_pr, W + "rPr")
    set_ordered_child(bib_rpr, RPR_ORDER, "rFonts", {W + "ascii": "Times New Roman", W + "hAnsi": "Times New Roman", W + "eastAsia": "Times New Roman"})
    set_ordered_child(bib_rpr, RPR_ORDER, "color", {W + "val": "000000"})
    set_ordered_child(bib_rpr, RPR_ORDER, "sz", {W + "val": "20"})
    set_ordered_child(bib_rpr, RPR_ORDER, "szCs", {W + "val": "20"})
    E.SubElement(bib_pr, W + "id", {W + "val": "991145805"})
    E.SubElement(bib_pr, W + "bibliography")

    bib_content = E.SubElement(bib_sdt, W + "sdtContent")
    bib_p = E.SubElement(bib_content, W + "p")
    r_beg = E.SubElement(bib_p, W + "r")
    E.SubElement(r_beg, W + "fldChar", {W + "fldCharType": "begin"})
    r_ins = E.SubElement(bib_p, W + "r")
    ins_t = E.SubElement(r_ins, W + "instrText", {XML_SPACE: "preserve"})
    ins_t.text = " BIBLIOGRAPHY \\l 1066 "
    r_sep = E.SubElement(bib_p, W + "r")
    E.SubElement(r_sep, W + "fldChar", {W + "fldCharType": "separate"})
    r_txt = E.SubElement(bib_p, W + "r")
    E.SubElement(r_txt, W + "t").text = "[Danh mục tài liệu tham khảo IEEE]"
    r_end = E.SubElement(bib_p, W + "r")
    E.SubElement(r_end, W + "fldChar", {W + "fldCharType": "end"})
    result.append(bib_sdt)

    # ==================== 7. PHỤ LỤC A & PHỤ LỤC B ====================
    def normalize_appendix_table_vn(tbl_el, compact: bool = False) -> None:
        num_re = re.compile(r"^([+-]?)(\d+)\.(\d+)$")
        font_sz_hp = "20" if compact else "22"
        for row_idx, tr_el in enumerate(tbl_el.findall("w:tr", NS)):
            trpr = tr_el.find("w:trPr", NS)
            if trpr is None:
                trpr = E.Element(W + "trPr")
                tr_el.insert(0, trpr)
            if trpr.find("w:cantSplit", NS) is None:
                E.SubElement(trpr, W + "cantSplit")
            if row_idx == 0 and trpr.find("w:tblHeader", NS) is None:
                E.SubElement(trpr, W + "tblHeader")
            if compact:
                for trh in list(trpr.findall("w:trHeight", NS)):
                    trpr.remove(trh)
            for tc_el in tr_el.findall("w:tc", NS):
                if compact:
                    tcpr_a = tc_el.find("w:tcPr", NS)
                    if tcpr_a is None:
                        tcpr_a = E.Element(W + "tcPr")
                        tc_el.insert(0, tcpr_a)
                    tcm_a = set_ordered_child(tcpr_a, TCPR_ORDER, "tcMar")
                    for side_a, mv_a in (("top", "12"), ("bottom", "12"), ("left", "55"), ("right", "55")):
                        E.SubElement(tcm_a, W + side_a, {W + "w": mv_a, W + "type": "dxa"})
                for p_el in tc_el.findall("w:p", NS):
                    ppr_a = ensure_ppr(p_el)
                    set_ordered_child(ppr_a, PPR_ORDER, "jc", {W + "val": "center"})
                    if compact:
                        set_ordered_child(ppr_a, PPR_ORDER, "spacing", {W + "before": "10", W + "after": "10", W + "line": "210", W + "lineRule": "auto"})
                    if row_idx > 0:
                        raw_val = text(p_el).strip()
                        m_num = num_re.match(raw_val)
                        if m_num:
                            sign_s, int_s, dec_s = m_num.groups()
                            if sign_s == "-":
                                sign_s = "−"
                            int_fmt = f"{int(int_s):,}".replace(",", ".")
                            rpr_old = p_el.find("w:r/w:rPr", NS)
                            for ch in list(p_el):
                                if ch.tag != W + "pPr":
                                    p_el.remove(ch)
                            rn = E.SubElement(p_el, W + "r")
                            if rpr_old is not None:
                                rn.append(deepcopy(rpr_old))
                            E.SubElement(rn, W + "t").text = f"{sign_s}{int_fmt},{dec_s}"
                    for r_el in p_el.findall("w:r", NS):
                        rpr = r_el.find("w:rPr", NS)
                        if rpr is None:
                            rpr = E.Element(W + "rPr")
                            r_el.insert(0, rpr)
                        set_ordered_child(rpr, RPR_ORDER, "rFonts", {W + "ascii": "Times New Roman", W + "hAnsi": "Times New Roman", W + "eastAsia": "Times New Roman"})
                        set_ordered_child(rpr, RPR_ORDER, "sz", {W + "val": font_sz_hp})
                        set_ordered_child(rpr, RPR_ORDER, "szCs", {W + "val": font_sz_hp})

    h("PHỤ LỤC A. BẢNG THÔNG SỐ HÌNH HỌC 41 ĐOẠN SÔNG LỚN (PHẠM VI B1)", 1)
    add("Bảng A.1 liệt kê mã đoạn sông HydroRIVERS, bề rộng mặt nước W (từ 60 m trở lên), lưu lượng trung bình nhiều năm, độ sâu lòng dẫn ước tính d của phương án CENTRAL và công thức tính áp dụng cho 41 đoạn sông lớn thuộc phạm vi B1.")
    result.append(cap("Bảng", "Thông số hình học và độ sâu ước tính của 41 đoạn sông lớn thuộc phạm vi B1"))
    tbl_app_a = deepcopy(next(el for el in original if el.tag == W + "tbl" and first_idx.get(el) == 1266))
    for marker in tbl_app_a.xpath(".//w:bookmarkStart|.//w:bookmarkEnd", namespaces=NS):
        marker.getparent().remove(marker)
    normalize_appendix_table_vn(tbl_app_a)
    result.append(tbl_app_a)
    add("Ghi chú: Tổng chiều dài 41 đoạn sông là 102,82 km (32 đoạn hệ thống sông Ba, 6 đoạn sông Bàn Thạch, 3 đoạn sông Kỳ Lộ – Ngân Sơn). Mã HYRIV là mã đoạn sông gốc trong bộ dữ liệu HydroRIVERS (trường HYRIV_ID); hậu tố _U (thượng lưu đập Đồng Cam) và _D (hạ lưu đập Đồng Cam) biểu thị hai đoạn phân tách tại tuyến công trình đầu mối, còn Q_mean là lưu lượng trung bình nhiều năm (m³/s) trích xuất từ trường DIS_AV_CMS. Ký hiệu cột “Cách tính”: T – áp dụng hàm lũy thừa (7) vùng chịu ảnh hưởng thủy triều (37 đoạn); P – áp dụng hàm lũy thừa (7) cho đoạn nội địa có nghiệm Manning dưới 0,10 m (3 đoạn); M – giải phương trình dòng chảy đều Manning (6) cho đoạn thượng lưu có độ dốc dương S > 0 (1 đoạn).")
    sp_note_a = ensure_ppr(result[-1]).find("w:spacing", NS)
    if sp_note_a is not None:
        sp_note_a.set(W + "before", "100")

    h("PHỤ LỤC B. CHUỖI DIỆN TÍCH ĐẤT NGẬP QUA 35 MỐC THỜI GIAN (3–105 GIỜ)", 1)
    add("Bảng B.1 thống kê diện tích đất liền bị ngập trên 0,3 m (lọc mặt nước thường xuyên WF ≤ 0,5) của hai phương án BASE và CENTRAL qua toàn bộ 35 khung thời gian lưu trong tệp kết quả NetCDF từ giờ thứ 3 đến giờ thứ 105.")
    result.append(cap("Bảng", "Diện tích đất ngập (h > 0,3 m) của phương án BASE và CENTRAL qua 35 mốc thời gian từ 3 đến 105 giờ"))
    tbl_app_b = deepcopy(next(el for el in original if el.tag == W + "tbl" and first_idx.get(el) == 1481))
    for marker in tbl_app_b.xpath(".//w:bookmarkStart|.//w:bookmarkEnd", namespaces=NS):
        marker.getparent().remove(marker)
    normalize_appendix_table_vn(tbl_app_b, compact=True)
    result.append(tbl_app_b)
    add("Ghi chú: Khung thứ 34 (xấp xỉ 102 giờ, ứng với 06:00 sáng ngày 30/11/2021) là mốc đối chiếu với ảnh vệ tinh Sentinel-1A chụp lúc 05:36 sáng cùng ngày.")
    sp_note_b = ensure_ppr(result[-1]).find("w:spacing", NS)
    if sp_note_b is not None:
        sp_note_b.set(W + "before", "100")

    h("PHỤ LỤC C. VIDEO MÔ PHỎNG ĐỘNG DIỄN BIẾN LAN TRUYỀN LŨ VÀ TRƯỜNG DÒNG CHẢY (3–105 GIỜ)", 1)
    add("Hai video mô phỏng diễn biến lan truyền lũ và trường dòng chảy qua 35 mốc thời gian (bước xuất 3 giờ, từ giờ thứ 3 đến giờ thứ 105) của phương án CENTRAL được kết xuất ở định dạng MP4, lưu trữ trực tuyến trên Google Drive và đóng gói kèm theo bộ dữ liệu số của đồ án (gồm tệp PhuYen_Flood_BGFlood_2021.gpkg, tệp dự án QGIS .qgz và 19 lớp GeoTIFF 30 m). Thông số kỹ thuật và đường dẫn truy cập được tổng hợp trong Bảng C.1; hai khung hình đại diện tại mốc 102 giờ (ứng với thời điểm chụp ảnh Sentinel-1A) được thể hiện trên Hình C.1 và Hình C.2.")
    rows_app_c = [
        ["Nội dung mô phỏng", "Tên tệp video đi kèm", "Thông số khung hình", "Liên kết xem trực tuyến (Google Drive)"],
        ["Video 1: Diễn biến lan truyền sóng lũ và diện tích ngập 3–105 giờ", "Mo_\u200bphong_\u200blan_\u200btruyen_\u200blu_\u200bPhuYen_\u200b3h_\u200b105h.mp4", "35 khung (3–105 h); 1.600 × 900 px", ""],
        ["Video 2: Trường vận tốc dòng chảy |U| và lưu lượng đơn vị q 3–105 giờ", "Mo_\u200bphong_\u200bdong_\u200bchay_\u200bvan_\u200btoc_\u200bTuyHoa_\u200b3h_\u200b105h.mp4", "35 khung (3–105 h); 1.600 × 850 px", ""],
    ]
    add_table(
        "Thông số kỹ thuật hai video mô phỏng động quá trình lũ tháng 11/2021 (3–105 giờ)",
        rows_app_c,
        (2050, 2250, 1821, 2950),
        center_cols={2},
    )
    tbl_c = result[-2]
    for tr_idx, (vid_url, vid_rid, vid_lbl) in enumerate([
        (VIDEO1_URL, "rIdPhucVideo1Ext", "Xem Video 1 (Google Drive)"),
        (VIDEO2_URL, "rIdPhucVideo2Ext", "Xem Video 2 (Google Drive)"),
    ], start=1):
        tc_link = tbl_c.findall("w:tr", NS)[tr_idx].findall("w:tc", NS)[3]
        for old_p in list(tc_link.findall("w:p", NS)):
            tc_link.remove(old_p)
        for p_idx, p_node in enumerate([
            (vid_lbl, "20", False),
            (vid_url, "18", True),
        ]):
            lbl_txt, sz_hp, do_wrap = p_node
            lp = E.SubElement(tc_link, W + "p")
            lp_pr = E.SubElement(lp, W + "pPr")
            set_ordered_child(lp_pr, PPR_ORDER, "pStyle", {W + "val": "Normal"})
            if tr_idx == 1:
                set_ordered_child(lp_pr, PPR_ORDER, "keepNext")
            set_ordered_child(lp_pr, PPR_ORDER, "spacing", {W + "before": "24", W + "after": "24", W + "line": "236", W + "lineRule": "auto"})
            set_ordered_child(lp_pr, PPR_ORDER, "ind", {W + "firstLine": "0"})
            set_ordered_child(lp_pr, PPR_ORDER, "jc", {W + "val": "left"})
            lp.append(make_ext_hyperlink(vid_url, lbl_txt, vid_rid, sz_halfpt=sz_hp, wrap_url=do_wrap))
    embed_png(
        FIG_DIR / "video_thumb_lan_truyen_102h.png",
        "rIdPhucVidThumb1",
        740,
        "Khung hinh 102h video lan truyen lu",
        "Khung hình đại diện tại mốc 102 giờ trích từ Video 1 mô phỏng động diễn biến lan truyền ngập lụt 3–105 giờ (phương án CENTRAL) kèm lưu lượng 4 sông, mưa giờ ERA5 và diện tích ngập.",
    )
    embed_png(
        FIG_DIR / "video_thumb_van_toc_102h.png",
        "rIdPhucVidThumb2",
        741,
        "Khung hinh 102h video van toc luu luong don vi",
        "Khung hình đại diện tại mốc 102 giờ trích từ Video 2 mô phỏng động trường vận tốc |U| (kèm vectơ hướng dòng) và lưu lượng đơn vị q = h · |U| trên đồng bằng Tuy Hòa giai đoạn 3–105 giờ.",
    )

    result.append(deepcopy(original[-1]))

    # ==================== 8. CHUYỂN ĐỔI MỌI [k] THÀNH WORD CITATION SDT THẬT (BẢO TOÀN IN ĐẬM!) ====================
    CITE_PATTERN = re.compile(r"\[(\d+)\]")

    def collect_main_paragraphs():
        p_list = []
        for el in result[main_start_block_idx:main_end_block_idx]:
            if el.tag == W + "p":
                p_list.append(el)
            elif el.tag == W + "tbl":
                # Bỏ qua bảng phương trình OMML
                if el.xpath(".//m:oMath", namespaces=NS):
                    continue
                p_list.extend(el.xpath(".//w:p", namespaces=NS))
        return p_list

    main_paragraphs = collect_main_paragraphs()

    first_appearance_legacy_ids: list[int] = []
    for p_node in main_paragraphs:
        if p_node.xpath(".//m:oMath|.//w:drawing", namespaces=NS):
            continue
        if p_node.xpath(".//w:fldSimple", namespaces=NS):
            tail_t = text(p_node[-1]) if len(p_node) > 0 and p_node[-1].tag == W + "r" else ""
            scan_t = tail_t
        else:
            scan_t = text(p_node)
        for m in CITE_PATTERN.finditer(scan_t):
            leg_id = int(m.group(1))
            if leg_id in OPEN_ACCESS_SOURCES and leg_id not in first_appearance_legacy_ids:
                first_appearance_legacy_ids.append(leg_id)

    assert len(first_appearance_legacy_ids) == len(OPEN_ACCESS_SOURCES), (
        f"Expected all {len(OPEN_ACCESS_SOURCES)} sources cited, got {len(first_appearance_legacy_ids)}: "
        f"missing={set(OPEN_ACCESS_SOURCES) - set(first_appearance_legacy_ids)}"
    )
    ieee_order_of_legacy = {leg_id: order for order, leg_id in enumerate(first_appearance_legacy_ids, 1)}
    # Đảm bảo Nguồn [1] là Lương Hữu Dũng (2024) và Nguồn [2] là Lê Đức Hạnh (2022)
    assert ieee_order_of_legacy[8] == 1 and ieee_order_of_legacy[9] == 2, (
        f"Expected [1]=LuongHuuDung2024(8) and [2]=LeDucHanh2022(9), got {ieee_order_of_legacy}"
    )

    sdt_counter = 951600000

    def make_word_citation_sdt(tag_name: str, disp_num: int, template_rpr) -> E._Element:
        nonlocal sdt_counter
        sdt_counter += 1
        sdt = E.Element(W + "sdt")
        sdt_pr = E.SubElement(sdt, W + "sdtPr")
        if template_rpr is not None:
            sdt_pr.append(deepcopy(template_rpr))
        E.SubElement(sdt_pr, W + "id", {W + "val": str(sdt_counter)})
        E.SubElement(sdt_pr, W + "citation")
        sdt_c = E.SubElement(sdt, W + "sdtContent")

        def make_r():
            r = E.SubElement(sdt_c, W + "r")
            if template_rpr is not None:
                r.append(deepcopy(template_rpr))
            return r

        r1 = make_r()
        E.SubElement(r1, W + "fldChar", {W + "fldCharType": "begin"})
        r2 = make_r()
        it = E.SubElement(r2, W + "instrText", {XML_SPACE: "preserve"})
        it.text = f"CITATION {tag_name} \\l 1066 "
        r3 = make_r()
        E.SubElement(r3, W + "fldChar", {W + "fldCharType": "separate"})
        r4 = make_r()
        r4_pr = r4.find("w:rPr", NS)
        if r4_pr is None:
            r4_pr = E.SubElement(r4, W + "rPr")
        set_ordered_child(r4_pr, RPR_ORDER, "noProof")
        E.SubElement(r4, W + "t").text = f"[{disp_num}]"
        r5 = make_r()
        E.SubElement(r5, W + "fldChar", {W + "fldCharType": "end"})
        return sdt

    total_citation_fields = 0
    for p_node in main_paragraphs:
        if p_node.xpath(".//m:oMath|.//w:drawing|.//w:fldChar", namespaces=NS):
            continue
        # Xử lý từng run riêng lẻ trong p_node -> bảo toàn 100% run in đậm `Thứ nhất..Thứ tư` cũng như dòng chú thích SEQ!
        for r_node in list(p_node.findall("w:r", NS)):
            t_node = r_node.find("w:t", NS)
            if t_node is None or not t_node.text or not CITE_PATTERN.search(t_node.text):
                continue
            raw_txt = t_node.text
            # Sắp xếp tăng dần các cụm trích dẫn liên tiếp theo số thứ tự IEEE thật trước khi tạo CITATION SDT
            def _sort_cite_group(grp_m):
                ids_g = [int(x) for x in CITE_PATTERN.findall(grp_m.group(0)) if int(x) in ieee_order_of_legacy]
                if len(ids_g) <= 1:
                    return grp_m.group(0)
                ids_sorted = sorted(ids_g, key=lambda x: ieee_order_of_legacy[x])
                return ", ".join(f"[{x}]" for x in ids_sorted)
            raw_txt = re.sub(r"\[\d+\](?:\s*,\s*\[\d+\])+", _sort_cite_group, raw_txt)
            rpr_tpl = r_node.find("w:rPr", NS)
            insert_at = list(p_node).index(r_node)
            p_node.remove(r_node)

            pos = 0
            offset = 0
            for m in CITE_PATTERN.finditer(raw_txt):
                leg_id = int(m.group(1))
                if leg_id not in OPEN_ACCESS_SOURCES:
                    continue
                before_seg = raw_txt[pos : m.start()]
                if before_seg:
                    r_b = E.Element(W + "r")
                    if rpr_tpl is not None:
                        r_b.append(deepcopy(rpr_tpl))
                    tb = E.SubElement(r_b, W + "t")
                    if before_seg.startswith(" ") or before_seg.endswith(" "):
                        tb.set(XML_SPACE, "preserve")
                    tb.text = before_seg
                    p_node.insert(insert_at + offset, r_b)
                    offset += 1
                src_meta = OPEN_ACCESS_SOURCES[leg_id]
                new_num = ieee_order_of_legacy[leg_id]
                p_node.insert(insert_at + offset, make_word_citation_sdt(src_meta["tag"], new_num, rpr_tpl))
                offset += 1
                total_citation_fields += 1
                pos = m.end()
            rem_seg = raw_txt[pos:]
            if rem_seg:
                r_e = E.Element(W + "r")
                if rpr_tpl is not None:
                    r_e.append(deepcopy(rpr_tpl))
                te = E.SubElement(r_e, W + "t")
                if rem_seg.startswith(" ") or rem_seg.endswith(" "):
                    te.set(XML_SPACE, "preserve")
                te.text = rem_seg
                p_node.insert(insert_at + offset, r_e)

    # Định dạng chỉ số dưới / chỉ số trên thật cho tất cả ký hiệu toán học trong văn xuôi & bảng
    SUB_MAP = [
        ("Δz_HAND", [("Δz", None), ("HAND", "subscript")]),
        ("δz_eff", [("δz", None), ("eff", "subscript")]),
        ("z_floor", [("z", None), ("floor", "subscript")]),
        ("z_mới", [("z", None), ("mới", "subscript")]),
        ("z_gốc", [("z", None), ("gốc", "subscript")]),
        ("z_min", [("z", None), ("min", "subscript")]),
        ("Z_thực đo", [("Z", None), ("thực đo", "subscript")]),
        ("N_hộp", [("N", None), ("hộp", "subscript")]),
        ("A_hộp", [("A", None), ("hộp", "subscript")]),
        ("u_inj", [("u", None), ("inj", "subscript")]),
        ("v_inj", [("v", None), ("inj", "subscript")]),
        ("W_tb", [("W", None), ("tb", "subscript")]),
        ("x_UL", [("x", None), ("UL", "subscript")]),
        ("y_UL", [("y", None), ("UL", "subscript")]),
        ("x_ll", [("x", None), ("ll", "subscript")]),
        ("y_ll", [("y", None), ("ll", "subscript")]),
        ("x_c", [("x", None), ("c", "subscript")]),
        ("y_r", [("y", None), ("r", "subscript")]),
        ("x_0", [("x", None), ("0", "subscript")]),
        ("y_0", [("y", None), ("0", "subscript")]),
        ("g_x", [("g", None), ("x", "subscript")]),
        ("g_y", [("g", None), ("y", "subscript")]),
        ("Rh", [("R", None), ("h", "subscript")]),
        ("q_r", [("q", None), ("r", "subscript")]),
        ("Q_bf", [("Q", None), ("bf", "subscript")]),
        ("θ_s", [("θ", None), ("s", "subscript")]),
        ("Q_mean", [("Q", None), ("mean", "subscript")]),
        ("Qmean", [("Q", None), ("mean", "subscript")]),
        ("η_mô phỏng,k", [("η", None), ("mô phỏng,k", "subscript")]),
        ("η_thực đo,k", [("η", None), ("thực đo,k", "subscript")]),
        ("Sfx", [("S", None), ("fx", "subscript")]),
        ("Sfy", [("S", None), ("fy", "subscript")]),
        ("Q^0,30", [("Q", None), ("0,30", "superscript")]),
        ("h⁴/³", [("h", None), ("4/3", "superscript")]),
        ("s/m¹/³", [("s/m", None), ("1/3", "superscript")]),
        ("10⁻⁶", [("10", None), ("−6", "superscript")]),
        ("10⁻⁵", [("10", None), ("−5", "superscript")]),
    ]
    sub_target_paragraphs = list(main_paragraphs)
    for app_el in result[main_end_block_idx:]:
        if app_el.tag == W + "sdt":
            continue
        if app_el.tag == W + "p":
            sub_target_paragraphs.append(app_el)
        else:
            sub_target_paragraphs.extend(app_el.xpath(".//w:p", namespaces=NS))
    for p_node in sub_target_paragraphs:
        for token_raw, repl_parts in SUB_MAP:
            for r_node in list(p_node.findall("w:r", NS)):
                t_node = r_node.find("w:t", NS)
                if t_node is None or not t_node.text or token_raw not in t_node.text:
                    continue
                base_rpr = r_node.find("w:rPr", NS)
                segs_split = t_node.text.split(token_raw)
                insert_pos = list(p_node).index(r_node)
                p_node.remove(r_node)
                off = 0
                for s_i, seg_txt in enumerate(segs_split):
                    if seg_txt:
                        r_n = E.Element(W + "r")
                        if base_rpr is not None:
                            r_n.append(deepcopy(base_rpr))
                        tn = E.SubElement(r_n, W + "t", {XML_SPACE: "preserve"})
                        tn.text = seg_txt
                        p_node.insert(insert_pos + off, r_n)
                        off += 1
                    if s_i < len(segs_split) - 1:
                        for sub_s, v_align in repl_parts:
                            r_sub = E.Element(W + "r")
                            rpr_s = deepcopy(base_rpr) if base_rpr is not None else E.Element(W + "rPr")
                            r_sub.append(rpr_s)
                            if v_align:
                                set_ordered_child(rpr_s, RPR_ORDER, "vertAlign", {W + "val": v_align})
                            ts = E.SubElement(r_sub, W + "t", {XML_SPACE: "preserve"})
                            ts.text = sub_s
                            p_node.insert(insert_pos + off, r_sub)
                            off += 1

    def protect_inline_refs(p_el: E._Element) -> None:
        if p_el.xpath(".//m:oMath|.//w:drawing", namespaces=NS):
            return
        for ch in list(p_el):
            if ch.tag != W + "r":
                continue
            t_el = ch.find("w:t", NS)
            if t_el is None or not t_el.text:
                continue
            new_t = re.sub(
                r"\b(Hình|hình|Bảng|bảng|Mục|mục|Phụ[\s\u00a0]lục|phụ[\s\u00a0]lục)\s+(\d+(?:\.\d+)+|[A-C]\.\d+)\b",
                lambda m: m.group(1).replace(" ", "\u00a0") + "\u00a0" + m.group(2),
                t_el.text,
            )
            new_t = re.sub(
                r"\b(Chương|Phụ[\s\u00a0]lục|Mục)\s+(\d+|[A-C])\b",
                lambda m: m.group(1).replace(" ", "\u00a0") + "\u00a0" + m.group(2),
                new_t,
            )
            new_t = re.sub(
                r"(\d)\s+(km²|km|ha|m³/s|m²/s|m/s|s/m|mm/h|mm|cm|m|giờ|h|s|ô|GB|MB|KB|%)(?![\w\u00C0-\u024F\u1E00-\u1EFF])",
                lambda m: m.group(1) + "\u00a0" + m.group(2),
                new_t,
            )
            if new_t != t_el.text:
                t_el.text = new_t
                t_el.set(XML_SPACE, "preserve")

    # Chống từ lẻ cô lập (orphan word) ở dòng cuối các đoạn văn xuôi, tiêu đề và chú thích bằng khoảng trắng không ngắt (\u00A0)
    def apply_orphan_word_protection(p_el: E._Element) -> None:
        if p_el.xpath(".//m:oMath|.//w:drawing", namespaces=NS):
            return
        nodes = []
        for ch in list(p_el):
            if ch.tag == W + "r":
                t_el = ch.find("w:t", NS)
                if t_el is not None and t_el.text:
                    nodes.append((t_el, True))
            elif ch.tag == W + "sdt":
                disp = "".join(ch.xpath(".//w:sdtContent//w:t/text()", namespaces=NS))
                if disp:
                    nodes.append((disp, False))
            elif ch.tag == W + "fldSimple":
                disp = "".join(ch.xpath(".//w:t/text()", namespaces=NS))
                if disp:
                    nodes.append((disp, False))
        full_disp = "".join(item.text if is_mod else item for item, is_mod in nodes)
        if len(full_disp.strip()) < 18:
            return
        # Quét ngược các vị trí khoảng trắng thường có thể thay bằng \u00A0
        tail_len = 0
        spaces_bound = 0
        for item, is_mod in reversed(nodes):
            if not is_mod:
                tail_len += len(item)
                continue
            txt_chars = list(item.text)
            changed = False
            for idx_c in range(len(txt_chars) - 1, -1, -1):
                c = txt_chars[idx_c]
                tail_len += 1
                if c == "\u00a0":
                    spaces_bound += 1
                elif c == " ":
                    # Luôn ràng ít nhất 1 khoảng trắng cuối (dù đi trước chữ/citation dài tới 38 ký tự),
                    # và ràng khoảng trắng thứ 2 nếu cụm đuôi vẫn gọn <= 28 ký tự để giữ tối thiểu 2-3 từ/dòng
                    if (spaces_bound == 0 and tail_len <= 38) or (spaces_bound < 2 and tail_len <= 28):
                        txt_chars[idx_c] = "\u00a0"
                        changed = True
                        spaces_bound += 1
                elif c == "–" and tail_len <= 18 and idx_c > 0 and idx_c + 1 < len(txt_chars):
                    if txt_chars[idx_c - 1].isdigit() and txt_chars[idx_c + 1].isdigit():
                        # Tránh ngắt đôi chuỗi ngày/giờ ở cuối đoạn bằng Word Joiner quanh dấu en-dash
                        txt_chars[idx_c] = "\u2060–\u2060"
                        changed = True
                if spaces_bound >= 2 and tail_len > 28:
                    break
            if changed:
                item.text = "".join(txt_chars)
                item.set(XML_SPACE, "preserve")
            if spaces_bound >= 2 or tail_len > 45:
                break

    for el in result:
        if el.tag == W + "p":
            ps_el = el.find("w:pPr/w:pStyle", NS)
            if ps_el is not None and ps_el.get(W + "val", "").startswith(("Heading", "TOC", "TableofFigures", "Caption")):
                continue
            protect_inline_refs(el)
            apply_orphan_word_protection(el)
        elif el.tag == W + "tbl":
            for tp in el.xpath(".//w:p", namespaces=NS):
                protect_inline_refs(tp)

    # ==================== 9. TẠO customXml/item1.xml CHUẨN IEEE 24 NGUỒN MỞ ====================
    B_NS = "http://schemas.openxmlformats.org/officeDocument/2006/bibliography"
    B = "{" + B_NS + "}"
    sources_root = E.Element(
        B + "Sources",
        {"SelectedStyle": "\\IEEE2006OfficeOnline.xsl", "StyleName": "IEEE", "Version": "2006"},
        nsmap={"b": B_NS, None: B_NS},
    )

    ordered_records_manifest = []
    for order_idx, leg_id in enumerate(first_appearance_legacy_ids, 1):
        meta = OPEN_ACCESS_SOURCES[leg_id]
        s_el = E.SubElement(sources_root, B + "Source")
        E.SubElement(s_el, B + "Tag").text = meta["tag"]
        src_type = meta.get("source_type", "DocumentFromInternetSite")
        E.SubElement(s_el, B + "SourceType").text = src_type
        guid_str = "{" + str(uuid.uuid5(uuid.NAMESPACE_URL, meta["url"])).upper() + "}"
        E.SubElement(s_el, B + "Guid").text = guid_str

        auth_outer = E.SubElement(s_el, B + "Author")
        auth_inner = E.SubElement(auth_outer, B + "Author")
        if src_type == "JournalArticle" and meta.get("authors_person"):
            nl = E.SubElement(auth_inner, B + "NameList")
            for last_nm, first_nm in meta["authors_person"]:
                pers = E.SubElement(nl, B + "Person")
                E.SubElement(pers, B + "Last").text = last_nm
                if first_nm:
                    E.SubElement(pers, B + "First").text = first_nm
        else:
            E.SubElement(auth_inner, B + "Corporate").text = meta["author"]

        E.SubElement(s_el, B + "Title").text = meta["title"]
        if src_type == "JournalArticle":
            E.SubElement(s_el, B + "JournalName").text = meta["journal_name"]
            E.SubElement(s_el, B + "Year").text = meta["year"]
            if meta.get("volume"):
                E.SubElement(s_el, B + "Volume").text = meta["volume"]
            if meta.get("issue"):
                E.SubElement(s_el, B + "Issue").text = meta["issue"]
            if meta.get("pages"):
                E.SubElement(s_el, B + "Pages").text = meta["pages"]
            if meta.get("doi"):
                E.SubElement(s_el, B + "StandardNumber").text = f"DOI: {meta['doi']}"
        else:
            E.SubElement(s_el, B + "ProductionCompany").text = meta["publisher"]
            E.SubElement(s_el, B + "Year").text = meta["year"]
        E.SubElement(s_el, B + "URL").text = meta["url"]
        E.SubElement(s_el, B + "YearAccessed").text = "2026"
        E.SubElement(s_el, B + "MonthAccessed").text = "11"
        E.SubElement(s_el, B + "DayAccessed").text = "26"
        E.SubElement(s_el, B + "RefOrder").text = str(order_idx)

        ordered_records_manifest.append({
            "ieee_number": order_idx,
            "legacy_id": leg_id,
            **meta,
        })

    package["customXml/item1.xml"] = E.tostring(sources_root, xml_declaration=True, encoding="UTF-8", standalone=False)
    package["customXml/itemProps1.xml"] = (
        '<?xml version="1.0" encoding="UTF-8" standalone="no"?>'
        '<ds:datastoreItem ds:itemID="{9013FEF1-8168-4585-A3A1-4595F89AFF60}" '
        'xmlns:ds="http://schemas.openxmlformats.org/officeDocument/2006/customXml">'
        '<ds:schemaRefs><ds:schemaRef ds:uri="http://schemas.openxmlformats.org/officeDocument/2006/bibliography"/></ds:schemaRefs>'
        "</ds:datastoreItem>"
    ).encode("utf-8")
    package["customXml/_rels/item1.xml.rels"] = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/customXmlProps" Target="itemProps1.xml"/>'
        "</Relationships>"
    ).encode("utf-8")

    E.SubElement(
        rels,
        REL + "Relationship",
        {
            "Id": "rIdCustomBib01",
            "Type": "http://schemas.openxmlformats.org/officeDocument/2006/relationships/customXml",
            "Target": "../customXml/item1.xml",
        },
    )

    ct_root = E.fromstring(package["[Content_Types].xml"])
    CT_NS = "{http://schemas.openxmlformats.org/package/2006/content-types}"
    if not any(el.get("Extension") == "xml" for el in ct_root.findall(CT_NS + "Default")):
        E.SubElement(ct_root, CT_NS + "Default", {"Extension": "xml", "ContentType": "application/xml"})
    if not any(el.get("Extension") == "jpg" for el in ct_root.findall(CT_NS + "Default")):
        E.SubElement(ct_root, CT_NS + "Default", {"Extension": "jpg", "ContentType": "image/jpeg"})
    if not any(el.get("PartName") == "/customXml/itemProps1.xml" for el in ct_root.findall(CT_NS + "Override")):
        E.SubElement(
            ct_root,
            CT_NS + "Override",
            {"PartName": "/customXml/itemProps1.xml", "ContentType": "application/vnd.openxmlformats-officedocument.customXmlProperties+xml"},
        )
    package["[Content_Types].xml"] = E.tostring(ct_root, xml_declaration=True, encoding="UTF-8", standalone=True)

    # ==================== 10. KIỂM TRA ĐÁNH SỐ HÌNH, BẢNG & 10 PHƯƠNG TRÌNH OMML ====================
    ch3_f_cnt = c3["labels"]["ch3_fig_count"]
    ch3_t_cnt = c3["labels"]["ch3_tab_count"]
    expected_fig_nums = ["1.1", "1.2", "1.3", "2.1", "2.2"] + [f"3.{i}" for i in range(1, ch3_f_cnt + 1)] + ["C.1", "C.2"]
    expected_tab_nums = ["2.1"] + [f"3.{i}" for i in range(1, ch3_t_cnt + 1)] + ["A.1", "B.1", "C.1"]
    assert all_caption_numbers["Hình"] == expected_fig_nums, f"Fig mismatch: {all_caption_numbers['Hình']} vs {expected_fig_nums}"
    assert all_caption_numbers["Bảng"] == expected_tab_nums, f"Tab mismatch: {all_caption_numbers['Bảng']} vs {expected_tab_nums}"
    assert eq_counter == 10, f"Expected 10 OMML equations, got {eq_counter}"

    for el in result:
        for marker in el.xpath(".//w:lastRenderedPageBreak", namespaces=NS):
            marker.getparent().remove(marker)
    for el in list(body):
        body.remove(el)
    for el in result:
        body.append(el)

    package["word/document.xml"] = E.tostring(doc, xml_declaration=True, encoding="UTF-8", standalone=True)
    package["word/_rels/document.xml.rels"] = E.tostring(rels, xml_declaration=True, encoding="UTF-8", standalone=True)
    settings = E.fromstring(package["word/settings.xml"])
    update = settings.find("w:updateFields", NS)
    if update is None:
        update = E.SubElement(settings, W + "updateFields")
    update.set(W + "val", "true")
    package["word/settings.xml"] = E.tostring(settings, xml_declaration=True, encoding="UTF-8", standalone=True)

    with zipfile.ZipFile(stage_docx, "w", zipfile.ZIP_DEFLATED) as zout:
        for name, data in package.items():
            zout.writestr(name, data)

    assert sha256(SOURCE_TEMPLATE) == sha_tpl_before, "SOURCE_TEMPLATE modified!"

    manifest = {
        "mode": mode,
        "include_exposure": include_exposure,
        "stage_file": str(stage_docx),
        "target_file": str(target_docx),
        "figures_count": len(all_caption_numbers["Hình"]),
        "tables_count": len(all_caption_numbers["Bảng"]),
        "expected_fig_nums": expected_fig_nums,
        "expected_tab_nums": expected_tab_nums,
        "equations_count": eq_counter,
        "references_count": len(ordered_records_manifest),
        "in_text_word_citation_sdts": total_citation_fields,
        "sections_count": len(doc.xpath(".//w:sectPr", namespaces=NS)),
        "ieee_ordered_sources": ordered_records_manifest,
    }
    manifest_json.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[Build Stage OK: mode={mode}] figs={manifest['figures_count']}, tabs={manifest['tables_count']}, cites={total_citation_fields}, refs={len(ordered_records_manifest)}")
    return manifest


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Build UET thesis DOCX stage from modular chapter sources")
    ap.add_argument("--mode", choices=["phuc", "cuong", "both"], default="phuc")
    ap.add_argument("--figures-dir", type=Path, default=None, help="Directory containing PNG/JPG thesis figures")
    ap.add_argument("--output-dir", type=Path, default=None, help="Output directory for generated DOCX/manifest")
    args = ap.parse_args()
    if args.figures_dir is not None:
        FIG_DIR = args.figures_dir.resolve()
    if args.output_dir is not None:
        OUT_DIR = args.output_dir.resolve()
    modes = ["phuc", "cuong"] if args.mode == "both" else [args.mode]
    for m_name in modes:
        build_stage_for_mode(m_name)
