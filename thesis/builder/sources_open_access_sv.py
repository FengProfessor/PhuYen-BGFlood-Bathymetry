# -*- coding: utf-8 -*-
"""
Danh mục 20 nguồn tham khảo MỞ MIỄN PHÍ 100% (Open Access, HTTP 200 đã kiểm chứng thực tế),
kèm siêu dữ liệu chuẩn Word Bibliography (customXml/item1.xml IEEE) và tọa độ Trang / Dòng đối chứng từng nguồn.
"""

OPEN_ACCESS_SOURCES = {
    1: {
        "tag": "EO4GEO2021",
        "author": "EO4GEO & Friedrich-Schiller-Universität Jena",
        "title": "SAR Data for Flood Mapping: Radar Backscatter, Specular Reflection and Thresholding",
        "publisher": "EO4GEO Open-Access Remote Sensing Lecture Series",
        "year": "2021",
        "url": "https://eo4geocourses.github.io/FSU-Jena_SAR-Data-for-Flood-Mapping/",
        "doc_type": "Bài giảng mở trực tuyến (HTML)",
        "where_in_link": (
            "• Mục 'Why SAR for Flood Mapping?' – Dòng mã HTML 168: \"All weather capability - penetrates clouds\" (khả năng xuyên mây mọi thời tiết).\n"
            "• Mục 'SAR backscatter' – Dòng mã HTML 311: \"stretched into the decibel values (dB). Low values represent flat water surfaces\".\n"
            "• Mục 'Surface roughness' – Dòng mã HTML 414–420: Hình gốc của Hình 1.1a (`https://eo4geocourses.github.io/FSU-Jena_SAR-Data-for-Flood-Mapping/resources/SAR_Flood_Mapping/SurfaceRoughness.jpg`, biên soạn từ Humboldt State University GSP 216) và nội dung \"Rough surfaces show diffuse scattering... Smooth surfaces show specular reflection... Corner reflections happen... in urban areas, or at tree trunks in flooded vegetation areas.\"\n"
            "• Mục 'SAR backscatter from flooded land' – Dòng mã HTML 457–463: Hình gốc của Hình 1.1b (`https://eo4geocourses.github.io/FSU-Jena_SAR-Data-for-Flood-Mapping/resources/SAR_Flood_Mapping/FloodedSoil.png`, biên soạn theo Bourgeau-Chavez et al., 2009) minh họa sự thay đổi tín hiệu phản xạ ngược A (đất khô) → B (đất ẩm) → C (mặt đất ngập nước)."
        ),
        "thesis_usage": "Cơ sở viễn thám chủ động radar SAR, cơ chế phản xạ gương làm mặt nước tối màu (dB thấp), nhiễu phản xạ góc đôi từ nhà cửa/thân cây và nguồn hình minh họa Hình 1.1a, 1.1b (Mở đầu; mục 1.1.2; 1.2.1; Hình 1.1).",
    },
    2: {
        "tag": "QGIS2024",
        "author": "QGIS Project – Open Source Geospatial Foundation (OSGeo)",
        "title": "A Gentle Introduction to GIS: Raster Data, Vector Data and Spatial Analysis",
        "publisher": "QGIS 3.34 Official Open Documentation",
        "year": "2024",
        "url": "https://docs.qgis.org/3.34/en/docs/gentle_gis_introduction/raster_data.html",
        "doc_type": "Giáo trình GIS mã nguồn mở trực tuyến (HTML)",
        "where_in_link": (
            "• Mục '6.1. Raster data in detail' – Đoạn đầu (Dòng mã HTML 191–194): \"Raster data is used in a GIS application when we want to display information that is continuous across an area... matrix of pixels (also called cells), each containing a value that represents the conditions for the area covered by that cell\" (ma trận các ô vuông pixel/cell biểu diễn bề mặt liên tục như độ cao địa hình).\n"
            "• Bảng tổng kết cuối bài – Dòng mã HTML 434: \"Raster data are a grid of regularly sized pixels.\""
        ),
        "thesis_usage": "Khái niệm Hệ thống thông tin địa lý (GIS), cấu trúc lưới ô vuông raster (pixel/cell) và phân biệt với đối tượng hình học vector, biểu diễn bề mặt độ cao liên tục (mục 1.2.2; 1.2.3).",
    },
    3: {
        "tag": "Delestre2013",
        "source_type": "JournalArticle",
        "authors_person": [("Delestre", "O."), ("Lucas", "C."), ("Ksinant", "P.-A."), ("Darboux", "F."), ("Laguerre", "C."), ("Vo", "T.-N.-T."), ("James", "F."), ("Cordier", "S.")],
        "author": "O. Delestre, C. Lucas, P.-A. Ksinant, F. Darboux, C. Laguerre, T.-N.-T. Vo, F. James, S. Cordier",
        "title": "SWASHES: A compilation of shallow water analytic solutions for hydraulic and environmental studies",
        "journal_name": "International Journal for Numerical Methods in Fluids",
        "volume": "72",
        "issue": "3",
        "pages": "269-300",
        "doi": "10.1002/fld.3741",
        "publisher": "International Journal for Numerical Methods in Fluids, 72(3), 269–300 (Bản mở arXiv:1110.0288)",
        "year": "2013",
        "url": "https://arxiv.org/pdf/1110.0288",
        "doc_type": "Bài báo PDF nguồn mở miễn phí (40 trang)",
        "where_in_link": (
            "• Trang 3/40, dòng 12–26 (Mục 2 'Equations'): Trình bày hệ phương trình nước nông Saint-Venant bảo toàn khối lượng và động lượng kèm số hạng mưa, thấm và độ dốc đáy.\n"
            "• Trang 4/40, dòng 15–22: Trình bày định luật ma sát đáy Manning–Strickler (\"family of Manning-Strickler's friction laws\") với hệ số nhám Manning n.\n"
            "• Trang 7/40, dòng 18 (Bảng 1, mục 3.1.1): Bài toán kiểm tra chuẩn hồ nước đứng yên trên đáy gồ ghề (\"Lake at rest with immersed bump\")."
        ),
        "thesis_usage": "Hệ phương trình nước nông hai chiều (bảo toàn khối lượng, động lượng), công thức ma sát nhám Manning và nguyên lý bài toán kiểm thử hồ nước tĩnh (Mở đầu; mục 1.1.1; 1.3.1; 1.4.1; 2.2.3; 3.3.1).",
    },
    4: {
        "tag": "Bosserelle2020",
        "author": "C. Bosserelle, E. M. Lane, A. Harang (NIWA)",
        "title": "BG-Flood: A GPU adaptive, open-source, general inundation hazard model (Official GitHub Repository & Technical Wiki Manual)",
        "publisher": "Proc. Australasian Coasts & Ports 2021, tr. 152–158 & NIWA Open-Source GitHub Wiki Manual",
        "year": "2022",
        "url": "https://github.com/CyprienBosserelle/BG_Flood",
        "doc_type": "Kho mã nguồn mở & tài liệu kỹ thuật trực tuyến (HTML)",
        "where_in_link": (
            "• Phần mô tả & README.md đầu trang (Dòng mã HTML 113 & phần Description): \"Numerical model for simulating shallow water hydrodynamics on the GPU... The model was designed with the goal of simulating inundation (River, Storm surge or tsunami). The model uses a Block Uniform Quadtree approach that runs on the GPU\".\n"
            "• Thư mục mã nguồn `src/` trên trang chính: Tổ chức lưới theo khối (Blocks 16×16), đồng bộ viền halo, điều kiện CFL, tham số `zsinit`, `minmask` và tệp kiểm thử `Testing.cu`."
        ),
        "thesis_usage": "Kiến trúc mô hình thủy động lực hai chiều BG_Flood chạy song song trên GPU, lưới chia khối 16×16 kèm lớp viền đệm halo, điều kiện ổn định CFL, khởi tạo mặt nước zsinit và hệ bài toán kiểm thử (mục 1.1.2; 1.3.1–1.3.3; 2.2.1; 2.2.3; 3.3.1).",
    },
    5: {
        "tag": "Linke2019",
        "source_type": "JournalArticle",
        "authors_person": [
            ("Linke", "S."),
            ("Lehner", "B."),
            ("Ouellet Dallaire", "C."),
            ("Ariwi", "J."),
            ("Grill", "G."),
            ("Anand", "M."),
            ("Beames", "P."),
            ("Burchard-Levine", "V."),
            ("Maxwell", "S."),
            ("Moidu", "H."),
            ("Tan", "F. F."),
            ("Thieme", "M."),
        ],
        "author": "S. Linke, B. Lehner, C. Ouellet Dallaire và cộng sự",
        "title": "Global hydro-environmental sub-basin and river reach characteristics at high spatial resolution",
        "journal_name": "Scientific Data",
        "volume": "6",
        "issue": "1",
        "pages": "283",
        "doi": "10.1038/s41597-019-0300-6",
        "publisher": "Scientific Data (Nature Open Access), 6, 283, DOI: 10.1038/s41597-019-0300-6",
        "year": "2019",
        "url": "https://www.nature.com/articles/s41597-019-0300-6.pdf",
        "doc_type": "Bài báo PDF Open Access trên Nature (15 trang)",
        "where_in_link": (
            "• Trang 1/15, dòng 4–6 (Tiêu đề & Tóm tắt): \"Global hydro-environmental sub-basin and river reach characteristics at high spatial resolution\".\n"
            "• Trang 2/15, dòng 42–46 (Mục Background & Summary): Giới thiệu trực tiếp mạng lưới đoạn sông \"HydroRIVERS, consisting of a single layer\" trích xuất từ HydroSHEDS.\n"
            "• Trang 2/15, dòng 60–63 & Bảng thuộc tính thủy văn: Cung cấp lưu lượng dòng chảy trung bình năm dài hạn (\"natural annual runoff and discharge\" – trường DIS_AV_CMS / Qmean) cho từng đoạn sông."
        ),
        "thesis_usage": "Cơ sở dữ liệu mạng lưới đoạn sông mở HydroRIVERS và thuộc tính lưu lượng trung bình nhiều năm Qmean dùng cho 41 đoạn sông phạm vi B1 tại Phú Yên (Mở đầu; mục 1.4.1; 2.3.1; Bảng 5).",
    },
    6: {
        "tag": "Hawker2024",
        "source_type": "JournalArticle",
        "authors_person": [
            ("Hawker", "L."),
            ("Neal", "J."),
            ("Savage", "J."),
            ("Kirkpatrick", "T."),
            ("Lord", "R."),
            ("Zylberberg", "Y."),
            ("Groeger", "A."),
            ("Thuy", "T. D."),
            ("Fox", "S."),
            ("Agyemang", "F."),
            ("Nam", "P. K."),
        ],
        "author": "L. Hawker, J. Neal, J. Savage và cộng sự",
        "title": "Assessing LISFLOOD-FP with the next-generation digital elevation model FABDEM using household survey and remote sensing data in the Central Highlands of Vietnam",
        "journal_name": "Natural Hazards and Earth System Sciences",
        "volume": "24",
        "issue": "2",
        "pages": "539-566",
        "doi": "10.5194/nhess-24-539-2024",
        "publisher": "Natural Hazards and Earth System Sciences (Copernicus Open Access), 24, 539–566, DOI: 10.5194/nhess-24-539-2024",
        "year": "2024",
        "url": "https://nhess.copernicus.org/articles/24/539/2024/nhess-24-539-2024.pdf",
        "doc_type": "Bài báo PDF Gold Open Access (28 trang)",
        "where_in_link": (
            "• Trang 1/28, dòng 5–7: Đánh giá mô hình ngập 2D kết hợp DEM thế hệ mới (phát triển từ Copernicus DEM) và dữ liệu viễn thám ngay tại Việt Nam.\n"
            "• Trang 2/28, dòng 45–65: Phân tích ưu điểm của Copernicus DEM (từ TanDEM-X) so với các DEM vệ tinh cũ (SRTM, MERIT) và sai số do cây cối, công trình.\n"
            "• Trang 4/28, dòng 101–108 & Trang 8/28, dòng 16–25: Đối chiếu với ảnh vệ tinh radar Sentinel-1 bằng bảng tiếp liên (TP, FP, FN) và chỉ số Critical Success Index (CSI), lưu ý hạn chế của ảnh SAR ở vùng có thực vật che phủ."
        ),
        "thesis_usage": "Vai trò của Copernicus DEM trong mô phỏng ngập tại Việt Nam, hạn chế của ảnh vệ tinh SAR và cách đánh giá bằng chỉ số CSI (mục 1.1.2; 1.2.1; 1.2.3; 1.4.2).",
    },
    7: {
        "tag": "Nguyen2026",
        "source_type": "JournalArticle",
        "authors_person": [("Nguyen", "M."), ("Wilson", "M. D."), ("Lane", "E. M."), ("Brasington", "J."), ("Pearson", "R. A.")],
        "author": "M. Nguyen, M. D. Wilson, E. M. Lane, J. Brasington, R. A. Pearson",
        "title": "Quantifying uncertainty in flood predictions due to river bathymetry estimation",
        "journal_name": "Hydrology and Earth System Sciences",
        "volume": "30",
        "issue": "1",
        "pages": "183-203",
        "doi": "10.5194/hess-30-183-2026",
        "publisher": "Hydrology and Earth System Sciences (Copernicus Open Access), 30, 183–203, DOI: 10.5194/hess-30-183-2026",
        "year": "2026",
        "url": "https://hess.copernicus.org/articles/30/183/2026/hess-30-183-2026.pdf",
        "doc_type": "Bài báo PDF Gold Open Access (21 trang)",
        "where_in_link": (
            "• Trang 1/21, dòng 18–36 (Abstract): Chỉ rõ dữ liệu độ cao thu từ trên cao chỉ chứa cao độ mặt nước mà thiếu đáy sông ngầm; khảo sát ước tính độ sâu lòng dẫn từ bề rộng, độ dốc và lưu lượng trong mô hình ngập 2D.\n"
            "• Trang 2/21, dòng 1–25 (Introduction): Giải thích cơ chế thiếu lòng dẫn làm thay đổi thời điểm và vị trí nước tràn khỏi lòng sông ra bãi bồi.\n"
            "• Trang 3–4/21 (Mục 2.2): Trình bày phương pháp ước tính độ sâu sông bằng công thức dòng chảy đều Manning và quan hệ hình học thủy lực thực nghiệm."
        ),
        "thesis_usage": "Hạn chế thiếu địa hình đáy sông dưới mặt nước của DEM bề mặt và cơ sở ước tính độ sâu lòng dẫn bằng công thức Manning, quan hệ hình học thủy lực (Mở đầu; mục 1.1.2; 1.2.3; 1.4.1).",
    },
    8: {
        "tag": "LuongHuuDung2024",
        "source_type": "JournalArticle",
        "authors_person": [("Lương Hữu Dũng", ""), ("Lê Quốc Huy", ""), ("Phan Văn Thành", ""), ("Văn Thị Hằng", ""), ("Trần Thanh Thủy", ""), ("Nguyễn Văn Đại", "")],
        "author": "Lương Hữu Dũng, Lê Quốc Huy, Phan Văn Thành, Văn Thị Hằng, Trần Thanh Thủy, Nguyễn Văn Đại",
        "title": "Ứng dụng mô hình HEC-RAS mô phỏng ngập lụt cho hạ lưu sông Ba",
        "journal_name": "Tạp chí Khoa học Biến đổi khí hậu",
        "issue": "30",
        "pages": "65-76",
        "doi": "10.55659/2525-2496/30.99719",
        "publisher": "Tạp chí Khoa học Biến đổi khí hậu, số 30, tr. 65–76, DOI: 10.55659/2525-2496/30.99719",
        "year": "2024",
        "url": "https://jccs.vn/index.php/imhems/article/view/34/21",
        "doc_type": "Bài báo tiếng Việt xem PDF trực tuyến miễn phí (12 trang)",
        "where_in_link": (
            "• Trang 1/12 (tr. 65 tạp chí), dòng 4–22 (Tóm tắt): Thiết lập mô hình thủy lực cho hạ lưu sông Ba (hiệu chỉnh/kiểm định trận lũ lớn năm 2009, 2016, 2021 tại trạm Phú Lâm); chỉ rõ ngập lụt diện rộng tại Đông Hòa, Phú Hòa, Tây Hòa và TP. Tuy Hòa.\n"
            "• Trang 4/12 (tr. 68), mục 2.3 'Dữ liệu đầu vào cho mô hình': Chỉ rõ mạng trạm đo mưa khí tượng quốc gia trong Phú Yên chỉ có trạm Sơn Hòa (cùng trạm đo lưu lượng Củng Sơn, trạm đo mực nước Phú Lâm), còn mưa lưới 1 × 1 km là sản phẩm đồng hóa nội bộ WRFDA từ trạm tự động và radar của Trung tâm Dự báo KTTV Quốc gia; cùng dữ liệu 59 mặt cắt lòng sông.\n"
            "• Trang 7/12 (tr. 71), Hình 8 & Hình 10: Đồ thị lưu lượng thực đo tại trạm Củng Sơn và mực nước thực đo tại trạm Phú Lâm trận lũ cuối tháng 11/2021 (duy trì mức vừa ngày 27–29/11 rồi tăng dựng đứng đạt đỉnh trong ngày 30/11/2021).\n"
            "• Trang 8/12 (tr. 72), Bảng 1 'Kết quả kiểm định vết lũ năm 2021': Công bố 20 tọa độ điểm điều tra vết lũ thực đo đợt tháng 11/2021 dọc hạ lưu sông Ba (cao độ Z_thực đo hạ dần từ 17,62 m ở thượng lưu về 4,08–5,77 m gần cửa biển Tuy Hòa)."
        ),
        "thesis_usage": "Đặc điểm lũ lụt và hệ thống trạm đo Sơn Hòa – Củng Sơn – Phú Lâm hạ lưu sông Ba (trận lũ 11/2021), đối chiếu pha lũ ngày 30/11/2021 và xu thế độ dốc mặt nước trên 20 vị trí vết lũ thực đo (Mở đầu; mục 1.1.1; 1.1.3; 2.2.2; 2.4.1–2.4.2; 3.1; Bảng 3.1; 3.2.2; 3.5.3; 3.6; Kết luận).",
    },
    9: {
        "tag": "LeDucHanh2022",
        "source_type": "JournalArticle",
        "authors_person": [("Lê Đức Hạnh", ""), ("Hoàng Thanh Sơn", ""), ("Tống Phúc Tuấn", ""), ("Bùi Anh Tuấn", ""), ("Vũ Hải Đăng", ""), ("Nguyễn Thị Hải Yến", ""), ("Trịnh Việt Nga", "")],
        "author": "Lê Đức Hạnh, Hoàng Thanh Sơn, Tống Phúc Tuấn, Bùi Anh Tuấn, Vũ Hải Đăng, Nguyễn Thị Hải Yến, Trịnh Việt Nga",
        "title": "Ứng dụng công nghệ viễn thám, RTK, GIS thành lập bản đồ ngập lũ đồng bằng Tuy Hòa – tỉnh Phú Yên",
        "journal_name": "Tạp chí Khí tượng Thủy văn",
        "issue": "740",
        "pages": "36-45",
        "doi": "10.36335/VNJHM.2022(740).36-45",
        "publisher": "Tạp chí Khí tượng Thủy văn, số 740, tr. 36–45, DOI: 10.36335/VNJHM.2022(740).36-45",
        "year": "2022",
        "url": "http://tapchikttv.vn/article/3254",
        "doc_type": "Bài báo tiếng Việt tải PDF miễn phí trên Tạp chí KTTV (10 trang)",
        "where_in_link": (
            "• Trang 1/10 (tr. 36 tạp chí), dòng 6–20 (Tóm tắt): Thành lập bản đồ ngập lũ đợt 26–30/11/2021 tại đồng bằng Tuy Hòa – Phú Yên bằng ảnh Sentinel-1, đo GPS/RTK 109 điểm vết lũ và GIS trên nền địa hình 1:10.000.\n"
            "• Trang 2/10 (tr. 37), dòng 97–103: Số liệu thiệt hại thực tế đợt lũ cuối tháng 11/2021 tại Phú Yên (mưa lớn nhất 671,8 mm, lũ vượt BĐ3 là 0,9 m; 17.800 nhà ngập < 1 m, 45 nhà ngập > 1 m, 1.800 ha lúa và hoa màu thiệt hại nặng, 18.600 m kênh mương hư hỏng).\n"
            "• Trang 5/10 (tr. 40), dòng 194–201: Đối chiếu ảnh Sentinel-1 ngày 29/11/2021 với khảo sát thực địa xác nhận tại khu dân cư (mái nhà cao hơn mặt nước) và nơi cây cối cao trên mặt nước, ảnh radar xác định nhầm là không ngập.\n"
            "• Trang 7/10 (tr. 42), Bảng 1 & dòng 226–299: Thống kê diện tích ngập 4 địa phương đồng bằng Tuy Hòa đợt 26–30/11/2021 gồm H. Tây Hòa 12.704,4 ha (127,04 km²), TX. Đông Hòa 8.937,9 ha (89,38 km²), H. Phú Hòa 6.671,6 ha (66,72 km²), TP. Tuy Hòa 2.708,0 ha (27,08 km²), tổng 310,22 km²; độ sâu phổ biến 1–3 m, sâu 4–6 m tại vùng trũng Tây Hòa – Đông Hòa."
        ),
        "thesis_usage": "Số liệu thiệt hại thực tế đợt lũ 26–30/11/2021 tại Phú Yên, chứng thực hạn chế bỏ sót khu dân cư/cây cối của ảnh Sentinel-1 và đối sánh trực tiếp diện tích, độ sâu ngập 4 huyện/thị/thành đồng bằng Tuy Hòa (Mở đầu; mục 1.1.1; 1.1.3; 2.4.2; 3.1; Bảng 5; 3.4.4; 3.5.2; 3.5.3; 3.6; Kết luận).",
    },
    10: {
        "tag": "NguyenThiMinhTam2023",
        "source_type": "JournalArticle",
        "authors_person": [("Nguyễn Thị Minh Tâm", ""), ("Trịnh Đình Lai", ""), ("Trịnh Công Tý", ""), ("Đỗ Anh Đức", "")],
        "author": "Nguyễn Thị Minh Tâm, Trịnh Đình Lai, Trịnh Công Tý, Đỗ Anh Đức",
        "title": "Ứng dụng mô hình MIKE FLOOD xây dựng bản đồ ngập lụt có xét sự thay đổi của thảm phủ, lưu vực sông Nhật Lệ",
        "journal_name": "Tạp chí Khoa học Công nghệ Xây dựng",
        "volume": "17",
        "issue": "3V",
        "pages": "138-151",
        "doi": "10.31814/stce.huce2023-17(3V)-11",
        "publisher": "Tạp chí Khoa học Công nghệ Xây dựng (ĐHXDHN), 17(3V), tr. 138–151, DOI: 10.31814/stce.huce2023-17(3V)-11",
        "year": "2023",
        "url": "https://stce.huce.edu.vn/index.php/vn/article/view/2697/1384",
        "doc_type": "Bài báo tiếng Việt xem PDF trực tuyến miễn phí (14 trang)",
        "where_in_link": (
            "• Trang 1/14 (tr. 138 tạp chí), dòng 14–22 (Tóm tắt): Kết hợp mô hình thủy lực hai chiều MIKE FLOOD với GIS và ảnh vệ tinh độ phân giải 10 × 10 m để cập nhật lớp thảm phủ mặt đất.\n"
            "• Trang 4–5/14 (tr. 141–142), mục 2.2 & Bảng hệ số nhám: Quy đổi từng loại lớp phủ sử dụng đất (mặt nước, đất canh tác, khu dân cư, rừng) sang hệ số nhám Manning n.\n"
            "• Trang 8–11/14 (tr. 145–148): Thành lập bản đồ ngập lụt phân theo các cấp độ sâu ngập (dưới 0,5 m; 0,5–1,0 m; 1,0–2,0 m; trên 2,0 m...)."
        ),
        "thesis_usage": "Phương pháp quy đổi lớp phủ bề mặt từ viễn thám sang bản đồ hệ số nhám Manning cho mô hình ngập hai chiều và phân cấp mức độ sâu ngập lụt (mục 1.1.3; 1.2.2; 1.3.1; 1.4.2; 2.4.1).",
    },
    11: {
        "tag": "NguyenQuangBinh2018",
        "source_type": "JournalArticle",
        "authors_person": [("Nguyễn Quang Bình", "")],
        "author": "Nguyễn Quang Bình",
        "title": "Xây dựng bản đồ ngập lụt dựa trên ảnh viễn thám Sentinel-1 và mô hình số hóa độ cao SRTM cho tỉnh Bình Định",
        "journal_name": "Tạp chí Khoa học và Công nghệ – Đại học Đà Nẵng",
        "volume": "5",
        "issue": "126, Quyển 1",
        "pages": "1-5",
        "publisher": "Tạp chí Khoa học và Công nghệ – Đại học Đà Nẵng, số 5(126), Quyển 1, tr. 1–5",
        "year": "2018",
        "url": "https://jst-ud.vn/jst-ud/article/view/460/460",
        "doc_type": "Bài báo tiếng Việt xem PDF trực tuyến miễn phí (5 trang)",
        "where_in_link": (
            "• Trang 1/5, dòng 3–25 (Tóm tắt & Đặt vấn đề): Khai thác ảnh radar Sentinel-1 (chụp xuyên mây ngày đêm trong mùa mưa lũ miền Trung) kết hợp DEM cho tỉnh Bình Định (giáp Bắc Phú Yên).\n"
            "• Trang 2/5, dòng 90–115 (Sơ đồ quy trình Hình 1 & mục 2.2): Quy trình hiệu chỉnh quỹ đạo, lọc nhiễu đốm (Speckle filter), hiệu chỉnh địa hình và phân ngưỡng giá trị tán xạ ngược Sigma0 (dB) để tách mặt nước ngập."
        ),
        "thesis_usage": "Ứng dụng thực tế ảnh radar Sentinel-1 phân ngưỡng dB tách phạm vi mặt nước ngập tại khu vực Nam Trung Bộ giáp Phú Yên (Mở đầu; mục 1.1.3; 1.2.1; 1.4.2).",
    },
    12: {
        "tag": "LuuThiDieuChinh2021",
        "source_type": "JournalArticle",
        "authors_person": [("Lưu Thị Diệu Chinh", ""), ("Dương Đình Nam", ""), ("Trịnh Đình Lai", ""), ("Bùi Duy Quỳnh", "")],
        "author": "Lưu Thị Diệu Chinh, Dương Đình Nam, Trịnh Đình Lai, Bùi Duy Quỳnh",
        "title": "Nghiên cứu xây dựng bản đồ hiểm họa lũ lụt sử dụng vết lũ lịch sử và mô hình độ cao số",
        "journal_name": "Tạp chí Khoa học Công nghệ Xây dựng",
        "volume": "15",
        "issue": "3V",
        "pages": "152-164",
        "doi": "10.31814/stce.nuce2021-15(3V)-13",
        "publisher": "Tạp chí Khoa học Công nghệ Xây dựng, 15(3V), tr. 152–164, DOI: 10.31814/stce.nuce2021-15(3V)-13",
        "year": "2021",
        "url": "https://stce.huce.edu.vn/index.php/vn/article/view/1916/1048",
        "doc_type": "Bài báo tiếng Việt xem PDF trực tuyến miễn phí (13 trang)",
        "where_in_link": (
            "• Trang 1/13 (tr. 152 tạp chí), dòng 2–18 (Tóm tắt): Kết hợp dữ liệu điều tra vết lũ lịch sử ngoài thực địa với mô hình độ cao số (DEM) trên nền GIS tại tỉnh Quảng Nam để ước tính diện ngập và chiều sâu ngập."
        ),
        "thesis_usage": "Tổng quan hướng nghiên cứu kết hợp dữ liệu vết lũ lịch sử và DEM trên GIS tại miền Trung Việt Nam (mục 1.1.3).",
    },
    13: {
        "tag": "VoQuocTuan2018",
        "source_type": "JournalArticle",
        "authors_person": [("Võ Quốc Tuấn", ""), ("Đặng Hoàng Khải", ""), ("Huỳnh Thị Kim Nhân", ""), ("Nguyễn Thiên Hoa", "")],
        "author": "Võ Quốc Tuấn, Đặng Hoàng Khải, Huỳnh Thị Kim Nhân, Nguyễn Thiên Hoa",
        "title": "Phát triển thuật toán giám sát lũ lụt vùng Đồng bằng sông Cửu Long dựa vào nền tảng Google Earth Engine",
        "journal_name": "Tạp chí Khoa học Trường Đại học Cần Thơ",
        "volume": "54",
        "issue": "9A",
        "pages": "29-36",
        "doi": "10.22144/ctu.jvn.2018.157",
        "publisher": "Tạp chí Khoa học Trường Đại học Cần Thơ, tập 54(9A), tr. 29–36, DOI: 10.22144/ctu.jvn.2018.157",
        "year": "2018",
        "url": "https://ctujsvn.ctu.edu.vn/index.php/ctujsvn/article/view/3064/755",
        "doc_type": "Bài báo tiếng Việt xem PDF trực tuyến miễn phí (8 trang)",
        "where_in_link": (
            "• Trang 1/8 (tr. 29 tạp chí), dòng 5–24 & Trang 2–3/8 (mục 2.2): Xử lý chuỗi ảnh radar Sentinel-1 (phân cực VV/VH, phân ngưỡng dB) giám sát diễn biến diện tích ngập theo thời gian và đối chiếu xu thế với mực nước trạm."
        ),
        "thesis_usage": "Tổng quan nghiên cứu giám sát diễn biến diện tích ngập lũ bằng chuỗi ảnh vệ tinh Sentinel-1 tại Việt Nam (mục 1.1.3).",
    },
    14: {
        "tag": "ESASentinel1",
        "author": "European Space Agency (ESA Copernicus)",
        "title": "Sentinel-1 SAR Mission & C-Band Instrument Technical Overview",
        "publisher": "Copernicus SentiWiki Official Documentation",
        "year": "2024",
        "url": "https://sentiwiki.copernicus.eu/web/s1-mission",
        "doc_type": "Tài liệu kỹ thuật mở chính thức của ESA (HTML)",
        "where_in_link": (
            "• Mục 'Mission Overview' (Đoạn đầu, dòng mã HTML 1070): \"constellation of two sun-synchronous polar-orbiting satellites... operating day and night performing C-band synthetic aperture radar imaging, enabling them to acquire imagery regardless of the weather.\"\n"
            "• Mục 'Observation Scenario / IW Mode' (Dòng mã HTML 1251): Chế độ Interferometric Wide swath (dải quét 250 km, chu kỳ lặp 6–12 ngày).\n"
            "• Mục 'C-SAR Instrument' (Dòng mã HTML 1331): Tần số trung tâm \"5.405 GHz (corresponding to a wavelength of ~5.55 cm)\"."
        ),
        "thesis_usage": "Thông số kỹ thuật chuẩn của vệ tinh radar Sentinel-1 băng tần C (tần số 5,405 GHz, bước sóng ~5,6 cm, dải quét IW 250 km, chu kỳ bay 6–12 ngày) (mục 1.1.2; 1.2.1; Bảng 5).",
    },
    15: {
        "tag": "Zanaga2022",
        "author": "D. Zanaga, R. Van De Kerchove và cộng sự (ESA WorldCover Consortium)",
        "title": "ESA WorldCover 10 m 2021 v200 Dataset & Product User Manual",
        "publisher": "Zenodo Open-Access Repository, DOI: 10.5281/zenodo.7254221",
        "year": "2022",
        "url": "https://zenodo.org/records/7254221",
        "doc_type": "Kho dữ liệu & hướng dẫn sử dụng mở trên Zenodo (HTML + PDF miễn phí)",
        "where_in_link": (
            "• Phần 'Description' ngay giữa trang chính (Dòng mã HTML 1355): \"The European Space Agency (ESA) WorldCover 10 m 2021 product provides a global land cover map for 2021 at 10 m resolution based on Sentinel-1 and Sentinel-2 data. The WorldCover product comes with 11 land cover classes\" (mã lớp 10 Rừng cây, 40 Đất canh tác, 50 Đất xây dựng, 80 Mặt nước thường xuyên...)."
        ),
        "thesis_usage": "Bộ dữ liệu lớp phủ bề mặt toàn cầu ESA WorldCover 2021 độ phân giải 10 m dùng để lọc mặt nước thường xuyên (WF > 0,5) và thống kê diện tích đất canh tác, đất dân cư bị ngập (mục 1.2.2; Bảng 5).",
    },
    16: {
        "tag": "CopernicusDEM2022",
        "author": "Copernicus Programme & Open Data Registry",
        "title": "Copernicus Digital Elevation Model (GLO-30) Public Dataset Technical Readme",
        "publisher": "European Space Agency / Sinergise Open Data Documentation",
        "year": "2022",
        "url": "https://copernicus-dem-30m.s3.amazonaws.com/readme.html",
        "doc_type": "Tài liệu mô tả kỹ thuật mở trực tuyến (HTML)",
        "where_in_link": (
            "• Đoạn mở đầu trang (Dòng 1–4 trên màn hình / Dòng mã HTML 25–28): \"The Copernicus DEM is a Digital Surface Model (DSM) which represents the surface of the Earth including buildings, infrastructure and vegetation. We provide two instances of Copernicus DEM named GLO-30 Public and GLO-90... GLO-30 Public provides... 30 meters\" (lưới độ phân giải 1 giây cung ≈ 30 m)."
        ),
        "thesis_usage": "Đặc điểm kỹ thuật của bộ dữ liệu độ cao Copernicus DEM GLO-30 (độ phân giải 30 m, bản chất DSM đo bề mặt trên cùng) dùng làm địa hình nền tại Phú Yên (mục 1.2.3; Bảng 5).",
    },
    17: {
        "tag": "ERA5ECMWF2020",
        "author": "H. Hersbach, B. Bell và cộng sự (ECMWF / Copernicus Climate Change Service)",
        "title": "ERA5 Hourly – ECMWF Atmospheric Reanalysis Dataset Documentation",
        "publisher": "Copernicus C3S / Earth Engine Open Data Catalog (DOI gốc: 10.1002/qj.3803)",
        "year": "2020",
        "url": "https://developers.google.com/earth-engine/datasets/catalog/ECMWF_ERA5_HOURLY",
        "doc_type": "Tài liệu danh mục dữ liệu mở trực tuyến (HTML)",
        "where_in_link": (
            "• Mục 'Description' đầu trang (Dòng mã HTML 2389 & 8544): \"ERA5 is the fifth generation ECMWF atmospheric reanalysis of the global climate. It is produced by the Copernicus Climate Change Service (C3S) at ECMWF.\"\n"
            "• Bảng 'Bands' (Dòng mã HTML 5044): Trường lượng mưa tích lũy theo giờ `total_precipitation`.\n"
            "• Mục 'Citations' cuối trang (Dòng mã HTML 8380): Trích dẫn gốc Hersbach et al. (2020), Quarterly Journal of the Royal Meteorological Society."
        ),
        "thesis_usage": "Nguồn dữ liệu tái phân tích khí quyển theo giờ ERA5 của ECMWF cung cấp chuỗi mưa trung bình khu vực theo giờ cho trận lũ tháng 11/2021 tại Phú Yên (mục 2.2.2; Bảng 3.1; 3.2.2).",
    },
    18: {
        "tag": "HydroMT2024",
        "author": "Deltares Open-Source Software Team",
        "title": "HydroMT River Bathymetry Process Module (hydromt/model/processes/rivers.py)",
        "publisher": "Deltares Official Open-Source GitHub Repository",
        "year": "2024",
        "url": "https://github.com/Deltares/hydromt/blob/main/hydromt/model/processes/rivers.py",
        "doc_type": "Mã nguồn & tài liệu công thức mở có đánh số dòng trực tiếp trên GitHub",
        "where_in_link": (
            "• Dòng 89–95 (hiển thị số dòng trực tiếp bên lề trái GitHub): Liệt kê 3 phương pháp ước tính độ sâu sông `method : {'powlaw', 'manning', 'gvf'}` và ghi rõ công thức hàm lũy thừa: \"powlaw: power-law hc*Qbf**hp, requires bankfull discharge (Qbf). Optionally, hc (default = 0.27) and hp (default = 0.30)\".\n"
            "• Dòng 141: Hàm thực thi `def rivdph_powlaw(qbankfull, hc=0.27, hp=0.30, min_rivdph=1.0):`."
        ),
        "thesis_usage": "Xuất xứ chính xác của bộ hệ số mặc định c = 0,27 và f = 0,30 trong công thức hàm mũ ước tính độ sâu lòng dẫn d = 0,27 · Q^0,30 (mục 1.4.1; 2.3.1).",
    },
    19: {
        "tag": "CucchiWFDE52020",
        "source_type": "JournalArticle",
        "authors_person": [
            ("Cucchi", "M."),
            ("Weedon", "G. P."),
            ("Amici", "A."),
            ("Bellouin", "N."),
            ("Lange", "S."),
            ("Müller Schmied", "H."),
            ("Hersbach", "H."),
            ("Buontempo", "C."),
        ],
        "author": "M. Cucchi, G. P. Weedon, A. Amici, N. Bellouin, S. Lange, H. Müller Schmied, H. Hersbach, C. Buontempo",
        "title": "WFDE5: bias-adjusted ERA5 reanalysis data for impact studies",
        "journal_name": "Earth System Science Data",
        "volume": "12",
        "issue": "3",
        "pages": "2097-2120",
        "doi": "10.5194/essd-12-2097-2020",
        "publisher": "Earth System Science Data (Copernicus Gold Open Access), 12(3), 2097–2120, DOI: 10.5194/essd-12-2097-2020",
        "year": "2020",
        "url": "https://essd.copernicus.org/articles/12/2097/2020/essd-12-2097-2020.pdf",
        "doc_type": "Bài báo PDF Gold Open Access của ECMWF / Copernicus C3S (24 trang)",
        "where_in_link": (
            "• Trang 2/24 (tr. 2098 tạp chí), dòng 28–36 (Mục 1 'Introduction'): Khẳng định độ phân giải lưới thô và tham số hóa dưới lưới của mô hình tái phân tích gây sai lệch hệ thống so với trạm đo mặt đất (\"the coarse resolutions of models, the assumptions made in sub-grid parameterizations... are known to induce biases with respect to ground-based observations\") và cần phải được hiệu chỉnh biên độ trước khi đưa vào nghiên cứu tác động thực tế (\"essential that such biases are first characterized and then, as much as practically possible, corrected for\").\n"
            "• Trang 2/24, dòng 53–54 & Trang 4/24, Bảng 2: Nêu rõ khoảng cách lưới ngang của ERA5 (~31 km, tương ứng 0,25°) và phương pháp nhân tỷ lệ hiệu chỉnh lượng mưa giờ ERA5 theo số liệu trạm đo mưa mặt đất phục vụ các mô hình thủy văn."
        ),
        "thesis_usage": "Cơ sở khoa học quốc tế từ chính nhóm phát triển ERA5 tại ECMWF / Copernicus C3S giải thích vì sao mưa tái phân tích lưới thô 0,25° bị sai lệch biên độ so với trạm đo mặt đất và cần điều chỉnh tỷ lệ khi chạy mô hình thủy văn – ngập lụt (mục 2.2.2; 3.2.2).",
    },
    20: {
        "tag": "UBNDPhuYenPCTT2021",
        "author": "UBND tỉnh Phú Yên & Ban Chỉ huy PCTT–TKCN tỉnh Phú Yên",
        "title": "Phú Yên khẩn trương khắc phục hậu quả mưa lũ (Báo cáo công tác ứng phó mưa lũ đợt 26–30/11/2021 gửi Văn phòng Chính phủ và Ban Chỉ đạo Quốc gia về Phòng, chống thiên tai)",
        "publisher": "Báo Nông nghiệp và Môi trường (công bố ngày 01/12/2021)",
        "year": "2021",
        "url": "https://nongnghiepmoitruong.vn/phu-yen-khan-truong-khac-phuc-hau-qua-mua-lu-d309394.html",
        "doc_type": "Bản tin chính thống Bộ NN&PTNT dẫn văn bản báo cáo của UBND tỉnh Phú Yên (HTML mở miễn phí)",
        "where_in_link": (
            "• Đầu bài báo (Dòng mã HTML 78 & 1679): Mốc công bố chính thức \"Thứ Tư 01/12/2021, 18:50 (GMT+7)\", dẫn trực tiếp văn bản báo cáo ngày 01/12/2021 của Chủ tịch UBND tỉnh Phú Yên gửi Văn phòng Chính phủ và Ban Chỉ đạo Quốc gia về Phòng, chống thiên tai.\n"
            "• Đoạn 2 thân bài (Dòng mã HTML 1802): Ghi nguyên văn số liệu trạm đo mưa toàn tỉnh: \"từ ngày 26/11 đến ngày 30/11 trên địa bàn toàn tỉnh Phú Yên có mưa to đến rất to, lượng mưa phổ biến từ 200-683mm. Trong đó mưa lớn tập trung vào ngày 30/11, phổ biến ở mức từ 250mm-428mm, nhất là tại các xã Eabar: 428mm; Ealy: 418mm; Sông Hinh: 376mm; EaBa: 370mm; Sơn Xuân: 332mm; Sơn Nguyên: 314mm; An Chấn: 296mm; EaLâm: 289mm; Sơn Hòa: 288mm và An Mỹ: 250mm.\"\n"
            "• Đoạn 4 thân bài (Dòng mã HTML 1802): Thống kê thực tế 17.800 nhà ngập dưới 1 m, 45 nhà ngập trên 1 m, 469 ha lúa vụ mùa và 1.373 ha hoa màu bị thiệt hại, 18.677 m kênh mương hư hỏng."
        ),
        "thesis_usage": "Số liệu thực đo chính thức tại 10 điểm/trạm đo mưa khắp tỉnh Phú Yên (dải 200–683 mm; Sơn Hòa – Sông Hinh – Tuy An đạt 250–428 mm) làm căn cứ thực tiễn đối chứng hệ số kịch bản mưa ERA5 ×2,0 (344,71 mm / 105h; 394,67 mm / 120h) (mục 2.2.2; Bảng 3.1; Bảng 3.2; 3.2.2).",
    },
}
