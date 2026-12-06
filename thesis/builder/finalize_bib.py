# -*- coding: utf-8 -*-
"""
Hoàn thiện bảng Tài liệu tham khảo IEEE bên trong tệp QA Word sau khi Word COM cập nhật trường:
- Cỡ chữ 10 pt (`w:sz="20"`, `w:szCs="20"`) và căn đều hai bên (`w:jc w:val="both"`) theo đúng chỉnh sửa trực tiếp của ThS. Hoàng Tích Phúc (TBL#23).
- Giữ nguyên chữ nghiêng tên tạp chí của `JournalArticle`, bọc 100% URL nguồn mở bằng `<w:hyperlink>` bấm vào được và khóa `w:fldLock="true"`.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys
import unicodedata
import zipfile
from lxml import etree as E

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent
OUT_DIR = ROOT / "output"
NS = {
    "w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
}
W = "{" + NS["w"] + "}"
R = "{" + NS["r"] + "}"
REL = "{http://schemas.openxmlformats.org/package/2006/relationships}"
XML_SPACE = "{http://www.w3.org/XML/1998/namespace}space"


def finalize_bib(mode: str) -> None:
    qa_docx = OUT_DIR / f"qa_{mode}.docx"
    manifest = json.loads((OUT_DIR / f"build_manifest_{mode}.json").read_text(encoding="utf-8"))
    expected_meta = {item["ieee_number"]: item for item in manifest["ieee_ordered_sources"]}

    with zipfile.ZipFile(qa_docx, "r") as z:
        pkg = {name: z.read(name) for name in z.namelist()}

    doc = E.fromstring(pkg["word/document.xml"])
    rels = E.fromstring(pkg["word/_rels/document.xml.rels"])

    bib_sdt = doc.xpath(".//w:sdt[.//w:bibliography]", namespaces=NS)[0]
    bib_tbl = bib_sdt.find(".//w:tbl", NS)
    assert bib_tbl is not None, "Bibliography table not found after Word COM update!"

    tbl_pr = bib_tbl.find("w:tblPr", NS)
    tbl_w = tbl_pr.find("w:tblW", NS)
    if tbl_w is not None:
        tbl_w.set(W + "w", "9071")
        tbl_w.set(W + "type", "dxa")
    if tbl_pr.find("w:tblLayout", NS) is None:
        E.SubElement(tbl_pr, W + "tblLayout", {W + "type": "fixed"})

    grid = bib_tbl.find("w:tblGrid", NS)
    cols = grid.findall("w:gridCol", NS)
    cols[0].set(W + "w", "680")
    cols[1].set(W + "w", "8391")

    for fc in bib_sdt.xpath(".//w:fldChar[@w:fldCharType='begin']", namespaces=NS):
        fc.set(W + "fldLock", "true")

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

    def set_ordered(parent: E._Element, order_list: list[str], tag_local: str, attrib: dict | None = None) -> E._Element:
        for old_c in list(parent.findall(W + tag_local)):
            parent.remove(old_c)
        new_el = E.Element(W + tag_local, attrib or {})
        target_rank = order_list.index(tag_local) if tag_local in order_list else len(order_list)
        for idx_c, ch in enumerate(list(parent)):
            ch_local = ch.tag.split("}")[-1]
            ch_rank = order_list.index(ch_local) if ch_local in order_list else len(order_list)
            if ch_rank > target_rank:
                parent.insert(idx_c, new_el)
                return new_el
        parent.append(new_el)
        return new_el

    def make_styled_run(s_val: str, italic: bool = False):
        r_el = E.Element(W + "r")
        rpr = E.SubElement(r_el, W + "rPr")
        set_ordered(rpr, RPR_ORDER, "rFonts", {W + "ascii": "Times New Roman", W + "hAnsi": "Times New Roman", W + "eastAsia": "Times New Roman"})
        if italic:
            set_ordered(rpr, RPR_ORDER, "i")
            set_ordered(rpr, RPR_ORDER, "iCs")
        set_ordered(rpr, RPR_ORDER, "noProof")
        set_ordered(rpr, RPR_ORDER, "color", {W + "val": "000000"})
        set_ordered(rpr, RPR_ORDER, "sz", {W + "val": "20"})
        set_ordered(rpr, RPR_ORDER, "szCs", {W + "val": "20"})
        t_el = E.SubElement(r_el, W + "t", {XML_SPACE: "preserve"})
        t_el.text = s_val
        return r_el

    hl_count = 0
    for row_idx, tr in enumerate(bib_tbl.findall("w:tr", NS), 1):
        tr_pr = tr.find("w:trPr", NS)
        if tr_pr is None:
            tr_pr = E.Element(W + "trPr")
            tr.insert(0, tr_pr)
        if tr_pr.find("w:cantSplit", NS) is None:
            E.SubElement(tr_pr, W + "cantSplit")
        tcs = tr.findall("w:tc", NS)
        meta = expected_meta[row_idx]
        expected_url = meta["url"]

        # Cột 1: [1]..[21] cỡ chữ 10 pt căn giữa gọn như TBL#23 của thầy Phúc
        tc0_w = tcs[0].find("w:tcPr/w:tcW", NS)
        if tc0_w is not None:
            tc0_w.set(W + "w", "680")
            tc0_w.set(W + "type", "dxa")
        for tc_m_el in (tcs[0], tcs[1]):
            tcpr_m = tc_m_el.find("w:tcPr", NS)
            if tcpr_m is None:
                tcpr_m = E.Element(W + "tcPr")
                tc_m_el.insert(0, tcpr_m)
            for old_m in list(tcpr_m.findall("w:tcMar", NS)):
                tcpr_m.remove(old_m)
            tcmar = E.SubElement(tcpr_m, W + "tcMar")
            E.SubElement(tcmar, W + "top", {W + "w": "12", W + "type": "dxa"})
            E.SubElement(tcmar, W + "bottom", {W + "w": "12", W + "type": "dxa"})
        for p0 in tcs[0].findall("w:p", NS):
            ppr0 = p0.find("w:pPr", NS)
            if ppr0 is None:
                ppr0 = E.Element(W + "pPr")
                p0.insert(0, ppr0)
            set_ordered(ppr0, PPR_ORDER, "spacing", {W + "before": "4", W + "after": "14", W + "line": "230", W + "lineRule": "auto"})
            set_ordered(ppr0, PPR_ORDER, "ind", {W + "left": "0", W + "hanging": "0", W + "firstLine": "0"})
            set_ordered(ppr0, PPR_ORDER, "jc", {W + "val": "center"})
            for r0 in p0.findall("w:r", NS):
                rpr0 = r0.find("w:rPr", NS)
                if rpr0 is None:
                    rpr0 = E.SubElement(r0, W + "rPr")
                set_ordered(rpr0, RPR_ORDER, "rFonts", {W + "ascii": "Times New Roman", W + "hAnsi": "Times New Roman", W + "eastAsia": "Times New Roman"})
                set_ordered(rpr0, RPR_ORDER, "sz", {W + "val": "20"})
                set_ordered(rpr0, RPR_ORDER, "szCs", {W + "val": "20"})

        # Cột 2: Nội dung tài liệu cỡ chữ 10 pt + căn đều Justify (`jc="both"`)
        tc1_w = tcs[1].find("w:tcPr/w:tcW", NS)
        if tc1_w is not None:
            tc1_w.set(W + "w", "8391")
            tc1_w.set(W + "type", "dxa")

        p1 = tcs[1].find("w:p", NS)
        ppr1 = p1.find("w:pPr", NS)
        if ppr1 is None:
            ppr1 = E.Element(W + "pPr")
            p1.insert(0, ppr1)
        set_ordered(ppr1, PPR_ORDER, "spacing", {W + "before": "4", W + "after": "14", W + "line": "230", W + "lineRule": "auto"})
        set_ordered(ppr1, PPR_ORDER, "ind", {W + "left": "0", W + "hanging": "0", W + "firstLine": "0"})
        set_ordered(ppr1, PPR_ORDER, "jc", {W + "val": "both"})

        segs = []
        for r_node in p1.findall("w:r", NS):
            t_val = unicodedata.normalize("NFC", "".join(r_node.xpath(".//w:t/text()", namespaces=NS)))
            if not t_val:
                continue
            t_val = re.sub(r"(pp\.\s*\d+)-(\d+)", r"\1–\2", t_val)
            is_ital = r_node.find("w:rPr/w:i", NS) is not None
            if segs and segs[-1][1] == is_ital:
                segs[-1] = (segs[-1][0] + t_val, is_ital)
            else:
                segs.append((t_val, is_ital))

        full_txt = "".join(s for s, _ in segs)
        for ch in list(p1):
            if ch.tag != W + "pPr":
                p1.remove(ch)

        hl_count += 1
        rid = f"rIdOpenAccessUrl{hl_count:02d}"
        for old_rel in list(rels.findall(REL + "Relationship")):
            if old_rel.get("Id") == rid:
                rels.remove(old_rel)
        E.SubElement(
            rels,
            REL + "Relationship",
            {"Id": rid, "Type": NS["r"] + "/hyperlink", "Target": expected_url, "TargetMode": "External"},
        )

        hl_el = E.Element(W + "hyperlink", {R + "id": rid, W + "history": "1"})
        # Chia URL dài thành nhiều run riêng theo dấu phân tách (sau https://) kèm \u200b để Word 16 ngắt dòng mượt mà dưới chế độ Justify
        raw_url = expected_url
        if raw_url.startswith("https://"):
            hl_chunks = ["https://"]
            rest_u = raw_url[8:]
        elif raw_url.startswith("http://"):
            hl_chunks = ["http://"]
            rest_u = raw_url[7:]
        else:
            hl_chunks = []
            rest_u = raw_url
        for part_u in re.findall(r"[^/\-_?&=%]+(?:%20|[/?&_=\-])?", rest_u):
            if part_u:
                hl_chunks.append(part_u)
        for ch_idx, chunk_s in enumerate(hl_chunks):
            r_hl = E.SubElement(hl_el, W + "r")
            rpr_hl = E.SubElement(r_hl, W + "rPr")
            set_ordered(rpr_hl, RPR_ORDER, "rStyle", {W + "val": "Hyperlink"})
            set_ordered(rpr_hl, RPR_ORDER, "rFonts", {W + "ascii": "Times New Roman", W + "hAnsi": "Times New Roman", W + "eastAsia": "Times New Roman"})
            set_ordered(rpr_hl, RPR_ORDER, "noProof")
            set_ordered(rpr_hl, RPR_ORDER, "color", {W + "val": "0563C1"})
            set_ordered(rpr_hl, RPR_ORDER, "sz", {W + "val": "20"})
            set_ordered(rpr_hl, RPR_ORDER, "szCs", {W + "val": "20"})
            set_ordered(rpr_hl, RPR_ORDER, "u", {W + "val": "single"})
            t_hl = E.SubElement(r_hl, W + "t")
            t_hl.text = chunk_s + ("\u200b" if (len(raw_url) > 24 and ch_idx < len(hl_chunks) - 1) else "")

        if expected_url in full_txt:
            prefix, suffix = full_txt.split(expected_url, 1)
            suffix = re.sub(r"^\.\s*", " ", suffix)
            suffix = re.sub(
                r"\[\s*Đã\s+truy\s+cập[:\s]+(\d{1,2})[\s/.-]+(\d{1,2})[\s/.-]+(\d{4})\s*\]",
                lambda m: f"[Đã truy cập: {int(m.group(1)):02d}/{int(m.group(2)):02d}/{m.group(3)}]",
                suffix,
            )
            rem = len(prefix)
            for seg_s, seg_it in segs:
                if rem <= 0:
                    break
                take = seg_s[:rem]
                p1.append(make_styled_run(take, italic=seg_it))
                rem -= len(take)
            p1.append(hl_el)
            if suffix:
                p1.append(make_styled_run(suffix, italic=False))
        else:
            for idx_sg, (seg_s, seg_it) in enumerate(segs):
                if idx_sg == len(segs) - 1:
                    seg_s = seg_s.rstrip()
                p1.append(make_styled_run(seg_s, italic=seg_it))
            doi_str = f" doi: {meta['doi']}." if meta.get("doi") else ""
            p1.append(make_styled_run(f"{doi_str} [Trực tuyến]. Available: ", italic=False))
            p1.append(hl_el)
            p1.append(make_styled_run(" [Đã truy cập: 26/11/2026].", italic=False))

    assert hl_count == len(expected_meta), f"Expected {len(expected_meta)} URLs wrapped, got {hl_count}"

    # Thu gọn các đoạn <w:p> bao quanh bảng BIBLIOGRAPHY bên trong <w:sdtContent> để tránh tràn 1 dòng rỗng tạo trang trắng trước PHỤ LỤC A
    sdt_content = bib_sdt.find("w:sdtContent", NS)
    if sdt_content is not None:
        for ch_el in list(sdt_content):
            if ch_el.tag != W + "p":
                continue
            has_fld = bool(ch_el.xpath(".//w:fldChar", namespaces=NS))
            has_txt = bool("".join(ch_el.xpath(".//w:t/text()", namespaces=NS)).strip())
            if not has_fld and not has_txt:
                sdt_content.remove(ch_el)
                continue
            for lpb in ch_el.xpath(".//w:lastRenderedPageBreak", namespaces=NS):
                lpb.getparent().remove(lpb)
            ppr_w = ch_el.find("w:pPr", NS)
            if ppr_w is None:
                ppr_w = E.Element(W + "pPr")
                ch_el.insert(0, ppr_w)
            set_ordered(ppr_w, PPR_ORDER, "spacing", {W + "before": "0", W + "after": "0", W + "line": "20", W + "lineRule": "exact"})
            set_ordered(ppr_w, PPR_ORDER, "ind", {W + "left": "0", W + "firstLine": "0"})
            set_ordered(ppr_w, PPR_ORDER, "jc", {W + "val": "left"})
            rpr_w = ppr_w.find("w:rPr", NS)
            if rpr_w is None:
                rpr_w = set_ordered(ppr_w, PPR_ORDER, "rPr")
            set_ordered(rpr_w, RPR_ORDER, "sz", {W + "val": "2"})
            set_ordered(rpr_w, RPR_ORDER, "szCs", {W + "val": "2"})
            for r_w in ch_el.findall("w:r", NS):
                rr_pr = r_w.find("w:rPr", NS)
                if rr_pr is None:
                    rr_pr = E.Element(W + "rPr")
                    r_w.insert(0, rr_pr)
                set_ordered(rr_pr, RPR_ORDER, "sz", {W + "val": "2"})
                set_ordered(rr_pr, RPR_ORDER, "szCs", {W + "val": "2"})

    # Thu gọn mọi đoạn rỗng kết thúc trường (vd sau DANH MỤC BẢNG / HÌNH ẢNH / MỤC LỤC) để không bị tràn sang trang trắng
    for p_el in doc.xpath("./w:body/w:p", namespaces=NS):
        if not p_el.xpath(".//w:fldChar[@w:fldCharType='end']", namespaces=NS):
            continue
        if p_el.xpath(".//w:sectPr", namespaces=NS):
            continue
        if "".join(p_el.xpath(".//w:t/text()", namespaces=NS)).strip():
            continue
        for lpb in p_el.xpath(".//w:lastRenderedPageBreak", namespaces=NS):
            lpb.getparent().remove(lpb)
        ppr_f = p_el.find("w:pPr", NS)
        if ppr_f is None:
            ppr_f = E.Element(W + "pPr")
            p_el.insert(0, ppr_f)
        set_ordered(ppr_f, PPR_ORDER, "spacing", {W + "before": "0", W + "after": "0", W + "line": "20", W + "lineRule": "exact"})
        set_ordered(ppr_f, PPR_ORDER, "ind", {W + "left": "0", W + "firstLine": "0"})
        set_ordered(ppr_f, PPR_ORDER, "jc", {W + "val": "left"})
        rpr_f = ppr_f.find("w:rPr", NS)
        if rpr_f is None:
            rpr_f = set_ordered(ppr_f, PPR_ORDER, "rPr")
        set_ordered(rpr_f, RPR_ORDER, "sz", {W + "val": "2"})
        set_ordered(rpr_f, RPR_ORDER, "szCs", {W + "val": "2"})
        for r_f in p_el.findall("w:r", NS):
            rr_f = r_f.find("w:rPr", NS)
            if rr_f is None:
                rr_f = E.Element(W + "rPr")
                r_f.insert(0, rr_f)
            set_ordered(rr_f, RPR_ORDER, "sz", {W + "val": "2"})
            set_ordered(rr_f, RPR_ORDER, "szCs", {W + "val": "2"})

    # Chuẩn hóa thụt lề phải (w:right="560"), tab chấm dẫn (leader="dot" ở 9071), căn trái & định dạng in đậm cho mọi mục TOC/LOF/LOT
    for p_toc in doc.xpath(".//w:body//w:p", namespaces=NS):
        ps_el = p_toc.find("w:pPr/w:pStyle", NS)
        if ps_el is None:
            continue
        pstyle = ps_el.get(W + "val")
        if pstyle not in ("TOC1", "TOC2", "TOC3", "TableofFigures"):
            continue
        ppr_t = p_toc.find("w:pPr", NS)
        tabs_t = set_ordered(ppr_t, PPR_ORDER, "tabs")
        E.SubElement(tabs_t, W + "tab", {W + "val": "right", W + "leader": "dot", W + "pos": "9071"})
        left_val = "0"
        if pstyle == "TOC2":
            left_val = "260"
        elif pstyle == "TOC3":
            left_val = "510"
        set_ordered(ppr_t, PPR_ORDER, "ind", {W + "left": left_val, W + "right": "560", W + "firstLine": "0"})
        set_ordered(ppr_t, PPR_ORDER, "jc", {W + "val": "left"})
        is_toc1 = pstyle == "TOC1"
        for r_t in p_toc.xpath(".//w:r", namespaces=NS):
            if r_t.find("w:t", NS) is None and r_t.find("w:tab", NS) is None:
                continue
            rpr_t = r_t.find("w:rPr", NS)
            if rpr_t is None:
                rpr_t = E.Element(W + "rPr")
                r_t.insert(0, rpr_t)
            if is_toc1:
                set_ordered(rpr_t, RPR_ORDER, "b")
                set_ordered(rpr_t, RPR_ORDER, "bCs")
            else:
                set_ordered(rpr_t, RPR_ORDER, "b", {W + "val": "0"})
                set_ordered(rpr_t, RPR_ORDER, "bCs", {W + "val": "0"})

    settings = E.fromstring(pkg["word/settings.xml"])
    uf = settings.find("w:updateFields", NS)
    if uf is not None:
        settings.remove(uf)
    pkg["word/settings.xml"] = E.tostring(settings, xml_declaration=True, encoding="UTF-8", standalone=True)
    pkg["word/document.xml"] = E.tostring(doc, xml_declaration=True, encoding="UTF-8", standalone=True)
    pkg["word/_rels/document.xml.rels"] = E.tostring(rels, xml_declaration=True, encoding="UTF-8", standalone=True)

    with zipfile.ZipFile(qa_docx, "w", zipfile.ZIP_DEFLATED) as zout:
        for name, data in pkg.items():
            zout.writestr(name, data)

    print(f"[Finalize Bib 10pt Justify OK: mode={mode}] Wrapped {hl_count}/{len(expected_meta)} clickable Open-Access URLs!")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["phuc", "cuong"], required=True)
    args = ap.parse_args()
    finalize_bib(args.mode)
