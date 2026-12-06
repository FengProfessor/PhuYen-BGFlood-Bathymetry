# -*- coding: utf-8 -*-
"""
Xây dựng quyển TÓM TẮT ĐỒ ÁN TỐT NGHIỆP ĐẠI HỌC HỆ CHÍNH QUY (15–20 trang)
theo chuẩn thể thức ĐHQGHN – Trường Đại học Công nghệ (VNU-UET):
- Bìa chuẩn có khung viền đôi (`double`), logo trường, không header/footer, không đánh số trang.
- Phần nội dung đánh số `1..N`, tập trung bài toán, phương pháp, kết quả và kết luận;
  không đưa Mục lục, Danh mục hình/bảng/viết tắt, Tài liệu tham khảo hay Phụ lục.
- Header: `Tóm tắt đồ án tốt nghiệp` (trái) / `Viện Công nghệ Hàng không Vũ trụ` (phải) + gạch chân.
- Footer: Số trang căn giữa + gạch chân; dưới gồm `Sinh viên: Võ Tá Phong` (trái) / `Mã sinh viên: ................` (phải).
"""
from __future__ import annotations

import argparse
from copy import deepcopy
from pathlib import Path
import re
import shutil
import sys
import time
import zipfile

from docx import Document
from docx.shared import Cm
from lxml import etree as E
from PIL import Image as PILImage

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


def set_ordered(parent: E._Element, order_list: list[str], tag_local: str, attrib: dict | None = None) -> E._Element:
    for old_c in list(parent.findall(W + tag_local)):
        parent.remove(old_c)
    new_el = E.Element(W + tag_local, attrib or {})
    target_rank = order_list.index(local := tag_local) if tag_local in order_list else len(order_list)
    _ = local
    for idx_c, ch in enumerate(list(parent)):
        ch_local = ch.tag.split("}")[-1]
        ch_rank = order_list.index(ch_local) if ch_local in order_list else len(order_list)
        if ch_rank > target_rank:
            parent.insert(idx_c, new_el)
            return new_el
    parent.append(new_el)
    return new_el


def make_run(
    txt_val: str,
    sz_halfpt: str = "26",
    bold: bool = False,
    italic: bool = False,
    sub: bool = False,
    sup: bool = False,
) -> E._Element:
    r = E.Element(W + "r")
    rp = E.SubElement(r, W + "rPr")
    set_ordered(rp, RPR_ORDER, "rFonts", {W + "ascii": "Times New Roman", W + "hAnsi": "Times New Roman", W + "eastAsia": "Times New Roman"})
    if bold:
        set_ordered(rp, RPR_ORDER, "b")
        set_ordered(rp, RPR_ORDER, "bCs")
    if italic:
        set_ordered(rp, RPR_ORDER, "i")
        set_ordered(rp, RPR_ORDER, "iCs")
    set_ordered(rp, RPR_ORDER, "color", {W + "val": "000000"})
    set_ordered(rp, RPR_ORDER, "sz", {W + "val": sz_halfpt})
    set_ordered(rp, RPR_ORDER, "szCs", {W + "val": sz_halfpt})
    if sub:
        set_ordered(rp, RPR_ORDER, "vertAlign", {W + "val": "subscript"})
    elif sup:
        set_ordered(rp, RPR_ORDER, "vertAlign", {W + "val": "superscript"})
    t_el = E.SubElement(r, W + "t")
    if txt_val.startswith(" ") or txt_val.endswith(" ") or "  " in txt_val:
        t_el.set(XML_SPACE, "preserve")
    t_el.text = txt_val
    return r


def build_header_xml() -> bytes:
    root = E.Element(W + "hdr", nsmap={"w": NS["w"]})
    p = E.SubElement(root, W + "p")
    ppr = E.SubElement(p, W + "pPr")
    pbdr = set_ordered(ppr, PPR_ORDER, "pBdr")
    E.SubElement(pbdr, W + "bottom", {W + "val": "single", W + "sz": "6", W + "space": "4", W + "color": "000000"})
    tabs = set_ordered(ppr, PPR_ORDER, "tabs")
    E.SubElement(tabs, W + "tab", {W + "val": "right", W + "pos": "9071"})
    set_ordered(ppr, PPR_ORDER, "spacing", {W + "before": "0", W + "after": "40", W + "line": "240", W + "lineRule": "auto"})
    set_ordered(ppr, PPR_ORDER, "ind", {W + "firstLine": "0"})
    p.append(make_run("Tóm tắt đồ án tốt nghiệp", "26", bold=True, italic=True))
    r_tab = E.SubElement(p, W + "r")
    E.SubElement(r_tab, W + "tab")
    p.append(make_run("Viện Công nghệ Hàng không Vũ trụ", "26", bold=True, italic=True))
    return E.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)


def build_footer_xml() -> bytes:
    root = E.Element(W + "ftr", nsmap={"w": NS["w"]})

    # Dòng 1: Số trang căn giữa kèm gạch chân phía trên tên SV/MSV
    p1 = E.SubElement(root, W + "p")
    ppr1 = E.SubElement(p1, W + "pPr")
    pbdr = set_ordered(ppr1, PPR_ORDER, "pBdr")
    E.SubElement(pbdr, W + "bottom", {W + "val": "single", W + "sz": "6", W + "space": "3", W + "color": "000000"})
    set_ordered(ppr1, PPR_ORDER, "spacing", {W + "before": "0", W + "after": "40", W + "line": "240", W + "lineRule": "auto"})
    set_ordered(ppr1, PPR_ORDER, "ind", {W + "firstLine": "0"})
    set_ordered(ppr1, PPR_ORDER, "jc", {W + "val": "center"})
    fld = E.SubElement(p1, W + "fldSimple", {W + "instr": " PAGE "})
    fld.append(make_run("1", "26", bold=False, italic=False))

    # Dòng 2: Sinh viên (trái) — Mã sinh viên (phải)
    p2 = E.SubElement(root, W + "p")
    ppr2 = E.SubElement(p2, W + "pPr")
    tabs = set_ordered(ppr2, PPR_ORDER, "tabs")
    E.SubElement(tabs, W + "tab", {W + "val": "right", W + "pos": "9071"})
    set_ordered(ppr2, PPR_ORDER, "spacing", {W + "before": "20", W + "after": "0", W + "line": "240", W + "lineRule": "auto"})
    set_ordered(ppr2, PPR_ORDER, "ind", {W + "firstLine": "0"})
    p2.append(make_run("Sinh viên: Võ Tá Phong", "26", bold=True, italic=True))
    r_tab = E.SubElement(p2, W + "r")
    E.SubElement(r_tab, W + "tab")
    p2.append(make_run("Mã sinh viên: ................", "26", bold=True, italic=True))

    return E.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)


def get_tom_tat_content(include_exposure: bool) -> dict:
    p_mo_dau_2 = (
        "Mục tiêu của đồ án là kết hợp mô hình thủy động lực hai chiều mã nguồn mở BG_Flood chạy trên GPU với quy trình đào hạ thấp lòng sông trên Copernicus DEM và bộ dữ liệu GIS 30 m nhằm mô phỏng đợt lũ 26–30/11/2021 tại hạ lưu sông Ba – tỉnh Phú Yên, thành lập bản đồ phân cấp độ sâu ngập, đánh giá ảnh hưởng dân cư và cây trồng, phân vùng cảnh báo, đánh giá tác động thủy lực của bước hiệu chỉnh DEM và đóng gói kho dữ liệu vào GeoDatabase trên QGIS."
        if include_exposure
        else "Mục tiêu của đồ án là kết hợp mô hình thủy động lực hai chiều mã nguồn mở BG_Flood chạy trên GPU với quy trình đào hạ thấp lòng sông trên Copernicus DEM và bộ dữ liệu GIS 30 m nhằm mô phỏng diễn biến ngập lụt đợt lũ 26–30/11/2021 tại hạ lưu sông Ba – tỉnh Phú Yên, thành lập bản đồ phân cấp độ sâu ngập và trường dòng chảy, đánh giá tác động thủy lực của bước hiệu chỉnh DEM, kiểm chứng đa nguồn và đóng gói toàn bộ dữ liệu vào GeoDatabase trên QGIS."
    )
    nv4 = (
        "Thực nghiệm mô phỏng hai kịch bản đối chứng BASE và CENTRAL; lập bản đồ 6 cấp độ sâu ngập, thống kê thiệt hại dân cư – cây trồng cùng 4 cấp cảnh báo; kiểm chứng với ảnh Sentinel-1A SAR và số liệu thực địa; đóng gói GeoDatabase chuẩn OGC GeoPackage trong QGIS."
        if include_exposure
        else "Thực nghiệm mô phỏng hai kịch bản đối chứng BASE và CENTRAL; lập bản đồ 6 cấp độ sâu ngập cùng trường vận tốc, lưu lượng đơn vị; kiểm chứng với ảnh Sentinel-1A SAR và số liệu thực địa; đóng gói GeoDatabase chuẩn OGC GeoPackage trong QGIS."
    )
    ch3_struct = (
        "Chương 3: Kết quả thực nghiệm ứng dụng mô hình thủy động lực kết hợp hiệu chỉnh DEM trong thành lập bản đồ độ sâu ngập lụt (kèm ảnh hưởng dân cư – cây trồng, 4 cấp cảnh báo, kiểm chứng đa nguồn và báo cáo GeoDatabase trên QGIS)."
        if include_exposure
        else "Chương 3: Kết quả thực nghiệm ứng dụng mô hình thủy động lực kết hợp hiệu chỉnh DEM trong thành lập bản đồ độ sâu ngập lụt (kèm đánh giá trường dòng chảy, kiểm chứng đa nguồn và báo cáo GeoDatabase trên QGIS)."
    )

    mo_dau = [
        ("1. Đặt vấn đề", [
            "Khu vực duyên hải Nam Trung Bộ có địa hình dốc từ Đông Trường Sơn xuống các đồng bằng hẹp ven biển nên khi mưa lớn diện rộng trùng với thời điểm xả lũ hồ chứa thượng nguồn, nước dồn nhanh gây ngập sâu vùng hạ du. Đợt mưa lũ ngày 26–30/11/2021 tại tỉnh Phú Yên (mưa trạm đạt 671,8–683 mm, đỉnh lũ vượt báo động 3 là 0,9 m) đã làm ngập khoảng 17.845 ngôi nhà và hơn 1.800 ha lúa, hoa màu.",
            "Ảnh vệ tinh radar Sentinel-1 SAR có khả năng quan trắc mặt nước xuyên mây nhưng chỉ ghi nhận hiện trạng rời rạc theo chu kỳ quỹ đạo và không đo trực tiếp chiều sâu ngập hay vận tốc dòng chảy. Để mô phỏng liên tục diễn biến ngập lụt theo thời gian, đồ án thực hiện đề tài: “Nghiên cứu ứng dụng mô hình thủy động lực kết hợp hiệu chỉnh DEM trong thành lập bản đồ độ sâu ngập lụt”, áp dụng thực nghiệm cho đợt lũ tháng 11/2021 tại hạ lưu sông Ba – tỉnh Phú Yên.",
        ]),
        ("2. Mục tiêu và nội dung nghiên cứu", [
            p_mo_dau_2,
            ("CHECK", "Hệ thống hóa cơ sở lý thuyết về viễn thám radar Sentinel-1, GIS – GeoDatabase, hạn chế của DEM vệ tinh, hệ phương trình nước nông 2D SWE, cơ chế lưới khối GPU của BG_Flood và ước lượng độ sâu lòng dẫn."),
            ("CHECK", "Chuẩn hóa đồng bộ bộ dữ liệu mở GIS 30 m trên hệ tọa độ phẳng WGS 84 / UTM múi 49 Bắc (EPSG:32649) gồm địa hình, lớp phủ, nhám Manning, mạng sông – đập, mưa ERA5 hiệu chỉnh, lưu lượng 4 nguồn sông và dữ liệu kiểm chứng."),
            ("CHECK", "Xây dựng thuật toán đào mặt cắt lòng máng hình cosin kèm ba điều kiện an toàn trên DEM (đối chứng trên kênh mẫu) và thiết lập mô hình BG_Flood trên GPU (Python/CuPy)."),
            ("CHECK", nv4),
        ]),
        ("3. Đối tượng và phạm vi nghiên cứu", [
            ("CHECK", "Đối tượng: quá trình dòng chảy ngập lụt 2D (độ sâu h, mặt nước η, vận tốc |U|, lưu lượng đơn vị q), quy trình đào lòng dẫn trên DEM và cấu trúc GeoDatabase chuẩn OGC GeoPackage."),
            ("CHECK", "Phạm vi không gian và thời gian: lưới đều 2.100 × 2.100 ô độ phân giải 30 m (63 × 63 km = 3.969 km², WGS 84 / UTM 49N – EPSG:32649) phủ hạ lưu sông Ba – đồng bằng Tuy Hòa; mô phỏng 35 mốc (3–105 giờ) đợt lũ 26–30/11/2021, mốc đối chiếu chính 102 giờ (06:00 ngày 30/11) ứng với ảnh Sentinel-1A (05:36)."),
        ]),
        ("4. Quan điểm và phương pháp nghiên cứu", [
            "Đồ án tiếp cận theo hướng thực nghiệm đối chứng: giữ nguyên biên mưa, lưu lượng, nhám và cấu hình bộ giải giữa hai kịch bản địa hình gốc (BASE) và địa hình đã đào lòng sông (CENTRAL), kết hợp bốn nhóm phương pháp gồm kế thừa dữ liệu mở và số liệu thực địa công bố, xử lý dữ liệu GIS và viễn thám trên QGIS/Python, mô phỏng thủy động lực 2D trên GPU và đóng gói, truy vấn SQL trong GeoPackage.",
        ]),
        ("5. Ý nghĩa khoa học và thực tiễn của đề tài", [
            "Đồ án đánh giá định lượng tác động thủy lực khi khơi sâu lòng dẫn bị thiếu trên DEM vệ tinh và thử nghiệm quy trình tích hợp dữ liệu mở 30 m cho mô phỏng ngập lụt trên GPU, đồng thời cung cấp bộ bản đồ độ sâu ngập cùng kho GeoDatabase phục vụ tra cứu tham khảo kịch bản ngập lụt tại Phú Yên.",
        ]),
        ("6. Cấu trúc của đồ án", [
            ("CHECK", "Chương 1: Tổng quan tài liệu và cơ sở lý thuyết về ngập lụt, viễn thám SAR, GIS – GeoDatabase, mô hình thủy động lực BG_Flood và ước lượng độ sâu lòng sông."),
            ("CHECK", "Chương 2: Phương pháp nghiên cứu, quy trình chuẩn hóa GIS, đào hạ thấp lòng dẫn trên DEM và thiết lập – kiểm chứng mô hình BG_Flood."),
            ("CHECK", ch3_struct),
        ]),
    ]

    ch1 = {
        "1_1": [
            "Trong nghiên cứu ngập lụt hiện nay, hai hướng tiếp cận thường được kết hợp là giám sát phạm vi mặt nước bằng ảnh radar Sentinel-1A SAR (quan trắc xuyên mây với chu kỳ lặp 6–12 ngày, chưa đo trực tiếp độ sâu và vận tốc) và tính toán dòng chảy bằng mô hình thủy động lực hai chiều. Nhằm rút ngắn thời gian chạy mô hình trên lưới chi tiết so với tính toán tuần tự trên CPU, Bosserelle và cộng sự (2022) phát triển mô hình mã nguồn mở BG_Flood giải hệ phương trình nước nông 2D bằng lược đồ thể tích hữu hạn bậc hai trên cấu trúc lưới chia khối GPU 16 × 16 ô. Về dữ liệu địa hình, Nguyen và cộng sự (2026) cùng Hawker và cộng sự (2024) chỉ ra rằng DEM vệ tinh thiếu phần đáy sông dưới mặt nước nên dễ gây tràn bờ sớm nếu không ước lượng bổ sung độ sâu lòng dẫn.",
            "Tại Việt Nam và ngay trên khu vực hạ lưu sông Ba – đồng bằng Tuy Hòa, Lê Đức Hạnh và cộng sự (2022) đã kết hợp ảnh Sentinel-1, bản đồ địa hình 1:10.000 và 109 điểm đo GPS/RTK để lập bản đồ ngập đợt lũ tháng 11/2021; Lương Hữu Dũng và cộng sự (2024) ứng dụng mô hình HEC-RAS 1D/2D dựa trên 59 mặt cắt đo đạc thực địa và khảo sát 20 vết lũ dọc sông Ba. Kế thừa các nghiên cứu trên khi không có bình đồ đo sâu toàn vùng, đồ án triển khai mô phỏng thủy động lực hai chiều bằng BG_Flood ở độ phân giải 30 m trên nền dữ liệu mở kết hợp đào lòng dẫn cosin và đối chiếu đa nguồn.",
        ],
        "1_2_before_fig": [
            "Trong điều kiện mưa bão nhiều mây, ảnh radar băng tần C Sentinel-1A IW (độ phân giải gốc 10 m) phân biệt mặt nước dựa trên tán xạ ngược σ⁰ (dB): mặt đất ẩm có tán xạ khuếch tán sáng, mặt nước ngập phẳng cho phản xạ gương tối (−15 đến −25 dB), còn nhà cửa và tán cây gây phản xạ góc đôi rất sáng khiến radar dễ bỏ sót nước ngập trong đô thị. Trên vùng đồi núi dốc, sườn núi khuất tia chiếu tạo vùng tối do bóng địa hình; kết hợp phân ngưỡng tự động Otsu với chỉ số Độ cao so với dòng chảy gần nhất (HAND, đo chênh cao thẳng đứng so với ô dòng chảy gần nhất) giúp giữ đúng vùng bãi bồi trũng và loại trừ nhiễu bóng sườn núi.",
            "Về quản lý dữ liệu không gian, hệ thống GIS giúp đồng bộ dữ liệu vector và raster về cùng khung lưới, chuyển đổi lớp phủ ESA WorldCover sang bản đồ hệ số nhám Manning n và tham số thấm, rồi đóng gói toàn bộ đầu vào, kết quả và kiểm chứng vào mô hình Cơ sở dữ liệu địa lý chuẩn OGC GeoPackage (.gpkg) tích hợp chỉ mục R-tree, khóa chính nguyên, khung nhìn SQL và siêu dữ liệu ISO 19115 trong QGIS 3.44.",
            "Đối với dữ liệu địa hình, các bộ DEM vệ tinh như Copernicus DEM GLO-30 thực chất là mô hình số bề mặt (DSM). Vì sóng radar băng X không xuyên qua mặt nước nên toàn bộ tuyến sông lớn chỉ ghi nhận cao độ mặt nước lúc chụp mà thiếu phần lòng dẫn bên dưới (Hình 1.1), làm giảm tiết diện thoát lũ và gây tràn bờ sớm nếu đưa trực tiếp vào mô hình.",
        ],
        "1_3_before_eq1": [
            "Tại mỗi ô lưới 30 × 30 m, gọi z (m) là cao độ đáy và h ≥ 0 (m) là chiều sâu nước, cao độ mặt nước η = z + h thỏa mãn đồng nhất thức biến thiên khi đào đáy (nếu đào sâu hợp lý Δz < 0 thì chiều sâu dẫn dòng tăng Δh > 0 và mặt nước hạ thấp Δη < 0):",
        ],
        "1_3_eq1_after": [
            "Hệ phương trình nước nông 2D (Saint-Venant) mô tả biến thiên chiều sâu h, vận tốc (u, v), cường độ mưa R (m/s), tổn thất thấm I (m/s), nguồn xả lũ thẳng đứng q_r (m/s) và độ dốc ma sát đáy Manning Sfx, Sfy:",
        ],
        "1_3_after_eq4": [
            "Mô hình BG_Flood giải hệ (2)–(4) bằng lược đồ thể tích hữu hạn Kurganov–Petrova bậc hai (ngưỡng khô – ướt 0,0001 m; giới hạn độ dốc Minmod θ = 1,3), lưu biến tại tâm ô và tự động co giãn bước thời gian Δt theo điều kiện ổn định CFL (C = 0,5):",
        ],
        "1_3_after_eq5": [
            "Trên GPU, miền tính chia thành các khối 16 × 16 = 256 ô bọc thêm lớp viền đệm halo 1 ô (mảng 18 × 18), tự động loại bỏ các khối khô hoặc nằm dưới ngưỡng lọc đáy để tính toán song song các biến trạng thái trên GPU. Với ước lượng độ sâu lòng sông đại diện d khi thiếu bình đồ đo sâu, các đoạn phi thủy triều dốc dương (d ≥ 0,10 m) giải theo công thức Manning, còn các đoạn chịu ảnh hưởng thủy triều hoặc mặt nước phẳng áp dụng biến thể hàm lũy thừa hiệu chỉnh từ HydroMT dùng lưu lượng trung bình nhiều năm Q_mean và bỏ ngưỡng sàn 1,0 m. Kết quả mô phỏng được đánh giá theo Sai số (Bias, MAE, RMSE, R) trên cao độ mực nước và các chỉ số trùng khớp không gian CSI = TP/(TP+FP+FN), F1, Precision, Recall.",
        ],
    }

    ch2_after_fig1 = (
        "Quy trình thực hiện gồm năm bước chính (Hình 2.1): (1) đồng bộ 8 nhóm dữ liệu mở trên lưới 30 m (WGS 84 / UTM 49N – EPSG:32649); (2) đào mặt cắt lòng máng hình cosin cho 41 đoạn sông lớn B1 kèm 66 ô mở thông cầu cống, giữ nguyên đập Đồng Cam và giới hạn sàn đáy −3,50 m để tạo cặp địa hình BASE/CENTRAL; (3) giải 2D SWE trên GPU (3–105h); (4) phân tích truyền lũ, bản đồ 6 cấp độ sâu, ảnh hưởng dân cư, cây trồng, 4 cấp cảnh báo và kiểm chứng đa nguồn; (5) chuẩn hóa vào GeoDatabase trên QGIS."
        if include_exposure
        else "Quy trình thực hiện gồm năm bước chính (Hình 2.1): (1) đồng bộ 8 nhóm dữ liệu mở trên lưới 30 m (WGS 84 / UTM 49N – EPSG:32649); (2) đào mặt cắt lòng máng hình cosin cho 41 đoạn sông lớn B1 kèm 66 ô mở thông cầu cống, giữ nguyên đập Đồng Cam và giới hạn sàn đáy −3,50 m để tạo cặp địa hình BASE/CENTRAL; (3) giải 2D SWE trên GPU (3–105h); (4) phân tích truyền lũ, trường dòng chảy, bản đồ 6 cấp độ sâu và kiểm chứng đa nguồn; (5) chuẩn hóa vào GeoDatabase trên QGIS."
    )

    ch2 = {
        "2_1": [ch2_after_fig1],
        "2_2": [
            "Dữ liệu mở được chuẩn hóa theo ba bước bằng QGIS 3.44 và Python (GDAL/Rasterio): (i) tái chiếu về hệ tọa độ phẳng WGS 84 / UTM múi 49 Bắc (EPSG:32649), cắt lưới 30 × 30 m chuẩn EGM2008 và đối chiếu tọa độ khi chuyển đổi giữa góc trên bên trái của GeoTIFF và tâm ô lưới thể tích hữu hạn để tránh lệch nửa bước lưới (~21,21 m); (ii) tính độ dốc, chỉ số HAND 30 m, bản đồ nhám Manning cơ sở (nhân ×1,5 tại đồng bằng hạ du, trần 0,150 s/m¹/³), tỷ lệ mặt nước thường xuyên WF (chia tách WF > 0,5 khỏi đất liền WF ≤ 0,5) và lớp thấm tham chiếu IL/CL từ 9 điểm ảnh WorldCover 10 m; (iii) hiệu chỉnh chuỗi mưa giờ ERA5 ×2,0, gắn tọa độ 4 nguồn sông, lọc ảnh Sentinel-1A SAR bằng Otsu–HAND, và đóng gói toàn bộ 31 lớp/bảng vào OGC GeoPackage (.gpkg) liên kết 19 GeoTIFF DEFLATE kèm chỉ mục R-tree, 4 khung nhìn SQL và siêu dữ liệu ISO 19115.",
        ],
        "2_3_before_eq6": [
            "Từ mạng tim sông HydroRIVERS và mặt nạ tần suất nước nhiều năm (≥ 20%), quy trình lọc các đoạn sông tự nhiên rộng W ≥ 60 m (phạm vi B1, loại kênh tưới và đầm phá đáy phẳng), kết hợp mở thông các cụm cầu cống hẹp (≤ 4 ô) chắn ngang dòng chảy. Độ sâu hạ đáy δz(s) theo khoảng cách ngang s từ tim sông được phân bố theo hàm cosin để giảm dần về 0 tại mép bờ:",
        ],
        "2_3_after_eq6": [
            "Quá trình hiệu chỉnh đáy áp dụng ba điều kiện giới hạn: (1) chỉ hạ thấp, không đắp cao (δz_eff ≥ 0); (2) giới hạn sàn cao độ đáy z_floor = −3,50 m nhằm giữ đệm 0,50 m trên ngưỡng lọc −4,00 m của cửa biển; (3) giữ nguyên cao độ DEM gốc tại khu vực đập đầu mối Đồng Cam (δz = 0). Thí nghiệm kiểm chuẩn trên kênh mẫu 8.192 ô (Hình 2.2, Bảng 2.1) cho thấy mặt cắt cosin giữ nguyên thể tích đào 901.295 m³ giúp giảm 54,33% RMSE độ sâu (từ 0,175 xuống 0,080 m, IoU tăng 0,60 → 0,75), còn việc giữ nguyên ngưỡng chắn 24 ô giảm 60,28% sai số (IoU đạt 0,85).",
        ],
        "tab_2_1": [
            ["Phương án trên kênh mẫu (8.192 ô)", "Thể tích đào (m³)", "RMSE tại 3.600 s (m)", "RMSE đỉnh (m)", "IoU (h > 0,3 m)"],
            ["Đào mặt cắt chữ nhật sâu đều 2,0 m", "1.785.600", "0,175", "0,190", "0,60"],
            ["Đào đáy phẳng cùng thể tích (992 ô)", "901.295", "0,175", "0,190", "0,60"],
            ["Đào mặt cắt lòng máng cosin (992 ô)", "901.295", "0,080 (−54,33%)", "0,081", "0,75"],
        ],
        "2_4": [
            "Miền tính đặt biên Tây ngay sau hai hồ chứa điều tiết lớn (tường kín loại 0), mở rộng ba biên Đông, Bắc, Nam ra Biển Đông và hạ lưu (thoát tự do loại 2), khởi tạo mực nước tĩnh 1,0 m vùng biển – cửa sông và cấp lưu lượng 4 nguồn sông qua các vùng chữ nhật (hộp nguồn) phân bố đều nhằm tránh sốc bước thời gian CFL. Hai kịch bản BASE (DEM gốc) và CENTRAL (DEM đã đào B1 + 66 ô) chạy với cùng bộ thông số đầu vào, được kiểm chứng song song với ảnh Sentinel-1A SAR (lọc HAND ≤ 15 m), thống kê ngập 4 địa phương từ tài liệu công bố (Lê Đức Hạnh và cộng sự, 2022) và 20 bản ghi vết lũ dọc sông Ba (Lương Hữu Dũng và cộng sự, 2024).",
        ],
    }

    ch3 = {
        "3_1": [
            "Khu vực thực nghiệm bao phủ hạ lưu sông Ba, sông Bàn Thạch, sông Kỳ Lộ và đồng bằng Tuy Hòa thuộc tỉnh Phú Yên trong khung tính toán 63 × 63 km (3.969 km², 2.100 × 2.100 ô 30 m; vùng đánh giá hợp lệ chung với ảnh Sentinel-1A rộng 2.563,43 km² = 2.848.260 ô). Địa hình chuyển tiếp gấp từ sườn núi phía Tây (cao tới 1.449,03 m) xuống châu thổ Tuy Hòa thấp phẳng (< 2°, 1–15 m) bị chắn dọc bờ bởi cồn cát, Quốc lộ 1A và đường sắt Bắc – Nam, buộc nước thoát qua cửa Đà Diễn và cửa Đà Nông. Tám nhóm dữ liệu đầu vào – kiểm chứng chuẩn hóa GIS 30 m được tóm tắt tại Bảng 3.1, Hình 3.1 và Hình 3.2.",
            "Trong giai đoạn 0–105 giờ đợt lũ 26–30/11/2021 (Hình 3.2b–c), tổng lượng nước cấp vào đạt 3.079,03 triệu m³, gồm 1.710,88 triệu m³ từ bốn cửa sông (Sông Ba Hạ 553,06; Hồ Sông Hinh 814,37 đạt đỉnh 4.007,14 m³/s ở 15h; Kỳ Lộ 200,22; nhánh Tuy An 143,24 triệu m³) và 1.368,15 triệu m³ từ mưa diện rộng ERA5 hiệu chỉnh ×2,0 (tổng 344,71 mm, đỉnh 8,51 mm/h ở 79h). Bước sang sáng 30/11, lưu lượng Sông Ba Hạ tăng nhanh đạt 5.000,00 m³/s ở mốc 102 giờ (đồng bộ cảnh ảnh SAR 05:36) và 6.857,14 m³/s ở 105 giờ (trước đỉnh xả thực tế 9.400 m³/s buổi chiều).",
        ],
        "tab_3_1": [
            ["Nhóm dữ liệu", "Nguồn và quy chuẩn", "Quy mô / dải giá trị chính"],
            ["Địa hình và độ dốc", "Copernicus DEM GLO-30 (30 m, EGM2008)", "2.100 × 2.100 ô; −3,00 đến 1.449,03 m; 0–56,08°"],
            ["Chỉ số HAND 30 m", "Tích lũy D8 từ DEM 30 m", "0–614,27 m (khoanh đới trũng bãi bồi ≤ 15 m)"],
            ["Lớp phủ, WF và nhám", "ESA WorldCover 2021 (10 → 30 m)", "8 mã lớp phủ; Manning 0,033–0,150 s/m¹/³"],
            ["Mạng sông và công trình", "HydroRIVERS + mặt nước 30 m", "41 đoạn B1 (102,82 km) + giữ nguyên 187 ô đập Đồng Cam"],
            ["Mưa và biên 4 sông", "ERA5 (16 nút ×2,0) và hồ chứa", "344,71 mm mưa; 4 cửa Q(t) tổng 1.710,88 tr.m³"],
            ["Ảnh SAR và thực địa", "Sentinel-1A (30/11) + RTK và vết lũ", "SAR 516,84 km² gốc; 20 vết lũ (17 tọa độ), 4 huyện"],
        ],
        "3_2_before": [
            "Áp dụng quy trình đào đáy ở Mục 2.3 chọn lọc được 41 đoạn sông chính phạm vi B1 dài 102,82 km (32 đoạn sông Ba, 6 đoạn Bàn Thạch, 3 đoạn Kỳ Lộ; thể tích đào 10,17 triệu m³ trên 18.320 ô) ghép 66 ô cầu cống (0,031 triệu m³) thành tổng thể tích 10,20 triệu m³ trên 18.385 ô (16,55 km²), giữ nguyên 187 ô khu vực đập Đồng Cam và duy trì đáy thấp nhất −1,15 m cao hơn ngưỡng sàn −3,50 m. Trên GPU (17.424 khối 16 × 16, ~14,89/16 GB VRAM), mô phỏng CENTRAL thực hiện 913.522 bước CFL (Δt TB 0,414 s) với 0 ô sâu âm, 0 NaN và sai lệch khép kín mặt nước ≤ 0,12 mm (lượng thoát ba biên mở ~2,98% tổng nguồn).",
        ],
        "tab_3_2": [
            ["Thông số / kết quả thiết lập và đào DEM", "Giá trị định lượng thực tế (CENTRAL so với BASE)"],
            ["Khung lưới và chia khối GPU", "63 × 63 km (4,41 triệu ô 30 m) → 17.424 khối 16 × 16; 913.522 bước CFL"],
            ["4 hộp nguồn xả lũ (0–105h)", "(1) Ba Hạ 1.496 ô (1,35 km²); (2) Sông Hinh 1.225 ô; (3) Kỳ Lộ 1.190 ô; (4) Tuy An 1.190 ô"],
            ["Quy mô đào DEM lòng dẫn", "41 đoạn B1 (102,82 km) + 66 ô cầu cống = 18.385 ô (10,20 tr.m³); giữ nguyên 187 ô Đồng Cam"],
            ["Biến đổi thủy lực lòng dẫn (102h)", "Độ sâu TB 4,69 → 5,23 m; mặt nước Δη = −0,106 m; lưu lượng q: 6,175 → 6,735 m²/s (+9,07%)"],
            ["Thay đổi diện tích ngập bãi tràn (102h)", "537,44 → 532,45 km² (−4,99 km²; đới trũng < 25 m giảm 4,62 km² = 92,7%)"],
        ],
        "3_2_after": [
            "Tại mốc 102 giờ (Hình 3.3, Bảng 3.2), phương án CENTRAL tăng lưu lượng đơn vị trung bình trong lòng dẫn thêm +9,07% (từ 6,175 lên 6,735 m²/s), hạ thấp mực nước sông trung bình Δη = −0,106 m (dọc trung – hạ lưu hạ 10–25 cm) và làm giảm 4,99 km² diện tích đất ngập tràn bãi (từ 537,44 xuống 532,45 km² ở ngưỡng h > 0,3 m, đạt −5,51 km² hay −1,23% ở h > 0,5 m; trong đó riêng 4 huyện đồng bằng Tuy Hòa giảm 4,65 km², chủ yếu tại Tây Hòa −2,56 km² và Phú Hòa −1,56 km²). Riêng dải bờ Bắc cửa Đà Diễn xuất hiện hiện tượng nước dềnh nhẹ cục bộ trung bình +1,8 cm (10,26 km²) do dòng lũ dồn nhanh hơn về đoạn cửa sông bị thu hẹp bởi dải cồn cát.",
        ],
        "3_3_before": [
            "Chuỗi 35 mốc (3–105 giờ, Hình 3.4) phản ánh bốn giai đoạn truyền lũ: (1) khởi phát 3–15h (16,17 → 52,29 km², phần lớn 43,91 km² tập trung trong thung lũng Sông Hinh – Đồng Xuân; chênh dương nhỏ 3–9h do 246 ô cửa biển dưới mực tĩnh 1,0 m mang mã WF ≤ 0,5); (2) mở rộng nhanh 15–57h gấp gần 8 lần lên ~450 km² khi mưa lớn ERA5 kết hợp lũ tràn bờ; (3) tích nước cận đỉnh 57–96h lên 524,06 km² (1.118,97 triệu m³); và (4) xung xả mạnh 96–105h đưa diện tích ngập đạt 532,45 km² (102h) và 540,14 km² (105h, 1.226,27 triệu m³) trong khi q lòng dẫn tăng nhanh từ 5,465 lên 8,231 m²/s.",
        ],
        "3_3_mid": [
            "Tại mốc 102 giờ (Hình 3.5, Bảng 3.3), lưu lượng đơn vị trung bình q chênh lệch gần 15 lần giữa 15,64 km² lòng sông đào hạ (6,735 m²/s; trung vị vận tốc 0,90 m/s, phân vị 95% đạt 2,90 m/s) và 307,68 km² đồng bằng ngập thấp ứ đọng (0,451 m²/s; trung vị vận tốc 0,03 m/s nhưng ngập sâu trung bình 2,47 m do chắn cồn cát và nền Quốc lộ 1A). Bản đồ 6 cấp độ sâu ngập trên toàn miền ghi nhận 307,87 km² (57,82%) ngập sâu trên 1,0 m (tập trung ở 0,5–2,0 m chiếm 49,32%), và CENTRAL giảm diện tích ở cả năm cấp từ 0,5 m trở lên.",
        ],
        "tab_3_3": [
            ["Cấp độ sâu ngập (t ≈ 102h)", "BASE (km²)", "CENTRAL (km²)", "Tỷ trọng (%)", "Đặc trưng dòng chảy và không gian"],
            ["0,3 – 0,5 m", "88,16", "88,68", "16,65", "Rìa gò đồi và nền cao ven đô thị"],
            ["0,5 – 1,0 m", "138,01", "135,90", "25,52", "Cánh đồng bậc cao, khu dân cư dọc QL1A"],
            ["1,0 – 2,0 m", "128,31", "126,71", "23,80", "Đồng lúa Phú Hòa, Tây Hòa, Đông Hòa, Tuy Hòa"],
            ["2,0 – 3,0 m", "69,92", "69,24", "13,00", "Ruộng trũng bãi bồi sông Ba, Bàn Thạch"],
            ["3,0 – 5,0 m", "64,42", "63,67", "11,96", "Bồn trũng cổ ven sông và hạ lưu Kỳ Lộ – Tuy An"],
            ["Ngập rất sâu > 5,0 m", "48,62", "48,26", "9,06", "Thung lũng dồn nước thượng lưu và sát lòng sông"],
            ["Tổng cộng (h > 0,3 m)", "537,44", "532,45", "100,00", "Giảm 4,99 km² ngập; 307,87 km² ngập sâu > 1,0 m"],
        ],
        "3_3_exposure": (
            "Chồng xếp kết quả 102 giờ với WorldCover và ranh giới hành chính ghi nhận trên 8 huyện Phú Yên có 519,17 km² đất ngập (toàn miền 532,45 km²), gồm 1.204,2 ha khu dân cư – đô thị (TP. Tuy Hòa cao nhất 337,7 ha; Đồng Xuân có tỷ lệ đất dân cư ngập cao nhất với 60,2%) và 22.296,9 ha đất canh tác (tập trung ở Tây Hòa 5.211,2 ha, Đông Hòa 4.159,3 ha, Phú Hòa 3.568,6 ha, Tuy An 3.359,7 ha). Phương án CENTRAL giảm 431,2 ha cây trồng bị ngập (−1,88% trên toàn khung). Kết hợp độ sâu h và lưu lượng đơn vị q phân vùng bốn cấp cảnh báo (Hình 3.6): Cấp 3–4 nguy hiểm cao/rất cao chiếm 353,07 km² (66,31% vùng ngập), gồm 516,0 ha dân cư và 13.538,1 ha cây trồng cần ưu tiên sơ tán.",
            []
        )[0] if include_exposure else "",
        "3_4_sar": [
            "Đối chiếu với ảnh Sentinel-1A SAR chụp lúc 05:36 ngày 30/11/2021 trên 2.848.260 ô hợp lệ (Bảng 3.4, Hình 3.6), diện tích ngập mô phỏng đạt 500,89 km² ở BASE và 495,92 km² ở CENTRAL so với 516,84 km² trên mặt nạ SAR gốc (có bù trừ giữa FP và FN); chỉ số CSI đạt lần lượt 38,55% và 38,27%, còn F1 đạt 55,65% và 55,36%. Khi thực hiện phân tích độ nhạy lọc bỏ 105,54 km² điểm tối do bóng sườn núi bằng điều kiện HAND ≤ 15 m (Hình 3.6b, nơi 91,28% diện tích bị loại không ngập trên mô phỏng), CSI của BASE và CENTRAL tăng lên 42,93% và 42,63% trên toàn miền, hoặc đạt 47,79% và 47,48% trong đới địa hình thấp (Precision đạt 62,85%–62,91%). Vùng báo thừa FP tại đô thị Tuy Hòa xuất hiện do lưới 30 m chưa xét cống thoát nước và ảnh SAR bị phản xạ góc đôi giữa nhà cửa với mặt nước." if not include_exposure else
            "Đối chiếu với ảnh Sentinel-1A SAR chụp lúc 05:36 ngày 30/11/2021 trên 2.848.260 ô hợp lệ (Bảng 3.4, Hình 3.7), diện tích ngập mô phỏng đạt 500,89 km² ở BASE và 495,92 km² ở CENTRAL so với 516,84 km² trên mặt nạ SAR gốc (có bù trừ giữa FP và FN); chỉ số CSI đạt lần lượt 38,55% và 38,27%, còn F1 đạt 55,65% và 55,36%. Khi lọc bỏ 105,54 km² điểm tối do bóng sườn núi bằng điều kiện HAND ≤ 15 m (Hình 3.7b, nơi 91,28% diện tích bị loại không ngập trên mô phỏng), CSI của BASE và CENTRAL tăng lên 42,93% và 42,63% trên toàn miền, hoặc đạt 47,79% và 47,48% trong đới địa hình thấp (Precision đạt 62,85%–62,91%).",
        ],
        "tab_3_4": [
            ["Cấu hình mặt nạ SAR và đối chiếu thực địa", "Quy mô / tham chiếu", "BASE", "CENTRAL"],
            ["SAR Otsu gốc (2.848.260 ô = 2.563,43 km²)", "Nước SAR 516,84 km²", "CSI 38,55% / F1 55,65%", "CSI 38,27% / F1 55,36%"],
            ["SAR lọc HAND ≤ 15 m (toàn miền / đới thấp)", "Giữ 411,30 km² (−105,54)", "42,93% / 47,79% (Pr 62,85%)", "42,63% / 47,48% (Pr 62,91%)"],
            ["4 địa phương ĐB. Tuy Hòa (Lê Đức Hạnh và cs., 2022)", "310,22 km² (đỉnh, h\u00a0>\u00a00\u00a0m)", "275,58 km² (đúng thứ tự)", "270,93 km² (−4,65 km²)"],
            ["20 vết lũ sông Ba (Lương Hữu Dũng và cs., 2024)", "19 điểm ĐB (16 tọa độ)", "Bias −2,50 m; R\u00a0=\u00a00,984", "Bias −2,52 m; R\u00a0=\u00a00,984"],
        ],
        "3_5": [
            "Toàn bộ dữ liệu đầu vào, kết quả mô phỏng 102h–105h, dữ liệu kiểm chứng và bảng thống kê được tổ chức thành 4 nhóm lớp trong tệp OGC GeoPackage (PhuYen_Flood_BGFlood_2021.gpkg, 388,0 KB: 8 lớp vector R-tree với 96 đối tượng, 4 bảng khóa chính với 203 bản ghi, 4 SQL Views, siêu dữ liệu ISO 19115) liên kết tương đối với 19 GeoTIFF 30 m DEFLATE (102,71 MB) trong dự án QGIS 3.44 (PhuYen_Flood_BGFlood_2021.qgz, 43,4 KB; tổng kho 103,13 MB). Kiểm tra kỹ thuật đạt 31/31 lớp và 4/4 Views hợp lệ khi di chuyển thư mục, thống nhất hệ tọa độ WGS 84 / UTM 49N (EPSG:32649), 0 lỗi hình học, 0 ô NoData trên 16 lớp mô phỏng và đồng bộ quy ước tâm ô lưới 30 m giữa GeoTIFF với BG_Flood (Hình 3.8, Bảng 3.5).",
        ],
        "tab_3_5": [
            ["Phép truy vấn SQL / Không gian (.gpkg)", "Kết quả định lượng trích xuất trực tiếp trên GeoDatabase"],
            ["SQL 1: Ngập sâu và giảm ngập 8 huyện", "8 huyện chính: 524,16 → 519,17 km² (−4,99); >1 m: 305,16 → 301,75 km²; Tây Hòa −1,94 km² (>1 m); Đồng Xuân 78,63% ngập sâu."],
            ["SQL 2: Xếp hạng 41 đoạn sông B1 theo Δη", "Top 8 đoạn hạ Δη mạnh nhất (−0,207 đến −0,354 m) đều thuộc Sông Ba (TB −0,148 m), lớn hơn nhiều so với Bàn Thạch (−0,005 m) và Kỳ Lộ."],
            ["SQL 3 và ST_Within: Đối chiếu 20 vết lũ", "14 điểm Tây Hòa (11 điểm hạ ≥ 3 cm; mạnh nhất #18: −0,139 m) + 6 điểm Đông Hòa (tách điểm lệch đụn cát #20 Bias +6,24 m)."],
            ["SQL 4 và ST_Intersects: Nối biên – mạng sông", "Khớp pha xả Sông Ba Hạ (5.000 → 6.857 m³/s) với mức tăng q (6,735 → 8,231 m²/s); trích 101,28 km B1 qua 7 huyện Phú Yên."],
        ],
    }

    kl_map = (
        "Chuỗi 35 mốc (3–105h) mô phỏng bốn giai đoạn truyền lũ, mở rộng ngập 16,17 → 540,14 km² (1.226,27 tr.m³) và chênh lệch q gần 15 lần giữa lòng dẫn (6,735 m²/s) với đồng bằng ứ đọng (0,451 m²/s). Tại 102h lập bản đồ 6 cấp độ sâu 30 m (537,44 km² BASE; 532,45 km² CENTRAL), ghi nhận 1.204,2 ha dân cư, 22.296,9 ha cây trồng ngập (CENTRAL giảm 431,2 ha cây trồng) và 4 cấp cảnh báo (516,0 ha dân cư Cấp 3–4)."
        if include_exposure
        else "Chuỗi 35 mốc (3–105h) phản ánh bốn giai đoạn truyền lũ ra đồng bằng Tuy Hòa, mở rộng ngập từ 16,17 lên 540,14 km² (1.226,27 tr.m³) với chênh lệch lưu lượng đơn vị q gần 15 lần giữa lòng sông (6,735 m²/s; trung vị 0,90 m/s) và đồng bằng ứ đọng (0,451 m²/s; trung vị 0,03 m/s; sâu TB 2,47 m), đồng thời lập bản đồ phân cấp 6 cấp độ sâu 30 m tại 102h (537,44 km² BASE; 532,45 km² CENTRAL)."
    )

    ket_luan = {
        "ket_luan": [
            "Đồ án đã thử nghiệm quy trình tích hợp dữ liệu mở GIS 30 m, hiệu chỉnh lòng dẫn trên DEM, mô phỏng BG_Flood (GPU) và đóng gói GeoDatabase cho đợt lũ 26–30/11/2021 tại hạ lưu sông Ba – Phú Yên:",
            ("CHECK", "Chuẩn hóa 8 nhóm dữ liệu mở 30 m về WGS 84 / UTM 49N – EPSG:32649 (EGM2008, đồng bộ tâm ô 30 m): DEM, HAND, WorldCover, Manning, IL/CL tham chiếu, WF, mưa ERA5 ×2,0 (344,71 mm; 1.368,15 tr.m³), 4 sông (1.710,88 tr.m³), Sentinel-1A SAR và số liệu thực địa."),
            ("CHECK", "Đào mặt cắt cosin cho 41 đoạn B1 (102,82 km; 10,17 tr.m³ cận dưới từ biến thể HydroMT) kết hợp 66 ô cầu cống đạt 10,20 tr.m³, giới hạn sàn đáy −3,50 m và giữ nguyên DEM gốc 187 ô đập Đồng Cam. Trên kênh mẫu giảm 54,33% RMSE (IoU 0,75); trên lưu vực Phú Yên (913.522 bước CFL, thoát biên ~2,98%) tăng +9,07% q lòng dẫn, hạ mặt nước TB 0,106 m và giảm 4,99 km² ngập tràn bãi."),
            ("CHECK", kl_map),
            ("CHECK", "Kiểm chứng Sentinel-1A SAR đạt CSI 38,55% (BASE) và 38,27% (CENTRAL) (lọc HAND ≤ 15 m: 42,93% và 42,63% toàn miền; 47,79% và 47,48% đới thấp, Precision 62,85%–62,91%), giữ đúng thứ tự 4 địa phương (275,58 và 270,93 so với 310,22 km²) và xu thế 20 vết lũ sông Ba (19 điểm ĐB R = 0,984, Bias −2,52 m)."),
            ("CHECK", "Tổ chức dữ liệu vào GeoPackage (PhuYen_Flood_BGFlood_2021.gpkg, 388,0 KB; 8 R-tree, 4 SQL Views, ISO 19115) liên kết 19 GeoTIFF 30 m DEFLATE (102,71 MB) trong QGIS 3.44 (.qgz 43,4 KB; tổng 103,13 MB), đạt 31/31 lớp hợp lệ, 0 lỗi hình học, phục vụ tra cứu, truy vấn."),
        ],
        "kien_nghi": [
            ("CHECK", "Bổ sung mặt cắt đo sâu sông Ba – Bàn Thạch, DEM chi tiết 1:10.000, tách nhám lòng sông hở khỏi vùng nhân đồng bằng ×1,5 và tích hợp mưa ra-đa, trạm mặt đất cùng lưu lượng thực đo."),
            ("CHECK", "Kéo dài mô phỏng 120–144 giờ qua đỉnh xả 9.400 m³/s, bổ sung triều biến thiên, cống thoát nước đô thị và chuyển đổi đồng bộ hệ cao độ EGM2008 – Hòn Dấu."),
            ("CHECK", "Mở rộng kịch bản mưa – xả lũ sau khi hiệu chỉnh thực đo và thử nghiệm xuất bản kho OGC GeoPackage lên WebGIS hỗ trợ tra cứu tham khảo kịch bản ngập tại Phú Yên."),
        ],
    }

    fig_lit_num = "3.8" if include_exposure else "3.7"
    ch3["3_4_field"] = [
            f"Đối sánh với số liệu thực địa sưu tầm (Bảng 3.4, Hình {fig_lit_num}): mô phỏng giữ đúng thứ tự xếp hạng diện tích ngập ở cả 4 địa phương đồng bằng Tuy Hòa từ Lê Đức Hạnh và cộng sự (2022) gồm Tây Hòa (110,24 km²), Đông Hòa (69,51 km²), Phú Hòa (55,53 km²) và TP. Tuy Hòa (35,64 km²; tổng 270,93 km² so với 310,22 km² ở trạng thái đỉnh h > 0 m). Với 20 bản ghi vết lũ (17 vị trí tọa độ) dọc sông Ba từ Lương Hữu Dũng và cộng sự (2024), sau khi tách riêng điểm lệch tọa độ #20 trên đụn cát ven biển, 19 điểm đồng bằng đạt tương quan xu thế dốc mặt nước R = 0,984 (16 tọa độ duy nhất R = 0,983; RMSE 2,63 m) và Bias −2,52 m phù hợp với trạng thái lũ đang lên ở 102 giờ (5.000 m³/s) trước đỉnh xả 9.400 m³/s chiều 30/11 cùng khả năng chênh hệ cao độ EGM2008 – Hòn Dấu.",
            "Các nguồn bất định kỹ thuật chính cần lưu ý gồm: độ sâu 41 đoạn B1 là ước lượng cận dưới từ Q_mean do thiếu đo sâu thực tế; dải nhân nhám đồng bằng ×1,5 phủ cả ô nước hạ du (3.796 ô đào đáy có n = 0,0495); mưa ERA5 trung bình đồng nhất với tổn thất thấm rất nhỏ (< 0,01%); và chưa xét biên triều biến thiên hay cống thoát nước đô thị." if include_exposure else
            f"Các nguồn bất định kỹ thuật chính cần lưu ý gồm: độ sâu 41 đoạn B1 là ước lượng cận dưới từ Q_mean do thiếu đo sâu thực tế; dải nhân nhám đồng bằng ×1,5 phủ cả ô nước hạ du (3.796 ô đào đáy có n = 0,0495); mưa ERA5 trung bình đồng nhất với tổn thất thấm rất nhỏ (< 0,01%); và chưa xét biên triều biến thiên hay cống thoát nước đô thị (chi tiết đối sánh thực địa tại Hình {fig_lit_num}).",
        ]
    return {"mo_dau": mo_dau, "ch1": ch1, "ch2": ch2, "ch3": ch3, "ket_luan": ket_luan}


def build_summary_edition(mode: str, export_pdf: bool = False) -> dict:
    is_cuong = mode == "cuong"
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    docx_out = OUT_DIR / (
        "Tom_tat_DATN_Vo_Ta_Phong_Ban_Mo_Rong.docx"
        if is_cuong
        else "Tom_tat_DATN_Vo_Ta_Phong_Ban_Gon.docx"
    )
    pdf_out = docx_out.with_suffix(".pdf")
    render_dir = OUT_DIR / ("render_tom_tat_cuong" if is_cuong else "render_tom_tat_phuc")

    stage_path = OUT_DIR / f"_stage_tomtat_{mode}.docx"
    qa_path = OUT_DIR / f"_qa_tomtat_{mode}.docx"

    with zipfile.ZipFile(SOURCE_TEMPLATE, "r") as z:
        package = {name: z.read(name) for name in z.namelist()}

    # Giữ nguyên styles + settings + OMML equations từ template gốc
    styles_root = E.fromstring(package["word/styles.xml"])
    for st in styles_root.findall("w:style", NS):
        sid = st.get(W + "styleId")
        if sid == "Normal":
            st_ppr = st.find("w:pPr", NS)
            if st_ppr is None:
                st_ppr = E.SubElement(st, W + "pPr")
            set_ordered(st_ppr, PPR_ORDER, "widowControl")
            set_ordered(st_ppr, PPR_ORDER, "jc", {W + "val": "both"})
            set_ordered(st_ppr, PPR_ORDER, "spacing", {W + "before": "0", W + "after": "50", W + "line": "264", W + "lineRule": "auto"})
            set_ordered(st_ppr, PPR_ORDER, "ind", {W + "firstLine": "567"})
        elif sid in ("Heading1", "Heading2", "Heading3"):
            st_ppr = st.find("w:pPr", NS)
            if st_ppr is None:
                st_ppr = E.SubElement(st, W + "pPr")
            set_ordered(st_ppr, PPR_ORDER, "jc", {W + "val": "left"})
    package["word/styles.xml"] = E.tostring(styles_root, xml_declaration=True, encoding="UTF-8", standalone=True)

    doc = E.fromstring(package["word/document.xml"])
    rels = E.fromstring(package["word/_rels/document.xml.rels"])
    # Loại bỏ các quan hệ header/footer cũ trong rels trước khi thêm mới cho Section 2
    for rel_el in list(rels.findall(REL + "Relationship")):
        if rel_el.get("Type", "").endswith(("/header", "/footer")):
            rels.remove(rel_el)

    package["word/header_tomtat.xml"] = build_header_xml()
    package["word/footer_tomtat.xml"] = build_footer_xml()
    E.SubElement(rels, REL + "Relationship", {"Id": "rIdTomTatHdr", "Type": NS["r"] + "/header", "Target": "header_tomtat.xml"})
    E.SubElement(rels, REL + "Relationship", {"Id": "rIdTomTatFtr", "Type": NS["r"] + "/footer", "Target": "footer_tomtat.xml"})

    ct_root = E.fromstring(package["[Content_Types].xml"])
    CT_NS = "{http://schemas.openxmlformats.org/package/2006/content-types}"
    for part_name, ctype in [
        ("/word/header_tomtat.xml", "application/vnd.openxmlformats-officedocument.wordprocessingml.header+xml"),
        ("/word/footer_tomtat.xml", "application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"),
    ]:
        if not any(el.get("PartName") == part_name for el in ct_root.findall(CT_NS + "Override")):
            E.SubElement(ct_root, CT_NS + "Override", {"PartName": part_name, "ContentType": ctype})
    package["[Content_Types].xml"] = E.tostring(ct_root, xml_declaration=True, encoding="UTF-8", standalone=True)

    body = doc.find("w:body", NS)
    paras = doc.xpath(".//w:body//w:p", namespaces=NS)

    result: list[E._Element] = []

    def p(txt_val: str = "", sz_hp: str = "26", bold: bool = False, italic: bool = False,
          align: str = "both", first_line: str = "567", left_ind: str = "0",
          before: str = "0", after: str = "50", line: str = "264",
          keep_next: bool = False, page_break_before: bool = False) -> E._Element:
        node = E.Element(W + "p")
        pr = E.SubElement(node, W + "pPr")
        set_ordered(pr, PPR_ORDER, "pStyle", {W + "val": "Normal"})
        if keep_next:
            set_ordered(pr, PPR_ORDER, "keepNext")
            set_ordered(pr, PPR_ORDER, "keepLines")
        if page_break_before:
            set_ordered(pr, PPR_ORDER, "pageBreakBefore")
        set_ordered(pr, PPR_ORDER, "widowControl")
        set_ordered(pr, PPR_ORDER, "spacing", {W + "before": before, W + "after": after, W + "line": line, W + "lineRule": "auto"})
        set_ordered(pr, PPR_ORDER, "ind", {W + "left": left_ind, W + "firstLine": first_line})
        set_ordered(pr, PPR_ORDER, "jc", {W + "val": align})
        if txt_val:
            if align == "both" and "PhuYen_Flood_BGFlood_2021" in txt_val:
                txt_val = txt_val.replace("PhuYen_Flood_BGFlood_2021", "PhuYen_\u200bFlood_\u200bBGFlood_\u200b2021")
            node.append(make_run(txt_val, sz_hp, bold=bold, italic=italic))
        return node

    def apply_subscripts(p_node: E._Element) -> None:
        SUB_MAP = [
            ("Δz_eff", [("Δz", None), ("eff", "sub")]),
            ("z_floor", [("z", None), ("floor", "sub")]),
            ("z_min", [("z", None), ("min", "sub")]),
            ("δz_eff", [("δz", None), ("eff", "sub")]),
            ("Q_mean", [("Q", None), ("mean", "sub")]),
            ("q_r", [("q", None), ("r", "sub")]),
            ("Sfx", [("S", None), ("fx", "sub")]),
            ("Sfy", [("S", None), ("fy", "sub")]),
            ("s/m¹/³", [("s/m", None), ("1/3", "sup")]),
        ]
        for token_raw, repl_parts in SUB_MAP:
            for r_node in list(p_node.findall("w:r", NS)):
                t_node = r_node.find("w:t", NS)
                if t_node is None or not t_node.text or token_raw not in t_node.text:
                    continue
                base_rpr = r_node.find("w:rPr", NS)
                segs = t_node.text.split(token_raw)
                insert_pos = list(p_node).index(r_node)
                p_node.remove(r_node)
                off = 0
                for s_i, seg_txt in enumerate(segs):
                    if seg_txt:
                        rn = E.Element(W + "r")
                        if base_rpr is not None:
                            rn.append(deepcopy(base_rpr))
                        tn = E.SubElement(rn, W + "t", {XML_SPACE: "preserve"})
                        tn.text = seg_txt
                        p_node.insert(insert_pos + off, rn)
                        off += 1
                    if s_i < len(segs) - 1:
                        for sub_s, kind in repl_parts:
                            rs = E.Element(W + "r")
                            rprs = deepcopy(base_rpr) if base_rpr is not None else E.Element(W + "rPr")
                            rs.append(rprs)
                            if kind == "sub":
                                set_ordered(rprs, RPR_ORDER, "vertAlign", {W + "val": "subscript"})
                            elif kind == "sup":
                                set_ordered(rprs, RPR_ORDER, "vertAlign", {W + "val": "superscript"})
                            ts = E.SubElement(rs, W + "t", {XML_SPACE: "preserve"})
                            ts.text = sub_s
                            p_node.insert(insert_pos + off, rs)
                            off += 1

    def protect_inline_refs(p_el: E._Element) -> None:
        if p_el.xpath(".//m:oMath|.//w:drawing", namespaces=NS):
            return
        for r in p_el.findall("w:r", NS):
            t = r.find("w:t", NS)
            if t is None or not t.text:
                continue
            new_t = re.sub(
                r"\b(Hình|hình|Bảng|bảng|Mục|mục|Phụ[\s\u00a0]lục|phụ[\s\u00a0]lục)\s+(\d+(?:\.\d+)+|[A-C]\.\d+)\b",
                lambda m: m.group(1).replace(" ", "\u00a0") + "\u00a0" + m.group(2),
                t.text,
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
            if new_t != t.text:
                t.text = new_t
                t.set(XML_SPACE, "preserve")

    def protect_orphan(p_el: E._Element) -> None:
        if p_el.xpath(".//m:oMath|.//w:drawing", namespaces=NS):
            return
        for r in p_el.findall("w:r", NS):
            t = r.find("w:t", NS)
            if t is None or not t.text or len(t.text) < 25:
                continue
            chars = list(t.text)
            tail = 0
            bound = 0
            for idx_c in range(len(chars) - 1, -1, -1):
                tail += 1
                if chars[idx_c] == "\u00a0":
                    bound += 1
                elif chars[idx_c] == " " and ((bound == 0 and tail <= 34) or (bound < 2 and tail <= 24)):
                    chars[idx_c] = "\u00a0"
                    bound += 1
                if bound >= 2:
                    break
            t.text = "".join(chars)
            t.set(XML_SPACE, "preserve")
            break

    def add_items(items):
        for it in items:
            if isinstance(it, tuple) and it[0] == "CHECK":
                pn = p("✓ " + it[1], sz_hp="26", align="both", first_line="-240", left_ind="425", before="0", after="55", line="270")
            else:
                pn = p(it)
            apply_subscripts(pn)
            protect_inline_refs(pn)
            protect_orphan(pn)
            result.append(pn)

    def add_ch_title(txt_val: str, centered: bool = False, page_break: bool = True):
        pn = p(txt_val, sz_hp="32", bold=True, align=("center" if centered else "left"),
               first_line="0", before=("40" if page_break else "180"), after="70", line="250", keep_next=True, page_break_before=page_break)
        result.append(pn)

    def add_h2(txt_val: str):
        pn = p(txt_val, sz_hp="28", bold=True, align="left", first_line="0", left_ind="284",
               before="120", after="50", line="260", keep_next=True)
        result.append(pn)

    def add_h3(txt_val: str):
        pn = p(txt_val, sz_hp="26", bold=True, italic=True, align="left", first_line="0", left_ind="567",
               before="80", after="40", line="260", keep_next=True)
        result.append(pn)

    def embed_pic(img_path: Path, rid: str, docpr_id: int, docpr_name: str,
                  width_cm: float, max_height_cm: float, caption: str | None = None):
        with PILImage.open(img_path) as im:
            w_px, h_px = im.size
        final_w = min(width_cm, max_height_cm * (w_px / max(h_px, 1)))
        helper = Document()
        helper.add_picture(str(img_path), width=Cm(final_w))
        hp = helper.paragraphs[-1]._p
        for el in hp.xpath(".//a:blip"):
            el.set(R + "embed", rid)
        for el in hp.xpath(".//wp:docPr"):
            el.set("id", str(docpr_id))
            el.set("name", docpr_name)
        media_name = f"tomtat_{mode}_{img_path.name}"
        package[f"word/media/{media_name}"] = img_path.read_bytes()
        E.SubElement(rels, REL + "Relationship", {"Id": rid, "Type": NS["r"] + "/image", "Target": f"media/{media_name}"})
        node = E.fromstring(E.tostring(hp))
        pr = E.Element(W + "pPr")
        node.insert(0, pr)
        if caption is not None:
            set_ordered(pr, PPR_ORDER, "keepNext")
        set_ordered(pr, PPR_ORDER, "spacing", {W + "before": "50", W + "after": "30", W + "line": "240", W + "lineRule": "auto"})
        set_ordered(pr, PPR_ORDER, "ind", {W + "firstLine": "0"})
        set_ordered(pr, PPR_ORDER, "jc", {W + "val": "center"})
        result.append(node)
        if caption is not None:
            cp = p(caption, sz_hp="24", align="center", first_line="0", before="20", after="80", line="240")
            apply_subscripts(cp)
            protect_inline_refs(cp)
            result.append(cp)

    def set_borders_none(parent_pr, tag_name: str):
        b_el = E.Element(W + tag_name)
        sides = ("top", "left", "bottom", "right", "insideH", "insideV") if tag_name == "tblBorders" else ("top", "left", "bottom", "right")
        for side in sides:
            E.SubElement(b_el, W + side, {W + "val": "none", W + "sz": "0", W + "space": "0", W + "color": "auto"})
        set_ordered(parent_pr, TBLPR_ORDER if tag_name == "tblBorders" else TCPR_ORDER, tag_name)
        old = parent_pr.find(W + tag_name)
        parent_pr.replace(old, b_el)

    def _omml_ctrl_rpr(pr_el: E._Element) -> None:
        ctrl = E.SubElement(pr_el, M + "ctrlPr")
        wrpr = E.SubElement(ctrl, W + "rPr")
        E.SubElement(wrpr, W + "rFonts", {W + "ascii": "Cambria Math", W + "hAnsi": "Cambria Math"})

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

    def add_eq(p_index: int, eq_num: int):
        src_p = deepcopy(paras[p_index])
        om = src_p.find(".//m:oMath", NS)
        assert om is not None
        om_copy = deepcopy(om)
        # Sửa Eq (2) thêm + q_r, Eq (5) min/sqrt đứng thẳng, Eq (6) cos^2 & min đứng thẳng giống build_do_an_phuc.py
        if p_index == 312:
            for mr in list(om_copy.findall("m:r", NS)):
                mt = mr.find("m:t", NS)
                if mt is not None and mt.text and "R - I" in mt.text:
                    mt.text = " = R − I + "
                    mt.set(XML_SPACE, "preserve")
                    ssub = E.Element(M + "sSub")
                    _omml_ctrl_rpr(E.SubElement(ssub, M + "sSubPr"))
                    E.SubElement(ssub, M + "e").append(make_omml_run("q"))
                    E.SubElement(ssub, M + "sub").append(make_omml_run("r"))
                    om_copy.insert(list(om_copy).index(mr) + 1, ssub)
                    break
        elif p_index == 320:
            for den in om_copy.xpath(".//m:den", namespaces=NS):
                d_txt = "".join(den.xpath(".//m:t/text()", namespaces=NS))
                if "√(gh)" in d_txt:
                    prefix = d_txt.split("√(gh)", 1)[0]
                    for ch in list(den):
                        den.remove(ch)
                    den.append(make_omml_run(prefix, preserve=True))
                    den.append(make_omml_sqrt("gh"))
            fracs = om_copy.findall("m:f", NS)
            if len(fracs) == 2:
                f_x, f_y = fracs[0], fracs[1]
                for ch in list(om_copy):
                    om_copy.remove(ch)
                om_copy.append(make_omml_run("Δt ≤ C · ", preserve=True))
                ssub = E.Element(M + "sSub")
                _omml_ctrl_rpr(E.SubElement(ssub, M + "sSubPr"))
                E.SubElement(ssub, M + "e").append(make_omml_run("min", upright=True))
                E.SubElement(ssub, M + "sub").append(make_omml_run("i, j"))
                om_copy.append(ssub)
                om_copy.append(make_omml_delim([f_x, make_omml_run(", ", preserve=True), f_y]))
        elif p_index == 631:
            ssups = om_copy.findall("m:sSup", NS)
            fracs = om_copy.findall("m:f", NS)
            if ssups and len(fracs) == 2:
                ssup_cos = ssups[0]
                e_run = ssup_cos.find("./m:e/m:r", NS)
                if e_run is not None and e_run.find("m:rPr", NS) is None:
                    mrpr = E.Element(M + "rPr")
                    E.SubElement(mrpr, M + "sty", {M + "val": "p"})
                    e_run.insert(0, mrpr)
                f_pi2, f_sw = fracs[0], fracs[1]
                for ch in list(om_copy):
                    om_copy.remove(ch)
                om_copy.append(make_omml_run("w(s) = ", preserve=True))
                om_copy.append(ssup_cos)
                inner_min = make_omml_delim([f_sw, make_omml_run(", 1", preserve=True)])
                outer_arg = make_omml_delim([
                    f_pi2,
                    make_omml_run(" ", preserve=True),
                    make_omml_run("min", upright=True),
                    inner_min,
                ])
                om_copy.append(outer_arg)
                om_copy.append(make_omml_run(";     δz = d · w(s)", preserve=True))
        for mt_node in om_copy.xpath(".//m:t", namespaces=NS):
            if mt_node.text and "-" in mt_node.text:
                mt_node.text = mt_node.text.replace("-", "−")

        tbl = E.Element(W + "tbl")
        tbl_pr = E.SubElement(tbl, W + "tblPr")
        set_ordered(tbl_pr, TBLPR_ORDER, "tblW", {W + "w": "9071", W + "type": "dxa"})
        set_ordered(tbl_pr, TBLPR_ORDER, "jc", {W + "val": "center"})
        set_borders_none(tbl_pr, "tblBorders")
        set_ordered(tbl_pr, TBLPR_ORDER, "tblLayout", {W + "type": "fixed"})
        cmar = set_ordered(tbl_pr, TBLPR_ORDER, "tblCellMar")
        for s in ("top", "left", "bottom", "right"):
            E.SubElement(cmar, W + s, {W + "w": "0", W + "type": "dxa"})
        grid = E.SubElement(tbl, W + "tblGrid")
        for wc_val in ("850", "7371", "850"):
            E.SubElement(grid, W + "gridCol", {W + "w": wc_val})
        tr = E.SubElement(tbl, W + "tr")
        E.SubElement(E.SubElement(tr, W + "trPr"), W + "cantSplit")
        for idx_c, wc_val in enumerate(("850", "7371", "850")):
            tc = E.SubElement(tr, W + "tc")
            tcpr = E.SubElement(tc, W + "tcPr")
            set_ordered(tcpr, TCPR_ORDER, "tcW", {W + "w": wc_val, W + "type": "dxa"})
            set_borders_none(tcpr, "tcBorders")
            set_ordered(tcpr, TCPR_ORDER, "vAlign", {W + "val": "center"})
            pc = E.SubElement(tc, W + "p")
            pcpr = E.SubElement(pc, W + "pPr")
            set_ordered(pcpr, PPR_ORDER, "spacing", {W + "before": "40", W + "after": "40", W + "line": "240", W + "lineRule": "auto"})
            set_ordered(pcpr, PPR_ORDER, "ind", {W + "firstLine": "0"})
            if idx_c == 1:
                set_ordered(pcpr, PPR_ORDER, "jc", {W + "val": "center"})
                pc.append(om_copy)
            elif idx_c == 2:
                set_ordered(pcpr, PPR_ORDER, "jc", {W + "val": "right"})
                pc.append(make_run(f"({eq_num})", "26"))
        result.append(tbl)

    def add_table(caption: str, rows: list[list[str]], widths: tuple[int, ...], center_cols: set[int]):
        cp = p(caption, sz_hp="24", align="center", first_line="0", before="80", after="50", line="240", keep_next=True)
        apply_subscripts(cp)
        protect_inline_refs(cp)
        result.append(cp)

        tbl = E.Element(W + "tbl")
        tbl_pr = E.SubElement(tbl, W + "tblPr")
        set_ordered(tbl_pr, TBLPR_ORDER, "tblW", {W + "w": str(sum(widths)), W + "type": "dxa"})
        set_ordered(tbl_pr, TBLPR_ORDER, "jc", {W + "val": "center"})
        set_ordered(tbl_pr, TBLPR_ORDER, "tblLayout", {W + "type": "fixed"})
        bdr = set_ordered(tbl_pr, TBLPR_ORDER, "tblBorders")
        for s in ("top", "left", "bottom", "right", "insideH", "insideV"):
            E.SubElement(bdr, W + s, {W + "val": "single", W + "sz": "6", W + "space": "0", W + "color": "333333"})
        grid = E.SubElement(tbl, W + "tblGrid")
        for wv in widths:
            E.SubElement(grid, W + "gridCol", {W + "w": str(wv)})

        for r_i, row_vals in enumerate(rows):
            is_hdr = r_i == 0
            is_tot = r_i == len(rows) - 1 and any(k in row_vals[0] for k in ("Tổng",))
            tr = E.SubElement(tbl, W + "tr")
            trpr = E.SubElement(tr, W + "trPr")
            E.SubElement(trpr, W + "cantSplit")
            if is_hdr:
                E.SubElement(trpr, W + "tblHeader")
            for c_i, val in enumerate(row_vals):
                tc = E.SubElement(tr, W + "tc")
                tcpr = E.SubElement(tc, W + "tcPr")
                set_ordered(tcpr, TCPR_ORDER, "tcW", {W + "w": str(widths[c_i]), W + "type": "dxa"})
                if is_hdr:
                    set_ordered(tcpr, TCPR_ORDER, "shd", {W + "val": "clear", W + "color": "auto", W + "fill": "2F5597"})
                elif r_i % 2 == 0:
                    set_ordered(tcpr, TCPR_ORDER, "shd", {W + "val": "clear", W + "color": "auto", W + "fill": "F2F5F9"})
                tcmar = set_ordered(tcpr, TCPR_ORDER, "tcMar")
                for side, mw in (("top", "40"), ("left", "75"), ("bottom", "40"), ("right", "75")):
                    E.SubElement(tcmar, W + side, {W + "w": mw, W + "type": "dxa"})
                set_ordered(tcpr, TCPR_ORDER, "vAlign", {W + "val": "center"})
                pc = E.SubElement(tc, W + "p")
                pcpr = E.SubElement(pc, W + "pPr")
                if r_i < len(rows) - 1 and len(rows) <= 6:
                    set_ordered(pcpr, PPR_ORDER, "keepNext")
                set_ordered(pcpr, PPR_ORDER, "spacing", {W + "before": "20", W + "after": "20", W + "line": "232", W + "lineRule": "auto"})
                set_ordered(pcpr, PPR_ORDER, "ind", {W + "firstLine": "0"})
                set_ordered(pcpr, PPR_ORDER, "jc", {W + "val": ("center" if (is_hdr or c_i in center_cols) else "left")})
                rn = make_run(val, sz_halfpt="21", bold=(is_hdr or is_tot))
                if is_hdr:
                    rpr_c = rn.find("w:rPr", NS)
                    set_ordered(rpr_c, RPR_ORDER, "color", {W + "val": "FFFFFF"})
                pc.append(rn)
                apply_subscripts(pc)
                protect_inline_refs(pc)
        result.append(tbl)
        result.append(p("", sz_hp="12", first_line="0", before="0", after="40", line="120"))

    # ==================== 1. TRANG BÌA CHUẨN MẪU THẦY PHÚC (SECTION 1) ====================
    result.append(p("ĐẠI HỌC QUỐC GIA HÀ NỘI", sz_hp="24", bold=True, align="center", first_line="0", before="240", after="20", line="240"))
    result.append(p("TRƯỜNG ĐẠI HỌC CÔNG NGHỆ", sz_hp="24", bold=True, align="center", first_line="0", before="0", after="20", line="240"))
    sep_cov = p("", sz_hp="12", align="center", first_line="0", before="20", after="260", line="120")
    sep_ppr = sep_cov.find("w:pPr", NS)
    set_ordered(sep_ppr, PPR_ORDER, "ind", {W + "left": "2500", W + "right": "2500", W + "firstLine": "0"})
    sep_bdr = set_ordered(sep_ppr, PPR_ORDER, "pBdr")
    E.SubElement(sep_bdr, W + "bottom", {W + "val": "single", W + "sz": "8", W + "space": "1", W + "color": "000000"})
    result.append(sep_cov)

    embed_pic(FIG_DIR / "logo_uet_vnu.png", "rIdUetLogoCover", 901, "Logo UET VNU", width_cm=3.95, max_height_cm=4.00, caption=None)
    result.append(p("", sz_hp="26", first_line="0", before="120", after="220", line="240"))

    result.append(p("Võ Tá Phong", sz_hp="28", bold=True, align="center", first_line="0", before="60", after="560", line="240"))
    result.append(p("NGHIÊN CỨU ỨNG DỤNG MÔ HÌNH THỦY ĐỘNG LỰC", sz_hp="34", bold=True, align="center", first_line="0", before="0", after="80", line="260"))
    result.append(p("KẾT HỢP HIỆU CHỈNH DEM TRONG THÀNH LẬP", sz_hp="34", bold=True, align="center", first_line="0", before="0", after="80", line="260"))
    result.append(p("BẢN ĐỒ ĐỘ SÂU NGẬP LỤT", sz_hp="34", bold=True, align="center", first_line="0", before="0", after="680", line="260"))

    result.append(p("TÓM TẮT ĐỒ ÁN TỐT NGHIỆP ĐẠI HỌC HỆ CHÍNH QUY", sz_hp="28", bold=True, align="center", first_line="0", before="0", after="80", line="240"))
    result.append(p("Ngành: Công nghệ Hàng không Vũ trụ", sz_hp="28", bold=True, align="center", first_line="0", before="0", after="3550", line="240"))
    result.append(p("Hà Nội, năm 2026", sz_hp="24", bold=True, align="center", first_line="0", before="0", after="0", line="240"))

    # Section break kết thúc trang Bìa (khung viền đôi, không header/footer)
    p_sec1 = E.Element(W + "p")
    ppr_s1 = E.SubElement(p_sec1, W + "pPr")
    sect1 = E.SubElement(ppr_s1, W + "sectPr")
    E.SubElement(sect1, W + "type", {W + "val": "nextPage"})
    E.SubElement(sect1, W + "pgSz", {W + "w": "11906", W + "h": "16838"})
    E.SubElement(sect1, W + "pgMar", {W + "top": "1417", W + "right": "1417", W + "bottom": "1417", W + "left": "1417", W + "header": "709", W + "footer": "709", W + "gutter": "0"})
    pbdr1 = E.SubElement(sect1, W + "pgBorders", {W + "offsetFrom": "page"})
    for side in ("top", "left", "bottom", "right"):
        E.SubElement(pbdr1, W + side, {W + "val": "double", W + "sz": "12", W + "space": "24", W + "color": "000000"})
    result.append(p_sec1)

    # ==================== 2. NỘI DUNG TÓM TẮT ĐATN (15–20 TRANG, BẮT ĐẦU TRANG 1) ====================
    c = get_tom_tat_content(is_cuong)

    add_ch_title("Mở đầu", centered=True, page_break=False)
    for h_sub, paras_sub in c["mo_dau"]:
        add_h2(h_sub)
        add_items(paras_sub)

    add_ch_title("Chương 1: Tổng quan tài liệu và cơ sở lý thuyết", centered=False, page_break=False)
    add_h2("1.1. Tổng quan nghiên cứu ngập lụt và hướng tiếp cận")
    add_items(c["ch1"]["1_1"])
    add_h2("1.2. Cơ sở viễn thám SAR, GIS – GeoDatabase và dữ liệu DEM")
    add_items(c["ch1"]["1_2_before_fig"])
    embed_pic(
        FIG_DIR / "ch1_mat_cat_dem_va_day_song.png", "rIdTTSarDem1", 911, "Mat cat DEM va day song",
        14.6, 8.0,
        "Hình 1.1: Mặt cắt ngang hạ lưu sông Ba từ Copernicus DEM gốc (BASE), đáy cosin (CENTRAL) và mực nước 102 giờ",
    )
    add_h2("1.3. Mô hình thủy động lực BG_Flood và ước lượng độ sâu lòng dẫn")
    add_items(c["ch1"]["1_3_before_eq1"])
    add_eq(307, 1)
    add_items(c["ch1"]["1_3_eq1_after"])
    add_eq(312, 2)
    add_eq(314, 3)
    add_eq(315, 4)
    add_items(c["ch1"]["1_3_after_eq4"])
    add_eq(320, 5)
    add_items(c["ch1"]["1_3_after_eq5"])

    add_ch_title("Chương 2: Phương pháp nghiên cứu và quy trình thực hiện", centered=False, page_break=False)
    add_h2("2.1. Sơ đồ tổng thể quy trình nghiên cứu")
    add_items(c["ch2"]["2_1"])
    embed_pic(
        FIG_DIR / ("so_do_quy_trinh_cuong.png" if is_cuong else "so_do_quy_trinh_phuc.png"),
        "rIdTTFlow21", 912, "So do quy trinh nghien cuu",
        14.8, 10.6,
        "Hình 2.1: Sơ đồ tổng thể quy trình nghiên cứu và đóng gói dữ liệu của đồ án",
    )
    add_h2("2.2. Quy trình biên tập bộ dữ liệu GIS 30 m và đóng gói GeoDatabase")
    add_items(c["ch2"]["2_2"])
    add_h2("2.3. Phương pháp đào hạ thấp lòng sông (khoét đáy) trên DEM")
    add_items(c["ch2"]["2_3_before_eq6"])
    add_eq(631, 6)
    add_items(c["ch2"]["2_3_after_eq6"])
    embed_pic(
        FIG_DIR / "09_BieuDo_PhuongPhapHieuChinhDaySong.png", "rIdTTCos22", 913, "Phuong phap dao cosin va kenh mau",
        12.4, 9.2,
        "Hình 2.2: Hàm trọng số cosin (a), chặn sàn an toàn −3,50 m (b), mặt cắt sông Ba (c) và kiểm chứng kênh mẫu (d)",
    )
    add_table("Bảng 2.1: Kết quả đối chứng mặt cắt ngang lòng dẫn trên kênh mẫu 8.192 ô tại t = 3.600 s", c["ch2"]["tab_2_1"], (3071, 1450, 1650, 1350, 1550), {1, 2, 3, 4})
    add_h2("2.4. Thiết lập mô hình BG_Flood trên GPU và phương pháp kiểm chứng")
    add_items(c["ch2"]["2_4"])

    add_ch_title("Chương 3: Kết quả thực nghiệm và thảo luận", centered=False, page_break=True)
    add_h2("3.1. Khu vực nghiên cứu và bộ dữ liệu GIS chuẩn hóa 30 m")
    add_items([c["ch3"]["3_1"][0]])
    add_table("Bảng 3.1: Danh mục bộ dữ liệu không gian, thủy văn và kiểm chứng chuẩn hóa GIS 30 m", c["ch3"]["tab_3_1"], (2050, 3150, 3871), set())
    embed_pic(
        FIG_DIR / "03_BanDo_BonLopDuLieuDiaHinh_MatDem_30m.png", "rIdTTInp31", 914, "Bon lop mat dem 30m",
        13.2, 14.0,
        "Hình 3.1: Bốn lớp dữ liệu địa hình và mặt đệm 30 m sau chuẩn hóa GIS (DEM, Độ dốc, HAND, Manning n)",
    )
    add_items([c["ch3"]["3_1"][1]])
    embed_pic(
        FIG_DIR / "10_BanDo_MienTinhToan_BienThuyVan_2021.png", "rIdTTForc32", 915, "Mien tinh va dien bien thuy van",
        13.8, 13.6,
        "Hình 3.2: Miền tính 63 × 63 km, điều kiện biên và diễn biến lưu lượng 4 cửa sông – mưa ERA5 (0–105 giờ)",
    )

    add_h2("3.2. Kết quả thiết lập mô hình và hiệu chỉnh địa hình lòng dẫn (CENTRAL)")
    add_items(c["ch3"]["3_2_before"])
    add_table("Bảng 3.2: Thông số thiết lập chính và kết quả hiệu chỉnh DEM lòng dẫn tại Phú Yên", c["ch3"]["tab_3_2"], (2750, 6321), set())
    embed_pic(
        FIG_DIR / "11_BanDo_HaThapDaySong_ChenhLechNgap.png", "rIdTTBed33", 916, "Ha thap day va chenh lech thuy luc",
        14.2, 12.0,
        "Hình 3.3: Phân bố mức hạ đáy (a–b), chênh lệch độ sâu Δh (c) và cao độ mặt nước Δη tại 102 giờ (d)",
    )
    add_items(c["ch3"]["3_2_after"])

    add_h2("3.3. Kết quả mô phỏng truyền lũ, dòng chảy và bản đồ độ sâu ngập lụt")
    add_items(c["ch3"]["3_3_before"])
    embed_pic(
        FIG_DIR / "12_BanDo_DienBienLanTruyenLu_6MocThoiGian.png", "rIdTT6Stg34", 917, "Dien bien 6 moc va chuoi 35 khung",
        14.2, 15.0,
        "Hình 3.4: Diễn biến lan truyền sóng lũ CENTRAL qua 6 mốc thời gian (a–f), đường cong 35 khung (g) và chênh lệch (h)",
    )
    add_items(c["ch3"]["3_3_mid"])
    embed_pic(
        FIG_DIR / "13_BanDo_VanToc_LuuLuongDonVi_DoSauNgap_TuyHoa.png", "rIdTTHyd35", 918, "Van toc q va 6 cap do sau",
        12.9, 11.4,
        "Hình 3.5: Trường vận tốc |U| (a), lưu lượng đơn vị q (b) và bản đồ 6 cấp độ sâu ngập Tuy Hòa tại 102 giờ (c)",
    )
    add_table("Bảng 3.3: Thống kê diện tích đất liền ngập (h > 0,3 m) theo 6 cấp độ sâu tại mốc 102 giờ", c["ch3"]["tab_3_3"], (2050, 1200, 1350, 1300, 3171), {1, 2, 3})

    if is_cuong:
        add_h3("Ảnh hưởng ngập lụt tới dân cư – cây trồng và phân vùng 4 cấp cảnh báo")
        add_items([c["ch3"]["3_3_exposure"]])
        embed_pic(
            FIG_DIR / "15_BanDo_PhanVung_4CapCanhBaoNguyHiemLuLut_TuyHoa.png", "rIdTTWarnC", 919, "Phan vung 4 cap canh bao",
            13.6, 10.0,
            "Hình 3.6: Bản đồ phân vùng 4 cấp cảnh báo nguy hiểm lũ lụt tại đồng bằng Tuy Hòa (t ≈ 102 giờ)",
        )
        fig_sar_num, fig_lit_num, fig_gdb_num = "3.7", "3.8", "3.9"
    else:
        fig_sar_num, fig_lit_num, fig_gdb_num = "3.6", "3.7", "3.8"

    add_h2("3.4. Kiểm chứng kết quả mô phỏng với ảnh Sentinel-1A SAR và số liệu thực địa")
    add_items(c["ch3"]["3_4_sar"])
    embed_pic(
        FIG_DIR / "ch3_so_sanh_sar_truoc_sau_hand.png", "rIdTTSar36", 920, "Kiem chung SAR truoc sau HAND",
        13.8, 12.2,
        f"Hình {fig_sar_num}: Đối chiếu không gian với Sentinel-1A SAR trước (a) và sau lọc bóng núi HAND ≤ 15 m (b–c)",
    )
    add_table("Bảng 3.4: Tổng hợp kết quả kiểm chứng không gian Sentinel-1A SAR và số liệu thực địa sưu tầm năm 2021", c["ch3"]["tab_3_4"], (2950, 2021, 2050, 2050), {2, 3})
    add_items(c["ch3"]["3_4_field"])
    embed_pic(
        FIG_DIR / "17_BieuDo_KiemDinhThucDia_RTK_20VetLu.png", "rIdTTLit37", 921, "Kiem dinh RTK va 20 vet lu",
        14.0, 8.0,
        f"Hình {fig_lit_num}: Đối sánh diện tích ngập 4 địa phương (Lê Đức Hạnh và cs., 2022) và xu thế 20 vết lũ sông Ba (Lương Hữu Dũng và cs., 2024)",
    )

    add_h2("3.5. Kết quả xây dựng Cơ sở dữ liệu địa lý (GeoDatabase) tích hợp trong QGIS")
    add_items(c["ch3"]["3_5"])
    add_table("Bảng 3.5: Kết quả thực thi các phép truy vấn SQL và không gian trên PhuYen_Flood_BGFlood_2021.gpkg", c["ch3"]["tab_3_5"], (2650, 6421), set())
    embed_pic(
        FIG_DIR / "ch3_geodatabase_qgis_truy_van.png", "rIdTTGdb38", 922, "GeoDatabase QGIS va truy van SQL",
        14.0, 9.6,
        f"Hình {fig_gdb_num}: Minh họa tích hợp không gian trên QGIS 3.44 (a) và kết quả truy vấn SQL 1–2 từ GeoPackage (b–c)",
    )

    add_ch_title("Kết luận và kiến nghị", centered=True, page_break=False)
    add_h2("1. Kết luận")
    add_items(c["ket_luan"]["ket_luan"])
    add_h2("2. Kiến nghị hướng phát triển")
    add_items(c["ket_luan"]["kien_nghi"])

    # Kết thúc Section 2 với Header & Footer đánh số từ trang 1
    sect2 = E.Element(W + "sectPr")
    E.SubElement(sect2, W + "headerReference", {W + "type": "default", R + "id": "rIdTomTatHdr"})
    E.SubElement(sect2, W + "footerReference", {W + "type": "default", R + "id": "rIdTomTatFtr"})
    E.SubElement(sect2, W + "pgSz", {W + "w": "11906", W + "h": "16838"})
    E.SubElement(sect2, W + "pgMar", {W + "top": "1417", W + "right": "1134", W + "bottom": "1417", W + "left": "1701", W + "header": "709", W + "footer": "709", W + "gutter": "0"})
    E.SubElement(sect2, W + "pgNumType", {W + "fmt": "decimal", W + "start": "1"})

    for el in result:
        for mkr in el.xpath(".//w:lastRenderedPageBreak", namespaces=NS):
            mkr.getparent().remove(mkr)
    for el in list(body):
        body.remove(el)
    for el in result:
        body.append(el)
    body.append(sect2)

    package["word/document.xml"] = E.tostring(doc, xml_declaration=True, encoding="UTF-8", standalone=True)
    package["word/_rels/document.xml.rels"] = E.tostring(rels, xml_declaration=True, encoding="UTF-8", standalone=True)

    settings = E.fromstring(package["word/settings.xml"])
    upd = settings.find("w:updateFields", NS)
    if upd is None:
        upd = E.SubElement(settings, W + "updateFields")
    upd.set(W + "val", "true")
    package["word/settings.xml"] = E.tostring(settings, xml_declaration=True, encoding="UTF-8", standalone=True)

    with zipfile.ZipFile(stage_path, "w", zipfile.ZIP_DEFLATED) as zout:
        for nm, data in package.items():
            zout.writestr(nm, data)

    if export_pdf:
        import fitz
        import win32com.client as win32

        render_dir.mkdir(parents=True, exist_ok=True)
        for old_png in render_dir.glob("page-*.png"):
            old_png.unlink()

        shutil.copy2(stage_path, qa_path)
        print(f"[TomTat {mode}] Rendering DOCX & PDF via Word COM...")
        wapp = win32.DispatchEx("Word.Application")
        wapp.Visible = False
        wapp.DisplayAlerts = 0
        try:
            wdoc = wapp.Documents.Open(str(qa_path), False, False)
            wdoc.TrackRevisions = False
            wdoc.PrintRevisions = False
            wdoc.Fields.Update()
            wdoc.Repaginate()
            wdoc.Save()
            wdoc.ExportAsFixedFormat(str(pdf_out), 17)
            n_pages = wdoc.ComputeStatistics(2)
            wdoc.Close(0)
            print(f"[TomTat {mode}] Word pages={n_pages} (numbered content pages={n_pages - 1})")
        finally:
            wapp.Quit()

        time.sleep(0.4)
        shutil.copy2(qa_path, docx_out)

        pdf_doc = fitz.open(str(pdf_out))
        for p_i in range(len(pdf_doc)):
            pix = pdf_doc[p_i].get_pixmap(dpi=150, alpha=False)
            pix.save(str(render_dir / f"page-{p_i + 1}.png"))
        n_pdf = len(pdf_doc)
        pdf_doc.close()

        stage_path.unlink(missing_ok=True)
        qa_path.unlink(missing_ok=True)
        return {"mode": mode, "docx": docx_out.name, "pdf": pdf_out.name, "total_pages": n_pages, "content_pages": n_pdf - 1}

    shutil.copy2(stage_path, docx_out)
    stage_path.unlink(missing_ok=True)
    return {"mode": mode, "docx": docx_out.name, "pdf": None}


def main():
    global FIG_DIR, OUT_DIR
    ap = argparse.ArgumentParser(description="Build UET thesis summary DOCX (and optional PDF via Word COM)")
    ap.add_argument("--mode", choices=["phuc", "cuong", "both"], default="phuc")
    ap.add_argument("--figures-dir", type=Path, default=None)
    ap.add_argument("--output-dir", type=Path, default=None)
    ap.add_argument("--export-pdf", action="store_true", help="Use Microsoft Word COM + PyMuPDF on Windows to export PDF")
    args = ap.parse_args()
    if args.figures_dir is not None:
        FIG_DIR = args.figures_dir.resolve()
    if args.output_dir is not None:
        OUT_DIR = args.output_dir.resolve()
    modes = ["phuc", "cuong"] if args.mode == "both" else [args.mode]
    for m in modes:
        res = build_summary_edition(m, export_pdf=args.export_pdf)
        print(f"[TOM TAT OK] {res}")


if __name__ == "__main__":
    main()
