# -*- coding: utf-8 -*-
"""
Bộ kiểm định cấu trúc OOXML, trích dẫn IEEE, công thức OMML và tính nhất quán
cho quyển Đồ án tốt nghiệp (.docx) được tạo bởi `build_do_an.py`.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys
import zipfile

from lxml import etree as E

sys.stdout.reconfigure(encoding="utf-8")

NS = {
    "w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
    "m": "http://schemas.openxmlformats.org/officeDocument/2006/math",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "b": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
}
W = "{" + NS["w"] + "}"
M = "{" + NS["m"] + "}"
B = "{" + NS["b"] + "}"

PPR_ORDER = [
    "pStyle", "keepNext", "keepLines", "pageBreakBefore", "framePr", "widowControl",
    "numPr", "suppressLineNumbers", "pBdr", "shd", "tabs", "suppressAutoHyphens",
    "kinsoku", "wordWrap", "overflowPunct", "topLinePunct", "autoSpaceDE", "autoSpaceDN",
    "bidi", "adjustRightInd", "snapToGrid", "spacing", "ind", "contextualSpacing",
    "mirrorIndents", "suppressOverlap", "jc", "textDirection", "textAlignment",
    "textboxTightWrap", "outlineLvl", "divId", "cnfStyle", "rPr", "sectPr",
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


def check_schema_order(root_el: E._Element, tag_name: str, order_list: list[str], label: str) -> int:
    count = 0
    for pr in root_el.xpath(f".//w:{tag_name}", namespaces=NS):
        count += 1
        ranks = []
        names = []
        for ch in pr:
            loc = ch.tag.split("}")[-1]
            if loc in order_list:
                ranks.append(order_list.index(loc))
                names.append(loc)
        assert ranks == sorted(ranks), f"[{label}] Invalid OOXML child order in <w:{tag_name}>: {names}"
    return count


def verify_docx(docx_path: Path) -> dict:
    assert docx_path.exists(), f"Missing DOCX: {docx_path}"
    with zipfile.ZipFile(docx_path, "r") as z:
        names = set(z.namelist())
        assert "word/document.xml" in names, "Missing word/document.xml"
        assert "customXml/item1.xml" in names, "Missing customXml/item1.xml (IEEE bibliography XML)"
        styles = E.fromstring(z.read("word/styles.xml"))
        doc = E.fromstring(z.read("word/document.xml"))
        bib_xml = E.fromstring(z.read("customXml/item1.xml"))
        settings = E.fromstring(z.read("word/settings.xml"))

    # 1. Schema order checks
    ppr_cnt = check_schema_order(doc, "pPr", PPR_ORDER, docx_path.name)
    tblpr_cnt = check_schema_order(doc, "tblPr", TBLPR_ORDER, docx_path.name)
    tcpr_cnt = check_schema_order(doc, "tcPr", TCPR_ORDER, docx_path.name)
    check_schema_order(styles, "pPr", PPR_ORDER, f"{docx_path.name}:styles")

    # 2. Check no track changes or leftover Word comments
    assert not doc.xpath(".//w:ins|.//w:del|.//w:commentRangeStart", namespaces=NS), "Found unresolved track changes/comments!"

    # 3. Bibliography sources & citations
    sources = bib_xml.findall(B + "Source")
    assert len(sources) == 24, f"Expected 24 IEEE sources in customXml/item1.xml, got {len(sources)}"
    citations = doc.xpath(".//w:sdt[.//w:citation] | .//w:instrText[contains(., 'CITATION ')]", namespaces=NS)
    assert len(citations) >= 50, f"Too few IEEE citation fields: {len(citations)}"

    # 4. Captions & OMML equations
    paras = doc.xpath(".//w:body//w:p", namespaces=NS)
    texts = ["".join(p.xpath(".//w:t/text()", namespaces=NS)).strip() for p in paras]
    figs = [t for t in texts if re.match(r"^Hình\s+\d+\.\d+:", t) or re.match(r"^Hình\s+[A-C]\.\d+:", t)]
    tabs = [t for t in texts if re.match(r"^Bảng\s+\d+\.\d+:", t) or re.match(r"^Bảng\s+[A-C]\.\d+:", t)]
    eqs = doc.xpath(".//m:oMath", namespaces=NS)
    assert len(eqs) == 10, f"Expected 10 OMML equations, got {len(eqs)}"

    uf = settings.find("w:updateFields", NS)
    return {
        "docx": docx_path.name,
        "pPr_checked": ppr_cnt,
        "tblPr_checked": tblpr_cnt,
        "tcPr_checked": tcpr_cnt,
        "ieee_sources": len(sources),
        "citation_nodes": len(citations),
        "figures_captions": len(figs),
        "tables_captions": len(tabs),
        "omml_equations": len(eqs),
        "update_fields_on_open": uf.get(W + "val") if uf is not None else "false",
    }


def main() -> None:
    ap = argparse.ArgumentParser(description="Verify OOXML schema, citations, and equations of built thesis DOCX")
    ap.add_argument("--docx", type=Path, required=True, help="Path to generated thesis .docx")
    args = ap.parse_args()
    res = verify_docx(args.docx.resolve())
    print("[VERIFY THESIS PASS]", res)


if __name__ == "__main__":
    main()
