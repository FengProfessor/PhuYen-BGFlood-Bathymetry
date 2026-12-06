# -*- coding: utf-8 -*-
"""
Trình xuất quyển Đồ án tốt nghiệp & Tóm tắt ĐATN (.docx) sang bộ tệp Markdown (.md)
đọc trực tiếp trên GitHub (`thesis/markdown/`), giữ nguyên bảng số liệu,
công thức LaTeX, trích dẫn liên kết và chèn hình minh họa từ `docs/figures/`.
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
}
W = "{" + NS["w"] + "}"
M = "{" + NS["m"] + "}"
R = "{" + NS["r"] + "}"

EQUATION_LATEX = {
    "(1)": r"h = \eta - z; \qquad \Delta h = \Delta \eta - \Delta z \qquad (1)",
    "(2)": r"\frac{\partial h}{\partial t} + \frac{\partial (hu)}{\partial x} + \frac{\partial (hv)}{\partial y} = R - I + q_r \qquad (2)",
    "(3)": r"\frac{\partial (hu)}{\partial t} + \frac{\partial (hu^2 + \frac{1}{2}gh^2)}{\partial x} + \frac{\partial (huv)}{\partial y} = -gh\frac{\partial z}{\partial x} - gh S_{fx} \qquad (3)",
    "(4)": r"\frac{\partial (hv)}{\partial t} + \frac{\partial (huv)}{\partial x} + \frac{\partial (hv^2 + \frac{1}{2}gh^2)}{\partial y} = -gh\frac{\partial z}{\partial y} - gh S_{fy} \qquad (4)",
    "(5)": r"\Delta t \le C \cdot \min_{i,j} \left( \frac{\Delta x}{|u| + \sqrt{gh}}, \; \frac{\Delta y}{|v| + \sqrt{gh}} \right) \qquad (5)",
    "(6)": r"Q = \frac{1}{n} A R_h^{2/3} \sqrt{S}; \qquad A = W d; \qquad R_h = \frac{W d}{W + 2d} \qquad (6)",
    "(7)": r"d = c \cdot Q^f = 0{,}27 \cdot Q^{0{,}30} \qquad (7)",
    "(8)": r"\mathrm{CSI} = \frac{\mathrm{TP}}{\mathrm{TP} + \mathrm{FP} + \mathrm{FN}}; \qquad F_1 = \frac{2\,\mathrm{TP}}{2\,\mathrm{TP} + \mathrm{FP} + \mathrm{FN}} \qquad (8)",
    "(9)": r"\mathrm{Precision} = \frac{\mathrm{TP}}{\mathrm{TP} + \mathrm{FP}}; \qquad \mathrm{Recall} = \frac{\mathrm{TP}}{\mathrm{TP} + \mathrm{FN}} \qquad (9)",
    "(10)": r"w(s) = \cos^2\!\left(\frac{\pi}{2}\min\!\left(\frac{s}{W/2},\, 1\right)\right); \qquad \delta z = d \cdot w(s) \qquad (10)",
}

FIGURE_PREVIEWS = {
    "Hình 1.3:": "../../docs/figures/fig03_gpu_halo_grid.png",
    "Hình 2.1:": "../../docs/figures/fig02_workflow.png",
    "Hình 2.2:": "../../docs/figures/fig04_bathymetry_method1.jpg",
    "Hình 3.1:": "../../docs/figures/fig01_study_area.jpg",
    "Hình 3.6:": "../../docs/figures/fig05_domain_forcing.jpg",
    "Hình 3.9:": "../../docs/figures/fig06_depth_diff_base_central.jpg",
    "Hình 3.14:": "../../docs/figures/fig07_sar_hand_validation.jpg",
    "Hình 3.17:": "../../docs/figures/fig08_geodatabase_qgis.jpg",
}


def clean_text(s: str) -> str:
    s = s.replace("\u00a0", " ").replace("\u200b", "").replace("\u2011", "-")
    return re.sub(r"[ \t]+", " ", s).strip()


def extract_inline(el: E._Element, rel_map: dict[str, str]) -> str:
    parts: list[str] = []
    for ch in el:
        tag = ch.tag.split("}")[-1]
        if tag == "r":
            if ch.xpath(".//w:drawing", namespaces=NS):
                continue
            txt = "".join(ch.xpath(".//w:t/text()", namespaces=NS))
            if not txt:
                continue
            rpr = ch.find("w:rPr", NS)
            is_b = rpr is not None and rpr.find("w:b", NS) is not None and (rpr.find("w:b", NS).get(W + "val") != "0")
            is_i = rpr is not None and rpr.find("w:i", NS) is not None and (rpr.find("w:i", NS).get(W + "val") != "0")
            va = rpr.find("w:vertAlign", NS).get(W + "val") if (rpr is not None and rpr.find("w:vertAlign", NS) is not None) else ""
            if va == "superscript" and len(txt.strip()) <= 6:
                txt = f"^{txt.strip()}"
            elif va == "subscript" and len(txt.strip()) <= 6:
                txt = f"_{txt.strip()}"
            if is_b and is_i and txt.strip():
                txt = f"***{txt.strip()}***"
            elif is_b and txt.strip() and not txt.strip().startswith("["):
                # preserve surrounding space
                lead = " " if txt.startswith(" ") else ""
                trail = " " if txt.endswith(" ") else ""
                txt = f"{lead}**{txt.strip()}**{trail}"
            elif is_i and txt.strip():
                lead = " " if txt.startswith(" ") else ""
                trail = " " if txt.endswith(" ") else ""
                txt = f"{lead}*{txt.strip()}*{trail}"
            parts.append(txt)
        elif tag == "hyperlink":
            rid = ch.get(R + "id")
            url = rel_map.get(rid, "")
            htxt = clean_text("".join(ch.xpath(".//w:t/text()", namespaces=NS)))
            if url and htxt:
                parts.append(f"[{htxt}]({url})")
            elif htxt:
                parts.append(htxt)
        elif tag == "fldSimple":
            parts.append(extract_inline(ch, rel_map))
        elif tag == "sdt":
            # citation sdt
            inner = "".join(ch.xpath(".//w:sdtContent//w:t/text()", namespaces=NS))
            parts.append(inner)
        elif tag == "oMath":
            mtxt = "".join(ch.xpath(".//m:t/text()", namespaces=NS))
            if mtxt:
                parts.append(f"`{mtxt}`")
    out = "".join(parts)
    out = out.replace("\u00a0", " ").replace("\u200b", "").replace("\u2011", "-")
    out = re.sub(r"\*\*\s+\*\*", " ", out)
    out = re.sub(r"\*{4,}", "", out)
    return re.sub(r"[ \t]+", " ", out).strip()


def convert_table(tbl: E._Element, rel_map: dict[str, str]) -> list[str]:
    # Check if equation wrapper table
    if tbl.xpath(".//m:oMath", namespaces=NS):
        lines = []
        for tr in tbl.findall("w:tr", NS):
            all_t = "".join(tr.xpath(".//m:t/text() | .//w:t/text()", namespaces=NS)).strip()
            m = re.search(r"\(\d+\)\s*$", all_t)
            if m and m.group(0) in EQUATION_LATEX:
                lines.append(f"$$\n{EQUATION_LATEX[m.group(0)]}\n$$")
            elif all_t:
                lines.append(f"$$\n{all_t}\n$$")
        return lines

    rows = []
    for tr in tbl.findall("w:tr", NS):
        cells = []
        for tc in tr.findall("w:tc", NS):
            ps = [extract_inline(p, rel_map) for p in tc.findall("w:p", NS)]
            cell_txt = " ".join(x for x in ps if x).replace("|", "\\|")
            cells.append(cell_txt)
        if any(cells):
            rows.append(cells)
    if not rows:
        return []
    # Signature table check (single row, 2 cols)
    if len(rows) == 1 and len(rows[0]) == 2 and "Sinh viên" in rows[0][1]:
        return [f"> *{rows[0][1]}*"]

    ncols = max(len(r) for r in rows)
    norm_rows = [r + [""] * (ncols - len(r)) for r in rows]
    md = [
        "| " + " | ".join(norm_rows[0]) + " |",
        "| " + " | ".join("---" for _ in range(ncols)) + " |",
    ]
    for r in norm_rows[1:]:
        md.append("| " + " | ".join(r) + " |")
    return ["\n".join(md)]


def convert_bibliography_sdt(sdt: E._Element, rel_map: dict[str, str]) -> list[str]:
    lines: list[str] = []
    tbl = sdt.find(".//w:tbl", NS)
    if tbl is not None:
        for tr in tbl.findall("w:tr", NS):
            tcs = tr.findall("w:tc", NS)
            if len(tcs) >= 2:
                num = clean_text("".join(tcs[0].xpath(".//w:t/text()", namespaces=NS)))
                body = " ".join(filter(None, (extract_inline(p, rel_map) for p in tcs[1].findall("w:p", NS))))
                if num or body:
                    lines.append(f"- **{num}** {body}")
        return lines
    for p in sdt.xpath(".//w:p", namespaces=NS):
        txt = extract_inline(p, rel_map)
        if txt:
            lines.append(f"- {txt}")
    return lines


def load_docx_elements(docx_path: Path):
    with zipfile.ZipFile(docx_path, "r") as z:
        doc = E.fromstring(z.read("word/document.xml"))
        rels = E.fromstring(z.read("word/_rels/document.xml.rels"))
    rel_map = {el.attrib["Id"]: el.attrib.get("Target", "") for el in rels}
    body = doc.find("w:body", NS)
    return list(body), rel_map


def render_elements(elements: list[E._Element], rel_map: dict[str, str], skip_indices: set[int] | None = None) -> str:
    blocks: list[str] = []
    skip_indices = skip_indices or set()
    for idx, el in elements:
        if idx in skip_indices:
            continue
        tag = el.tag.split("}")[-1]
        if tag == "p":
            ppr = el.find("w:pPr", NS)
            pstyle = ""
            if ppr is not None and ppr.find("w:pStyle", NS) is not None:
                pstyle = ppr.find("w:pStyle", NS).get(W + "val", "")
            txt = extract_inline(el, rel_map)
            if not txt:
                continue
            plain = clean_text("".join(el.xpath(".//w:t/text()", namespaces=NS)))
            if pstyle == "Heading1":
                blocks.append(f"# {plain}")
            elif pstyle == "Heading2":
                blocks.append(f"## {plain}")
            elif pstyle == "Heading3":
                blocks.append(f"### {plain}")
            elif pstyle == "Heading4":
                blocks.append(f"#### {plain}")
            else:
                # Check if figure caption matches one of our 8 web previews
                for prefix, rel_img in FIGURE_PREVIEWS.items():
                    if plain.startswith(prefix):
                        blocks.append(f"![{plain}]({rel_img})")
                        break
                if plain.startswith(("Hình ", "Bảng ")) and ":" in plain[:20]:
                    blocks.append(f"*{txt}*")
                else:
                    blocks.append(txt)
        elif tag == "tbl":
            blocks.extend(convert_table(el, rel_map))
        elif tag == "sdt":
            if el.xpath(".//w:bibliography", namespaces=NS):
                blocks.extend(convert_bibliography_sdt(el, rel_map))
    return "\n\n".join(blocks).strip() + "\n"


def export_thesis(thesis_docx: Path, summary_docx: Path, out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    body, rel_map = load_docx_elements(thesis_docx)
    indexed = list(enumerate(body))

    # Locate section boundaries dynamically by Heading1 style + text
    def find_idx(prefix: str, start: int = 0) -> int:
        for i in range(start, len(body)):
            if body[i].tag == W + "p":
                ppr = body[i].find("w:pPr", NS)
                pstyle = ppr.find("w:pStyle", NS).get(W + "val", "") if (ppr is not None and ppr.find("w:pStyle", NS) is not None) else ""
                t = clean_text("".join(body[i].xpath(".//w:t/text()", namespaces=NS)))
                if pstyle == "Heading1" and t.startswith(prefix):
                    return i
        raise ValueError(f"Heading1 not found: {prefix}")

    i_tomtat = find_idx("TÓM TẮT")
    i_toc_hdr = find_idx("DANH MỤC HÌNH ẢNH")
    i_abbrev = find_idx("DANH MỤC THUẬT NGỮ VÀ TỪ VIẾT TẮT")
    i_ch1 = find_idx("Chương 1:")
    i_ch2 = find_idx("Chương 2:")
    i_ch3 = find_idx("Chương 3:")
    i_conc = find_idx("Kết luận và kiến nghị")
    i_app_a = find_idx("PHỤ LỤC A.")

    # Skip TOC SDT and static LOF/LOT dot-leader pages between i_toc_hdr and i_abbrev
    skip_00 = set(range(i_toc_hdr, i_abbrev))
    for i in range(i_tomtat, i_ch1):
        if body[i].tag == W + "sdt":
            skip_00.add(i)

    cover_banner = (
        "> **ĐẠI HỌC QUỐC GIA HÀ NỘI – TRƯỜNG ĐẠI HỌC CÔNG NGHỆ (VNU-UET)**  \n"
        "> **Đồ án tốt nghiệp đại học:** *Nghiên cứu ứng dụng mô hình thủy động lực kết hợp hiệu chỉnh DEM trong thành lập bản đồ độ sâu ngập lụt*  \n"
        "> **Sinh viên thực hiện:** Võ Tá Phong · **Cán bộ hướng dẫn:** TS. Hà Minh Cường, ThS. Hoàng Tích Phúc · **Năm:** 2026\n\n---\n\n"
    )

    files_written = []
    specs = [
        ("00_Mo_dau_va_Tom_tat.md", indexed[i_tomtat:i_ch1], skip_00, cover_banner),
        ("01_Chuong1_Tong_quan_Co_so_ly_thuyet.md", indexed[i_ch1:i_ch2], set(), ""),
        ("02_Chuong2_Du_lieu_va_Phuong_phap.md", indexed[i_ch2:i_ch3], set(), ""),
        ("03_Chuong3_Ket_qua_va_Thao_luan.md", indexed[i_ch3:i_conc], set(), ""),
        ("04_Ket_luan_va_Tai_lieu_tham_khao.md", indexed[i_conc:i_app_a], set(), ""),
        ("05_Phu_luc_A_B_C.md", indexed[i_app_a:], set(), ""),
    ]
    for fname, sl, sk, prefix in specs:
        content = prefix + render_elements(sl, rel_map, sk)
        # Clean leftover word emphasis artifacts
        content = re.sub(r"\n{3,}", "\n\n", content)
        (out_dir / fname).write_text(content, encoding="utf-8", newline="\n")
        files_written.append(fname)

    # Export Tom tat DATN
    if summary_docx.exists():
        s_body, s_rels = load_docx_elements(summary_docx)
        s_indexed = list(enumerate(s_body))
        # Find "Mở đầu" in summary to skip cover boilerplate or keep a neat header
        s_start = 0
        for i, el in enumerate(s_body):
            if el.tag == W + "p":
                t = clean_text("".join(el.xpath(".//w:t/text()", namespaces=NS)))
                if t == "Mở đầu":
                    s_start = i
                    break
        s_banner = (
            "# TÓM TẮT ĐỒ ÁN TỐT NGHIỆP ĐẠI HỌC HỆ CHÍNH QUY\n\n"
            "- **Đề tài:** Nghiên cứu ứng dụng mô hình thủy động lực kết hợp hiệu chỉnh DEM trong thành lập bản đồ độ sâu ngập lụt\n"
            "- **Sinh viên:** Võ Tá Phong · **Ngành:** Công nghệ Hàng không Vũ trụ – VNU-UET (2026)\n\n---\n\n"
        )
        s_md = s_banner + render_elements(s_indexed[s_start:], s_rels)
        s_md = re.sub(r"\n{3,}", "\n\n", s_md)
        (out_dir / "Tom_tat_DATN.md").write_text(s_md, encoding="utf-8", newline="\n")
        files_written.append("Tom_tat_DATN.md")

    readme_md = """# Toàn văn Đồ án Tốt nghiệp (Định dạng Markdown)

Bộ tệp này được trích xuất trực tiếp từ bản hoàn chỉnh ngày **06/12/2026** bằng [`../builder/export_docx_to_markdown.py`](../builder/export_docx_to_markdown.py) để bạn đọc trực tiếp toàn bộ đồ án trên trình duyệt GitHub (kèm bảng số liệu, phương trình toán học LaTeX, tài liệu tham khảo và hình ảnh minh họa).

## Mục lục đọc nhanh

| Tệp | Nội dung |
| :--- | :--- |
| [`00_Mo_dau_va_Tom_tat.md`](00_Mo_dau_va_Tom_tat.md) | Tóm tắt, Lời cam đoan, Lời cảm ơn, Danh mục thuật ngữ/từ viết tắt, Mở đầu |
| [`01_Chuong1_Tong_quan_Co_so_ly_thuyet.md`](01_Chuong1_Tong_quan_Co_so_ly_thuyet.md) | Chương 1: Tổng quan nghiên cứu, SAR, GIS, DEM, phương trình SWE/BG_Flood, DHG, chỉ số đánh giá |
| [`02_Chuong2_Du_lieu_va_Phuong_phap.md`](02_Chuong2_Du_lieu_va_Phuong_phap.md) | Chương 2: Quy trình chuẩn hóa GIS, thuật toán đào lòng sông Method 1 (`cos²` + 3 ràng buộc), kênh mẫu, cấu hình BG_Flood |
| [`03_Chuong3_Ket_qua_va_Thao_luan.md`](03_Chuong3_Ket_qua_va_Thao_luan.md) | Chương 3: Khu vực Phú Yên, 35 mốc truyền lũ, trường vận tốc, kiểm chứng Sentinel-1A SAR & HWM, GeoDatabase QGIS |
| [`04_Ket_luan_va_Tai_lieu_tham_khao.md`](04_Ket_luan_va_Tai_lieu_tham_khao.md) | Kết luận, Kiến nghị và 24 Tài liệu tham khảo nguồn mở |
| [`05_Phu_luc_A_B_C.md`](05_Phu_luc_A_B_C.md) | Phụ lục A (41 đoạn sông B1), Phụ lục B (35 mốc diện tích ngập), Phụ lục C (Video mô phỏng động) |
| [`Tom_tat_DATN.md`](Tom_tat_DATN.md) | Bản Tóm tắt Đồ án Tốt nghiệp (18 trang) |
"""
    (out_dir / "README.md").write_text(readme_md, encoding="utf-8", newline="\n")
    print(f"[EXPORT MD OK] Wrote {len(files_written)} files + README.md to {out_dir}")


def main() -> None:
    ap = argparse.ArgumentParser(description="Export final thesis and summary DOCX to GitHub-ready Markdown")
    ap.add_argument("--thesis-docx", type=Path, required=True)
    ap.add_argument("--summary-docx", type=Path, required=True)
    ap.add_argument("--out-dir", type=Path, default=Path(__file__).resolve().parents[1] / "markdown")
    args = ap.parse_args()
    export_thesis(args.thesis_docx.resolve(), args.summary_docx.resolve(), args.out_dir.resolve())


if __name__ == "__main__":
    main()
