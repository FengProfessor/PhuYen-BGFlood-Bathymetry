# -*- coding: utf-8 -*-
"""
Danh mục 24 nguồn tham khảo MỞ MIỄN PHÍ 100% (Open Access, HTTP 200 đã kiểm chứng thực tế),
tích hợp đầy đủ:
  - BG_Flood Official Wiki Manual (cơ chế tham số `river = Fluxfile,xstart,xend,ystart,yend;` và điều kiện biên 0/2),
  - Quyết định số 878/QĐ-TTg của Thủ tướng Chính phủ (2018) về Quy trình vận hành liên hồ chứa trên lưu vực sông Ba,
  - Đặc điểm Thiên tai Việt Nam năm 2021 của Ban Chỉ đạo Quốc gia về Phòng, chống thiên tai (2022),
  - Nguyễn Bách Tùng và cộng sự (2021) về thủy văn – ngập lụt hạ lưu sông Kỳ Lộ, đập Tam Giang và Đầm Ô Loan,
  - Global 30m HAND trên GEE Community Catalog (Donchyts và cộng sự, 2016),
kèm siêu dữ liệu chuẩn Word Bibliography IEEE (`customXml/item1.xml`) và vị trí đối chứng chính xác từng dòng/trang/điều khoản.
"""
from __future__ import annotations

from sources_open_access_sv import OPEN_ACCESS_SOURCES as _BASE_20_SOURCES

OPEN_ACCESS_SOURCES = {k: dict(v) for k, v in _BASE_20_SOURCES.items()}

# 1. Cập nhật Nguồn [2] sang tài liệu chính thức QGIS 3.44 LTR & Nguồn [4] (Bosserelle2020 -> IEEE [12]): Wiki Manual chính thức
OPEN_ACCESS_SOURCES[2].update({
    "author": "QGIS Project – Open Source Geospatial Foundation (OSGeo)",
    "title": "QGIS 3.44 Desktop User Guide: Working with Projections, Raster/Vector Data, GeoPackage (OGC), Relations and DB Manager SQL Views",
    "publisher": "QGIS 3.44 LTR Official Documentation (OSGeo)",
    "year": "2025",
    "url": "https://docs.qgis.org/3.44/en/docs/user_manual/",
    "doc_type": "Tài liệu hướng dẫn sử dụng chính thức mã nguồn mở của OSGeo/QGIS 3.44 LTR (HTML)",
    "where_in_link": (
        "• Mục 6 'Working with Projections' (`working_with_projections/working_with_projections.html`): Thiết lập và tái chiếu hệ quy chiếu phẳng UTM (`EPSG:32649`).\n"
        "• Mục 11 'Managing Data Source' (`managing_data_source/opening_data.html` & DB Manager): Chuẩn mở OGC GeoPackage (`.gpkg` trên nền SQLite), chỉ mục không gian R-tree và truy vấn SQL Views.\n"
        "• Mục 12 'Working with Vector Data' (`working_with_vector/index.html`): Thuộc tính vector, thiết lập quan hệ liên bảng (`QgsRelation`) 1–N và siêu dữ liệu chuẩn ISO 19115.\n"
        "• Mục 13 'Working with Raster Data' (`working_with_raster/index.html`): Tổ chức lưới ô vuông raster, chuẩn GeoTIFF nén DEFLATE và phép lấy mẫu lại."
    ),
})

OPEN_ACCESS_SOURCES[4].update({
    "author": "C. Bosserelle, E. M. Lane, A. Harang (NIWA)",
    "title": "BG-Flood: A GPU adaptive, open-source, general inundation hazard model (Official GitHub Repository & Technical Wiki Manual)",
    "publisher": "NIWA Open-Source GitHub Repository & Technical Wiki Manual",
    "year": "2022",
    "url": "https://github.com/CyprienBosserelle/BG_Flood/wiki/Manual",
    "doc_type": "Tài liệu hướng dẫn kỹ thuật chính thức (Wiki Manual) & kho mã nguồn mở trên GitHub (HTML)",
    "where_in_link": (
        "• Mục 'Computational mesh' & kho mã nguồn chính (`https://github.com/CyprienBosserelle/BG_Flood`, thư mục `src/`): Tổ chức lưới chia khối vuông 16 × 16 ô (Block-uniform Quadtree) kèm viền đệm halo chạy song song trên GPU, điều kiện ổn định CFL = 0,5, tham số mặt nạ `mask = 9999.0`, `minmask` và khởi tạo mực nước `zsinit`.\n"
        "• Bảng 'Forcing/Boundary' (dòng 67–73 bản gốc `Manual.md`) & mục 'Boundaries' (dòng 145–160): Quy định khai báo 4 biên miền tính (`left`, `right`, `top`, `bottom`) với mã `0` (tường kín không cho dòng chảy đi qua), `1` (Neumann đạo hàm bậc không) và `2` (Dirichlet mực nước cho trước) trong bản C++ gốc; lưu ý bản triển khai GPU Python/CuPy sử dụng trong đồ án hoán đổi mã `1` và `2` (`0` tường kín, `1` mực nước cho trước, `2` thoát tự do không phản xạ) và bổ sung tham số `minmask`.\n"
        "• Bảng 'Forcing/Boundary' (dòng 92) & mục 'Rivers and Area discharge' (dòng 204–209): Quy định nguyên văn cơ chế đặt nguồn xả lũ sông dạng hộp diện tích: \"At this stage river can only be added to the model as a vertical discharge where the water is added to a square on the model with no velocity. To add rivers add a line per river with the parameters: `river = Fluxfile,xstart,xend,ystart,yend;` where `Fluxfile` is a 2 column text file containing time and dicharge in m3/s; `xstart` is the left coordinate of the square...\"."
    ),
})

# 2. Bổ sung đối chứng Mục 2.1, 2.3, 3.2 (biên lưu lượng sau hồ Sông Ba Hạ & Sông Hinh) và sửa chính xác 17,60 m ở điểm vết lũ 19 của Nguồn [8] (IEEE [1])
OPEN_ACCESS_SOURCES[8]["where_in_link"] = (
    "• Trang 1/12 (tr. 65 tạp chí), dòng 4–22 (Tóm tắt): Thiết lập mô hình thủy lực cho hạ lưu sông Ba (hiệu chỉnh/kiểm định trận lũ lớn năm 2009, 2016, 2021 tại trạm Phú Lâm); chỉ rõ ngập lụt diện rộng tại Đông Hòa, Phú Hòa, Tây Hòa và TP. Tuy Hòa.\n"
    "• Trang 2/12 (tr. 66, Mục 2.1) & Trang 4–5/12 (tr. 68–69, Mục 2.3, 3.2): Xác định phạm vi mô phỏng thủy lực hạ lưu sông Ba tính từ sau tuyến công trình hồ thủy điện Sông Ba Hạ và hồ thủy điện Sông Hinh (hai hồ điều tiết dòng chảy lũ đầu vào cho hạ du) chảy qua trạm Củng Sơn, đập Đồng Cam, trạm Phú Lâm ra cửa Đà Diễn; chỉ rõ mạng trạm đo mưa quốc gia trong Phú Yên và 59 mặt cắt lòng sông.\n"
    "• Trang 7/12 (tr. 71), Hình 8 & Hình 10: Đồ thị lưu lượng thực đo tại trạm Củng Sơn và mực nước thực đo tại trạm Phú Lâm trận lũ cuối tháng 11/2021 (duy trì mức vừa ngày 27–29/11 rồi tăng dựng đứng đạt đỉnh trong ngày 30/11/2021).\n"
    "• Trang 8/12 (tr. 72), Bảng 1 'Kết quả kiểm định vết lũ năm 2021': Công bố 20 tọa độ điểm điều tra vết lũ thực đo đợt tháng 11/2021 dọc hạ lưu sông Ba (cao độ Z_thực đo hạ dần từ 17,60 m ở thượng lưu về 4,08–5,77 m gần cửa biển Tuy Hòa)."
)

# 3. Cập nhật toàn bộ trường thesis_usage khớp 1-1 với đề cương & đánh số bảng/hình của phiên bản 20261126
_UPDATED_THESIS_USAGE = {
    1: "Cơ sở viễn thám chủ động radar SAR, cơ chế phản xạ gương làm mặt nước tối màu (dB thấp), nhiễu phản xạ góc đôi từ nhà cửa/thân cây, lọc bóng sườn núi và nguồn hình minh họa Hình 1.1 (Mở đầu; Mục 1.1.2; Mục 1.2.1; Hình 1.1; Mục 2.4.2; Mục 3.5.1; Mục 3.5.3).",
    2: "Khái niệm Hệ thống thông tin địa lý (GIS), cấu trúc lưới ô vuông raster – đối tượng vector, đồng bộ phép chiếu phẳng UTM (EPSG:32649), chuẩn Cơ sở dữ liệu địa lý OGC GeoPackage (.gpkg), chỉ mục R-tree, quan hệ liên bảng, SQL Views và siêu dữ liệu ISO 19115 trong QGIS 3.44 (Mục 1.2.2; Mục 2.2; Mục 2.2.1; Mục 2.2.3; Mục 3.6; Mục 3.6.1).",
    3: "Hệ phương trình nước nông hai chiều Saint-Venant (bảo toàn khối lượng, bảo toàn động lượng), định luật ma sát đáy Manning–Strickler và cơ sở dòng chảy đều Manning (Mở đầu; Mục 1.3.1; Mục 1.4.1; Mục 2.2.2; Mục 2.3.1; Mục 3.3.2).",
    4: "Kiến trúc mô hình thủy động lực hai chiều BG_Flood chạy song song trên GPU, lưới chia khối 16 × 16 kèm viền đệm halo (18 × 18), điều kiện ổn định CFL, điều kiện biên, khởi tạo mặt nước, tham số thấm IL/CL và cơ chế đặt nguồn xả lũ dạng hộp diện tích (Mục 1.1.2; Mục 1.2.2; Mục 1.3.1; Mục 1.3.2; Hình 1.3; Mục 2.2.1; Mục 2.2.2; Mục 2.3.2; Mục 2.4.1; Mục 3.3.1; Bảng 3.4).",
    5: "Cơ sở dữ liệu mạng lưới đoạn sông mở HydroRIVERS và thuộc tính lưu lượng trung bình nhiều năm dùng định vị tim sông, chọn 41 đoạn sông lớn phạm vi B1 và ước tính độ sâu lòng dẫn tại Phú Yên (Mở đầu; Mục 1.4.1; Mục 2.1; Mục 2.3.1; Bảng 3.1; Mục 3.2.1; Mục 3.3.1; Bảng 3.5; Mục 3.3.2).",
    6: "Vai trò của Copernicus DEM trong mô phỏng ngập lụt tại Việt Nam, sai số dương mái công trình đô thị, sai số ảnh vệ tinh SAR dưới thảm thực vật và đánh giá bằng chỉ số CSI (Mục 1.1.2; Mục 1.2.3; Mục 1.4.2; Mục 2.3.1; Mục 2.4.2; Mục 3.5.1; Mục 3.5.2; Mục 3.5.3).",
    7: "Hạn chế thiếu địa hình đáy sông dưới mặt nước của DEM bề mặt vệ tinh và cơ sở ước tính độ sâu lòng dẫn bằng phương trình Manning, quan hệ hình học thủy lực dạng lũy thừa (Mở đầu; Mục 1.1.2; Mục 1.2.3; Mục 1.4.1; Mục 2.3).",
    8: "Cơ sở đặt ranh giới biên đầu vào từ sau hồ Sông Ba Hạ và hồ Sông Hinh, hệ thống trạm đo Sơn Hòa – Củng Sơn – Phú Lâm hạ lưu sông Ba (trận lũ tháng 11/2021), đối chiếu pha lũ ngày 30/11/2021 và kiểm chứng cao độ mặt nước trên 20 điểm vết lũ thực đo cho cả BASE và CENTRAL (Mở đầu; Mục 1.1.1; Mục 1.1.2; Mục 1.1.3; Mục 2.1; Mục 2.4.2; Mục 3.1; Bảng 3.1; Mục 3.2.3; Hình 3.8; Mục 3.2.4; Mục 3.3.1; Bảng 3.5; Mục 3.5.2; Bảng 3.14/3.17; Hình 3.15/3.18; Mục 3.5.3; Kết luận).",
    9: "Số liệu thiệt hại thực tế đợt lũ 26–30/11/2021 tại Phú Yên, cơ chế ngập hạ lưu sông Bàn Thạch – đồng bằng Tuy Hòa, chứng thực hạn chế bỏ sót khu dân cư/cây cối của ảnh Sentinel-1 và đối sánh trực tiếp diện tích, độ sâu ngập 4 địa phương đồng bằng Tuy Hòa cho cả BASE và CENTRAL (Mở đầu; Mục 1.1.1; Mục 1.1.3; Mục 1.2.1; Mục 2.1; Mục 2.4.2; Mục 3.1; Bảng 3.1; Mục 3.2.3; Hình 3.8; Mục 3.2.4; Mục 3.3.1; Mục 3.5.1; Mục 3.5.2; Bảng 3.14/3.17; Hình 3.15/3.18; Mục 3.5.3; Kết luận).",
    10: "Phương pháp quy đổi lớp phủ bề mặt từ viễn thám sang bản đồ hệ số nhám Manning n cho mô hình ngập hai chiều và ngưỡng phân cấp độ sâu ngập lụt (Mục 1.1.2; Mục 1.1.3; Mục 1.2.2; Mục 2.1; Mục 2.2.2; Mục 2.4.2; Bảng 3.1; Mục 3.2.2).",
    11: "Ứng dụng thực tế ảnh radar Sentinel-1 phân ngưỡng dB (Otsu) tách phạm vi mặt nước ngập tại khu vực Nam Trung Bộ giáp Phú Yên (Mở đầu; Mục 1.1.3; Mục 1.2.1; Mục 1.4.2; Mục 2.2.3).",
    12: "Tổng quan hướng nghiên cứu kết hợp dữ liệu vết lũ lịch sử và DEM trên GIS thành lập bản đồ ngập lụt tại miền Trung Việt Nam (Mục 1.1.3).",
    13: "Tổng quan nghiên cứu giám sát diễn biến diện tích ngập lũ bằng chuỗi ảnh vệ tinh Sentinel-1 tại Việt Nam (Mục 1.1.3).",
    14: "Thông số kỹ thuật chuẩn của vệ tinh radar Sentinel-1 băng tần C (tần số 5,405 GHz, bước sóng ~5,6 cm, dải quét IW 250 km, chu kỳ lặp 6–12 ngày) và cảnh ảnh kiểm chứng sáng 30/11/2021 (Mục 1.1.2; Mục 1.2.1; Mục 2.1; Mục 2.2.3; Mục 2.4.2; Bảng 3.1; Mục 3.2.4; Mục 3.5.1).",
    15: "Bộ dữ liệu lớp phủ bề mặt toàn cầu ESA WorldCover 2021 độ phân giải 10 m dùng biên tập bản đồ nhám Manning n, tham số thấm IL/CL và mặt nạ mặt nước thường xuyên WF trên lưới 30 m (Mục 1.2.2; Mục 2.1; Mục 2.2.2; Bảng 3.1; Mục 3.2.2; Mục 3.3.1).",
    16: "Đặc điểm kỹ thuật của bộ dữ liệu độ cao Copernicus DEM GLO-30 (độ phân giải 30 m, bản chất DSM đo bề mặt trên cùng) dùng làm địa hình nền BASE, xác định cao độ mặt hồ chứa tại các hộp nguồn và đầu vào đào lòng dẫn CENTRAL tại Phú Yên (Mục 1.2.3; Mục 2.1; Bảng 3.1; Mục 3.2.1; Mục 3.3.1).",
    17: "Nguồn dữ liệu tái phân tích khí quyển theo giờ ERA5 của ECMWF cung cấp chuỗi mưa khu vực theo giờ cho trận lũ tháng 11/2021 tại Phú Yên (Mục 2.1; Mục 2.2.3; Bảng 3.1; Mục 3.2.3; Mục 3.3.1; Bảng 3.4).",
    18: "Xuất xứ chính xác của bộ hệ số mặc định c = 0,27 và f = 0,30 trong công thức hàm lũy thừa ước tính độ sâu lòng dẫn d = c · Q^f = 0,27 · Q^0,30 của mô-đun địa hình sông HydroMT (Mục 1.4.1; Mục 2.3.1; Mục 3.3.2).",
    19: "Cơ sở khoa học từ nhóm phát triển ERA5/WFDE5 giải thích sai lệch biên độ mưa tái phân tích lưới thô 0,25° so với trạm đo mặt đất và sự cần thiết hiệu chỉnh tỷ lệ khi mô phỏng thủy văn – ngập lụt (Mục 2.1; Mục 2.2.3; Bảng 3.1; Mục 3.2.3).",
    20: "Số liệu thực đo chính thức tại 10 điểm/trạm đo mưa tỉnh Phú Yên đợt 26–30/11/2021 (dải 200–683 mm; Sơn Hòa – Sông Hinh – Tuy An đạt 250–428 mm) làm căn cứ đối chứng kịch bản mưa ERA5 ×2,0 (344,71 mm/105h) và thiệt hại thực tế (Mở đầu; Mục 2.1; Mục 2.2.3; Bảng 3.1; Mục 3.2.3; Bảng 3.4).",
}
for _k, _u in _UPDATED_THESIS_USAGE.items():
    OPEN_ACCESS_SOURCES[_k]["thesis_usage"] = _u

OPEN_ACCESS_SOURCES[21] = {
    "tag": "DonchytsHAND2016",
    "author": "G. Donchyts, H. Winsemius, J. Schellekens, T. Erickson, H. Gao, H. Savenije, N. van de Giesen (Deltares / GEE Community Catalog)",
    "title": "Global 30m Height Above the Nearest Drainage (HAND) – Awesome GEE Community Catalog",
    "publisher": "Deltares & Awesome GEE Community Catalog (Geophysical Research Abstracts, Vol. 18, EGU2016-17445-3)",
    "year": "2016",
    "url": "https://gee-community-catalog.org/projects/hand/",
    "doc_type": "Danh mục dữ liệu địa hình thủy văn mở toàn cầu 30 m trực tuyến (HTML + GEE Asset)",
    "where_in_link": (
        "• Tiêu đề & Phần mở đầu trang ('Global 30m Height Above the Nearest Drainage'): Giới thiệu bộ dữ liệu toàn cầu độ phân giải 30 m tính độ chênh cao thẳng đứng của từng ô địa hình so với dòng chảy gần nhất trên mạng lưới sông suối (tài sản mở `users/gena/GlobalHAND/30m/hand-1000`).\n"
        "• Mục 'Citation': Trích dẫn công trình gốc của Donchyts, Winsemius, Schellekens và cộng sự (2016), \"Global 30m Height Above the Nearest Drainage (HAND)\", Geophysical Research Abstracts, Vol. 18, EGU2016-17445-3.\n"
        "• Mục 'Resolutions': Giải thích độ phân giải ô lưới 30 m và ngưỡng số ô tích lũy dòng chảy khởi đầu sông suối (100 và 1.000 ô)."
    ),
    "thesis_usage": "Khái niệm, nguyên lý tính toán chỉ số Độ cao so với dòng chảy gần nhất (Height Above the Nearest Drainage – HAND) độ phân giải 30 m và vai trò lọc nhiễu bóng sườn núi radar khi chiết tách mặt nạ ngập Sentinel-1 SAR (Mục 1.2.1; Mục 2.1; Mục 2.2.1; Mục 2.2.3; Mục 2.4.2; Bảng 3.1; Mục 3.2.1; Mục 3.2.4; Mục 3.5.1).",
}

OPEN_ACCESS_SOURCES[22] = {
    "tag": "ThuTuongQD878_2018",
    "author": "Thủ tướng Chính phủ",
    "title": "Quyết định số 878/QĐ-TTg ngày 18/07/2018 ban hành Quy trình vận hành liên hồ chứa trên lưu vực sông Ba",
    "publisher": "Cổng Thông tin điện tử Chính phủ, Hà Nội",
    "year": "2018",
    "url": "https://datafiles.chinhphu.vn/cpp/files/vbpq/2018/07/878-qd-ttg.signed.pdf",
    "doc_type": "Văn bản pháp quy PDF ký số chính thức trên Cổng TTĐT Chính phủ (50 trang; kèm trang hồ sơ https://vanban.chinhphu.vn/default.aspx?pageid=27160&docid=194250)",
    "where_in_link": (
        "• Điều 1 Quy trình (trang 1 & trang 3/50): Quy định hệ thống liên hồ chứa trên lưu vực sông Ba, xác định hồ Sông Ba Hạ (trên dòng chính sông Ba) và hồ Sông Hinh (trên nhánh sông Hinh) là hai công trình bậc thang cuối cùng điều tiết dòng chảy lũ trực tiếp xuống hạ du tỉnh Phú Yên.\n"
        "• Điều 2 & Điều 4, Khoản 1–2 (trang 4/50, Bảng thông số kỹ thuật hồ chứa): Quy định mùa lũ từ ngày 01/9 đến 15/12; hồ Sông Ba Hạ có MNDBT = 105,00 m, MNC = 101,00 m, dung tích toàn bộ W_tb = 349,70 triệu m³ (khớp cao độ mặt nước DEM 102,00 m tại Hộp nguồn 1); hồ Sông Hinh có MNDBT = 209,00 m, MNC = 196,00 m, W_tb = 357,00 triệu m³ (khớp cao độ mặt hồ DEM 208,00 m tại Hộp nguồn 2).\n"
        "• Điều 7 & Điều 9 (trang 8, 10/50): Quy định vận hành giảm lũ cho hạ du theo mực nước tại trạm thủy văn Củng Sơn và trạm thủy văn Phú Lâm."
    ),
    "thesis_usage": "Cơ sở pháp lý – công trình chọn ranh giới miền tính 63 × 63 km từ tuyến hai bậc thang thủy điện cuối (Sông Ba Hạ, Sông Hinh) và đối chứng cao độ mực nước vận hành hồ chứa tại Hộp nguồn (1) và Hộp nguồn (2) (Mục 3.1; Bảng 3.1; Mục 3.2.3; Mục 3.3.1; Bảng 3.5).",
}

OPEN_ACCESS_SOURCES[23] = {
    "tag": "BCDQGPCTT2022",
    "author": "Ban Chỉ đạo Quốc gia về Phòng, chống thiên tai",
    "title": "Đặc điểm Thiên tai Việt Nam năm 2021",
    "publisher": "Tổng cục Phòng, chống thiên tai – Bộ Nông nghiệp và Phát triển nông thôn, Hà Nội",
    "year": "2022",
    "url": "https://chinhsach.dmptc.gov.vn/Uploads/Thu%20vien%20tai%20lieu/Tai%20lieu%20truyen%20thong/Thien%20tai%20Viet%20Nam%202021%20fix%203.pdf",
    "doc_type": "Ấn phẩm tổng kết thiên tai quốc gia PDF nguồn mở chính thức (260 trang)",
    "where_in_link": (
        "• Phần IV 'Mưa lũ khu vực miền Trung và Tây Nguyên từ ngày 26–30/11/2021', Mục I & Mục II.2.2 (trang 149–150/260): Xác nhận tổng mưa phổ biến 300–500 mm (có nơi trên 600 mm); tại Phú Yên, đỉnh lũ trên sông Ba tại trạm Phú Lâm đạt 4,63 m (trên BĐ3 là 0,93 m, tương đương lũ lớn năm 2009), gây ngập sâu diện rộng vùng hạ du.\n"
        "• Mục 5.4.3 'Vận hành liên hồ chứa' & Mục VI 'Nhận xét' (trang 156–157/260): Ghi nhận các hồ chứa trên lưu vực sông Ba đã đầy nước sau 5 đợt mưa lũ liên tiếp và xác nhận trực tiếp tại trang 157: \"Nhà máy thuỷ điện sông Ba Hạ xả lũ 9.400 m³/s chiều ngày 30/11/2021\", làm mực nước sông Ba tại Phú Lâm tăng vọt 3,2 m trong 18 giờ."
    ),
    "thesis_usage": "Số liệu chính thức cấp quốc gia về nền đất bão hòa sau 5 đợt mưa lũ liên tiếp, vận hành xả lũ của Thủy điện Sông Ba Hạ (tới 9.400 m³/s chiều 30/11/2021) và đỉnh lũ trạm Phú Lâm (4,63 m, vượt BĐ3 0,93 m) làm căn cứ đặt Hộp nguồn (1) và giải thích pha lũ lên dựng đứng giai đoạn 96–105 giờ (Mục 3.1; Bảng 3.1; Mục 3.2.2; Mục 3.2.3; Mục 3.3.1; Bảng 3.4; Bảng 3.5; Mục 3.5.2; Mục 3.5.3).",
}

OPEN_ACCESS_SOURCES[24] = {
    "tag": "NguyenBachTung2021",
    "source_type": "JournalArticle",
    "authors_person": [
        ("Nguyễn Bách Tùng", ""),
        ("Đặng Đình Đức", ""),
        ("Trần Ngọc Anh", ""),
        ("Trần Thanh Tùng", ""),
    ],
    "author": "Nguyễn Bách Tùng, Đặng Đình Đức, Trần Ngọc Anh, Trần Thanh Tùng",
    "title": "Mô phỏng ngập lụt khu vực sông Kỳ Lộ, tỉnh Phú Yên dưới tác động của biến đổi khí hậu và nước biển dâng",
    "journal_name": "Tạp chí Khoa học ĐHQGHN: Các Khoa học Trái đất và Môi trường",
    "volume": "37",
    "issue": "4",
    "pages": "80-89",
    "doi": "10.25073/2588-1094/vnuees.4695",
    "publisher": "Tạp chí Khoa học ĐHQGHN: Các Khoa học Trái đất và Môi trường, tập 37, số 4, tr. 80–89, DOI: 10.25073/2588-1094/vnuees.4695",
    "year": "2021",
    "url": "https://js.vnu.edu.vn/EES/article/view/4695",
    "doc_type": "Bài báo khoa học PDF Open Access trên Tạp chí Khoa học ĐHQGHN (10 trang; tải PDF trực tiếp tại https://js.vnu.edu.vn/EES/article/download/4695/4078)",
    "where_in_link": (
        "• Trang 2–3/10 (tr. 81–82 tạp chí, Hình 1 'Bản đồ lưu vực sông Kỳ Lộ'): Xác định ranh giới địa lý và đặc điểm mạng lưới sông Kỳ Lộ ở phía Bắc tỉnh Phú Yên.\n"
        "• Trang 4–5/10 (tr. 83–84 tạp chí, Bảng 1 'Thông tin về các mặt cắt sử dụng trong mô hình MIKE 11' & Mục 3.2, 4.1): Xác định tuyến dòng chính sông Kỳ Lộ từ cửa ngõ thượng nguồn Phú Giang chảy qua trạm thủy văn Hà Bằng, đập Tam Giang thoát ra cửa Tiên Châu, đồng thời chỉ rõ nhánh phân lưu sông Cái (Ngân Sơn, qua đập Hà Yến) đổ vào Đầm Ô Loan rồi thoát ra cửa Ô Loan."
    ),
    "thesis_usage": "Cơ sở thủy văn – công trình đặt Hộp nguồn (3) tại cửa ngõ Phú Giang trên dòng chính sông Kỳ Lộ và đặt Hộp nguồn (4) bổ sung dòng nhập lưu khu giữa Bắc Tuy An – Đồng Xuân trước nút phân lưu Ngân Sơn – đập Tam Giang – Đầm Ô Loan; giải thích mức độ ngập sâu tại thung lũng sông Kỳ Lộ – huyện Đồng Xuân (Mục 3.1; Bảng 3.1; Mục 3.2.3; Mục 3.3.1; Bảng 3.5; Mục 3.4.4 bản có ảnh hưởng).",
}
