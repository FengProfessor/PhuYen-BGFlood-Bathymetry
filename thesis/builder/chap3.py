# -*- coding: utf-8 -*-
"""
Chương 3 và Kết luận – Nâng cấp khoa học toàn diện theo chuẩn ĐATN Việt Anh & góp ý ThS. Hoàng Tích Phúc:
- 3.1: Khu vực nghiên cứu gọn súc tích (~420 từ) + Hình 3.1 (01).
- 3.2: Cơ sở dữ liệu (Bảng 3.1 + 3.2.1–3.2.4, ~1.200 từ) + 03, 02, 04, Bảng 3.2 (đã sửa IL/CL), 06, 10, Bảng 3.3, 07, 08.
- 3.3: Thiết lập mô hình BG_Flood và kết quả hiệu chỉnh DEM tại Phú Yên (3.3.1–3.3.2, ~1.480 từ) + Bảng 3.4–3.8, 11, Bảng 3.9.
- 3.4: Kết quả mô phỏng truyền lũ & bản đồ độ sâu ngập (3 tầng: Dẫn -> Đọc quy luật -> Giải thích cơ chế; ~1.950 từ bản phuc / ~2.700 từ bản cuong) + 12, 13 (+ 14, 8huyen, 15 ở bản cuong).
- 3.5: Kiểm chứng đa nguồn (Sentinel-1A SAR trước & sau lọc HAND ≤ 15 m; RTK [9]; 20 vết lũ [8]) + Thảo luận 3 khối & 4 hạn chế gắn 1-1 với 4 Kiến nghị (~1.750 từ) + 16, SAR-HAND, 17.
- Đồng bộ 100% số liệu 9 huyện (Phú Hòa 55,53 km², 4 huyện BASE 275,58 / CENTRAL 270,93 km², giảm 4,65 km²), 24 trích dẫn [1]–[24], 0 từ khóa mã nguồn, 0 cụm HAND sai lệch.
"""
from __future__ import annotations


def build_chap3_and_conclusion(include_exposure: bool) -> dict:
    f_idx = 0
    t_idx = 0

    def nf() -> str:
        nonlocal f_idx
        f_idx += 1
        return f"3.{f_idx}"

    def nt() -> str:
        nonlocal t_idx
        t_idx += 1
        return f"3.{t_idx}"

    # 3.1
    F_STUDY = nf()           # 3.1  (01: Khu vực nghiên cứu Phú Yên)
    # 3.2 & 3.2.1–3.2.4
    T_DATA = nt()            # 3.1
    F_4INP = nf()            # 3.2  (03: DEM, Slope, HAND 30 m, Manning n)
    F_RIVER_NET = nf()       # 3.3  (02: Mạng sông HydroRIVERS, 41 đoạn B1, đập Đồng Cam, 4 cửa xả)
    F_WORLDCOVER = nf()      # 3.4  (04: Lớp phủ bề mặt ESA WorldCover 2021 30 m)
    T_MANNING = nt()         # 3.2
    F_ERA5_GRID = nf()       # 3.5  (06: Lưới trích xuất mưa ERA5 16 nút và 4 cửa xả)
    F_FORCING_DOMAIN = nf()  # 3.6  (10: Miền 63x63, 4 vùng cấp lưu lượng, mưa ERA5)
    T_FORCING = nt()         # 3.3
    F_SAR_DATA = nf()        # 3.7  (07: Mặt nạ ngập gốc Sentinel-1A SAR 30/11/2021)
    F_FIELD_HWM = nf()       # 3.8  (08: 20 vị trí vết lũ sông Ba và vùng đối sánh RTK)
    # 3.3.1 (Cấu hình BG_Flood & 4 hộp nguồn tại Phú Yên)
    T_BGCFG = nt()           # 3.4
    T_RBOX = nt()            # 3.5
    T_SCEN = nt()            # 3.6
    # 3.3.2 (Kết quả đào DEM CENTRAL & tác động thủy lực)
    T_RSCOPE = nt()          # 3.7
    T_VARIANTS = nt()        # 3.8
    F_BEDLOW_DIFF = nf()     # 3.9  (11: Hạ thấp đáy, histogram, Δh, Δη)
    F_DIFF7 = nf()           # 3.10 (Biểu đồ so sánh 7 ngưỡng độ sâu BASE vs CENTRAL)
    # 3.4.1
    F_6STAGE_TS = nf()       # 3.11 (12: 6 mốc lũ 15-102h, chuỗi 35 khung, chênh lệch)
    T_MILE9 = nt()           # 3.9
    # 3.4.2 & 3.4.3
    F_HYDRO_DEPTH = nf()     # 3.12 (13: |U|, q, bản đồ 6 cấp độ sâu Tuy Hòa 102h)
    T_REGIME = nt()          # 3.10
    T_DEPTH6 = nt()          # 3.11

    # 3.4.4 (Tùy chọn cho bản hỏi thầy Cường)
    if include_exposure:
        T_EXP_LULC = nt()     # 3.12
        F_EXP_MAP = nf()      # 3.13 (14: Ngập dân cư và cây trồng Tuy Hòa)
        F_EXP_CHART = nf()    # 3.14 (8huyen: Biểu đồ 8 địa phương)
        T_EXP_DIST = nt()     # 3.13
        F_WARN_MAP = nf()     # 3.15 (15: Phân vùng 4 cấp cảnh báo Tuy Hòa)
        T_WARN_4 = nt()       # 3.14
    else:
        T_EXP_LULC = F_EXP_MAP = F_EXP_CHART = T_EXP_DIST = F_WARN_MAP = T_WARN_4 = ""

    # 3.5
    F_SAR = nf()             # 3.13 (phuc) / 3.16 (cuong) (16: Đối chiếu không gian SAR)
    T_SAR = nt()             # 3.12 (phuc) / 3.15 (cuong)
    F_SAR_HAND = nf()        # 3.14 (phuc) / 3.17 (cuong) (So sánh SAR trước/sau HAND ≤ 15 m)
    T_SAR_HAND = nt()        # 3.13 (phuc) / 3.16 (cuong)
    T_LIT = nt()             # 3.14 (phuc) / 3.17 (cuong)
    F_LIT = nf()             # 3.15 (phuc) / 3.18 (cuong) (17: Kiểm định thực địa sưu tầm & 20 vết lũ)

    # 3.6 (Cơ sở dữ liệu địa lý GeoDatabase tích hợp trong QGIS)
    F_GDB_ARCH = nf()        # 3.16 (phuc) / 3.19 (cuong) (Kiến trúc 4 nhóm GeoDatabase)
    T_GDB_SCHEMA = nt()      # 3.15 (phuc) / 3.18 (cuong) (Bảng tổng hợp cấu trúc & QC GeoDatabase)
    F_GDB_QGIS = nf()        # 3.17 (phuc) / 3.20 (cuong) (Minh họa QGIS 3.44 & kết quả truy vấn SQL)
    T_GDB_QUERY = nt()       # 3.16 (phuc) / 3.19 (cuong) (Tổng hợp kết quả 4 phép truy vấn SQL thực tế)

    # ==================== 3.1. KHU VỰC NGHIÊN CỨU ====================
    sec_3_1_before_fig = [
        f"Khu vực thực nghiệm bao phủ hạ lưu sông Ba, đồng bằng Tuy Hòa và vùng ven biển lân cận tỉnh Phú Yên trong khung tính toán 63 × 63 km (3.969 km², Hình {F_STUDY}) [8], [9], gồm bốn vùng cấp lưu lượng thượng nguồn (1)–(4), đập Đồng Cam và 5 địa phương hạ lưu (TP. Tuy Hòa, TX. Đông Hòa, Phú Hòa, Tây Hòa, Tuy An). Thống kê phân tách rõ toàn khung 3.969 km², phần đất liền (WF ≤ 0,5) và vùng đánh giá chung hợp lệ với ảnh Sentinel-1A rộng 2.563,43 km² (2.848.260 ô).",
    ]
    sec_3_1_after_fig = [
        "Địa hình dốc từ Trường Sơn (Sơn Hòa, Sông Hinh, Đồng Xuân; cao tới 1.449,03 m) chuyển tiếp đột ngột xuống đồng bằng Tuy Hòa thấp phẳng (1–15 m), bị chắn ven biển bởi cồn cát cùng nền Quốc lộ 1A – đường sắt Bắc – Nam nên lũ thoát qua hai cửa hẹp là Đà Diễn (sông Ba) và Đà Nông (sông Bàn Thạch) [8], [9].",
        "Dòng lũ chịu điều tiết từ hai hồ thủy điện Sông Ba Hạ và Sông Hinh theo Quyết định 878/QĐ-TTg [22] (xả lớn đợt cuối tháng 11/2021 [23]), kết hợp hệ thống sông Kỳ Lộ – đập Tam Giang – Đầm Ô Loan ở phía Bắc [24], gây nguy cơ ngập sâu cho vùng trồng lúa và các khu dân cư ven sông.",
    ]

    # ==================== 3.2. CƠ SỞ DỮ LIỆU ====================
    sec_3_2_intro = [
        f"Tám nhóm dữ liệu đầu vào và kiểm chứng (Bảng {T_DATA}) được chuẩn hóa về hệ tọa độ phẳng WGS 84 / UTM múi 49 Bắc (EPSG:32649) và lưới 30 m:",
    ]

    tab_datasets = [
        ["STT", "Nhóm dữ liệu", "Nguồn dữ liệu", "Độ phân giải"],
        ["1", "Mô hình số độ cao (DEM) và độ dốc", "Copernicus DEM GLO-30 [16]", "30\u00a0m"],
        ["2", "Chỉ số HAND", "Tạo trên DEM 30 m theo nguyên lý [21]", "30\u00a0m"],
        ["3", "Lớp phủ bề mặt và tỷ lệ nước WF", "ESA WorldCover 2021 [15]", "10\u00a0m (quy về 30\u00a0m)"],
        ["4", "Nhám Manning và thấm tham chiếu", "Biên tập từ WorldCover [10], [15]", "30\u00a0m"],
        ["5", "Mạng sông và đập Đồng Cam", "HydroRIVERS [5], mặt nước 30\u00a0m", "Vector / 30\u00a0m"],
        ["6", "Mưa giờ và lưu lượng 4 sông", "ERA5 [17], [19], [20] và hồ chứa [8], [22], [23], [24]", "Lưới 16 nút (0,25°) / Giờ"],
        ["7", "Ảnh vệ tinh radar kiểm chứng", "Sentinel-1A SAR [14]", "10\u00a0m (quy về 30\u00a0m)"],
        ["8", "Số liệu thực\u00a0địa sưu\u00a0tầm", "Vết lũ sông Ba [8] và thống kê diện tích ngập [9]", "20 bản ghi (17 tọa độ) / 4 địa phương"],
    ]

    # 3.2.1. Dữ liệu địa hình và mạng lưới sông
    sec_3_2_1_before_fig1 = [
        f"Bốn lớp địa hình – mặt đệm 30 m sau chuẩn hóa GIS (DEM, độ dốc, chỉ số Độ cao so với dòng chảy gần nhất HAND và hệ số nhám Manning cơ sở n) được trình bày tại Hình {F_4INP}, còn mạng lưới HydroRIVERS gắn với mặt nước thường xuyên và công trình đầu mối được thể hiện trên Hình {F_RIVER_NET}.",
    ]

    sec_3_2_1_between_figs = [
        f"Trên Hình {F_4INP}a–c, Copernicus DEM GLO-30 (2.100 × 2.100 = 4.410.000 ô, hệ EGM2008) dao động từ −3,00 m tới +1.449,03 m [16], toàn bộ 760 ô âm đều trên ngưỡng lọc đáy −4,00 m. Đồng bằng Tuy Hòa có độ dốc nhỏ (< 2°), chênh lệch lớn với vùng sườn núi phía Tây (> 25°); chỉ số HAND 30 m (hướng dòng D8, ngưỡng 500 ô) [21] giúp phân biệt dải bãi bồi ven sông (0–3 m) với vùng sườn núi cao (HAND > 15 m).",
    ]

    sec_3_2_1_after_fig2 = [
        f"Hình {F_RIVER_NET} chồng xếp mạng tim sông HydroRIVERS [5] với mặt nước thường xuyên 30 m, định vị rõ ba hệ thống sông (Ba, Bàn Thạch, Kỳ Lộ), đập dâng Đồng Cam và bốn cửa biên lưu lượng (1)–(4) (riêng rìa Đông Nam hộp nguồn 4 chồng khoảng 0,18 km² sang địa phận huyện Tuy An).",
    ]

    # 3.2.2. Dữ liệu lớp phủ bề mặt và tham số ma sát – thấm
    sec_3_2_2_before_fig = [
        f"Lớp phủ ESA WorldCover 2021 (10 m) [15] được gộp về lưới 30 m theo lớp đa số kết hợp tỷ lệ mặt nước WF (Hình {F_WORLDCOVER}) để quy đổi sang nhám Manning n và tham số thấm tham khảo IL/CL (Bảng {T_MANNING}).",
    ]

    sec_3_2_2_between = [
        f"Trên Hình {F_WORLDCOVER}, rừng cây phủ 2.093,16 km² (52,7%) khối núi phía Tây, mặt nước sông hồ – biển chiếm 863,12 km², đồng bằng tập trung đất canh tác (568,62 km²) xen đồng cỏ (325,10 km²), đất xây dựng đô thị – dân cư chiếm 93,07 km² (TP. Tuy Hòa, dọc QL1A), còn đất trống, đầm lầy và cây bụi chiếm 25,93 km².",
    ]

    tab_manning = [
        ["Mã lớp phủ", "Loại lớp phủ bề mặt (30 m)", "Diện tích (km²)", "Manning cơ sở n (s/m¹/³)", "Manning hạ du (×1,5)", "Thấm GIS tham khảo IL (mm) / CL (mm/h)"],
        ["80", "Mặt nước thường xuyên (sông, hồ, biển)", "863,12", "0,033", "0,0495 (≈\u00a00,050)", "0 / 0,0"],
        ["60", "Đất trống, thảm thực vật thưa / bãi cát", "25,30", "0,033", "0,0495 (≈\u00a00,050)", "0 / 0,0"],
        ["30", "Đồng cỏ tự nhiên", "325,10", "0,0385", "0,0578", "15 / 3,0"],
        ["40", "Đất canh tác lúa, hoa màu", "568,62", "0,072", "0,108", "10 / 2,0"],
        ["90", "Đầm lầy ngập nước", "0,57", "0,081", "0,122", "0 / 0,0"],
        ["20", "Cây bụi tự nhiên", "0,06", "0,090", "0,135", "20 / 4,5"],
        ["10", "Rừng cây tự nhiên, rừng trồng", "2.093,16", "0,108", "0,150", "20 / 4,5"],
        ["50", "Đất xây dựng dân cư, đô thị", "93,07", "0,150", "0,150", "2 / 0,5"],
    ]

    sec_3_2_2_after_tab = [
        f"Giá trị hệ số nhám cơ sở trên Hình {F_4INP}d và Bảng {T_MANNING} thay đổi theo loại lớp phủ: lòng sông và bãi cát thấp nhất (0,033 s/m¹/³), đất canh tác bằng 0,072 s/m¹/³ (tăng lên 0,108 s/m¹/³ ở đồng bằng hạ du để bù sức cản bờ ruộng và kênh mương nội đồng [10]), còn rừng cây và khu xây dựng từ 0,108 đến 0,150 s/m¹/³. Nhóm đất trống và thực vật thưa (mã 60) chỉ chiếm 25,30 km² (0,64% toàn khung 3.969 km²), chủ yếu là bãi cát ven biển và bãi bồi ven sông nên được gán chung mức nhám cơ sở n = 0,033 s/m¹/³ như mã 80. Trong tệp lưới nhám đưa vào chạy mô hình, vùng nhân hệ số hạ du ×1,5 (dải tọa độ Đông WGS 84 / UTM 49N từ 301,5 km đến 323,5 km) đang áp cho toàn bộ ô lưới trong dải, bao gồm cả 339.331 ô mặt nước mã 80 (trong đó có 3.796 trên 17.373 ô lòng sông đào hạ mang nhám 0,0495 ≈ 0,050 s/m¹/³). Cách gán này làm tăng ma sát lòng dẫn đoạn ven biển nhưng được giữ giống nhau ở cả BASE và CENTRAL; hạn chế này được nêu rõ trong phần thảo luận sai số tại Mục 3.5.3.",
        f"Đối với dữ liệu thấm, cần phân biệt bộ tham số tham khảo trong Bảng {T_MANNING} với cấu hình chạy mô hình thực tế: (i) cặp tham số IL/CL phân theo lớp phủ (đồng cỏ 15 mm / 3,0 mm/h, đất canh tác 10 mm / 2,0 mm/h, rừng cây và cây bụi 20 mm / 4,5 mm/h) là bộ dữ liệu GIS biên tập để lưu trữ tham khảo; (ii) khi chạy BG_Flood trên GPU, mô hình đặt tổn thất ban đầu đồng nhất 20 mm kèm tốc độ thấm liên tục nhỏ (10⁻⁶ đến 10⁻⁵ m/s, tương đương 3,6–36 mm/h nhưng chỉ tính khi h ≥\u00a00,05\u00a0m sau khi vượt ngưỡng tổn thất đầu 20 mm). Tổng thể tích thấm lũy kế toàn đợt vì vậy chỉ đạt 66.036,7 m³, bằng khoảng 0,0048% (< 0,01%) tổng lượng mưa 1.368,15 triệu m³ tính đến 105,0 giờ (hoặc 1.370,75 triệu m³ nếu tính đến thời điểm dừng thực tế 105,19 giờ trên GPU do cộng thêm 2,60 triệu m³ mưa ở 0,19 giờ cuối). Giả thiết nền đất gần bão hòa này dựa trên bối cảnh khu vực vừa trải qua 5 đợt mưa lũ liên tiếp trước ngày 26/11/2021 [23] khi chưa có số liệu đo ẩm đất hiện trường, và được giữ cố định ở cả BASE lẫn CENTRAL để chỉ so sánh ảnh hưởng của địa hình lòng dẫn.",
    ]

    # 3.2.3. Dữ liệu khí tượng – thủy văn trận lũ tháng 11/2021
    sec_3_2_3_before_fig1 = [
        f"Dữ liệu biên khí tượng – thủy văn của trận lũ tháng 11/2021 tại Phú Yên gồm chuỗi mưa giờ tái phân tích ERA5 của Trung tâm Dự báo Thời tiết Tầm vừa châu Âu (ECMWF) [17] và bốn chuỗi lưu lượng giờ Q(t) cấp vào miền tính trong giai đoạn 0–105 giờ (từ 00:00 ICT ngày 26/11/2021). Vị trí 16 nút lưới trích xuất mưa giờ ERA5 trên khu vực Nam Trung Bộ – Tây Nguyên cùng bốn cửa biên xả lũ được thể hiện trên Hình {F_ERA5_GRID}; sơ đồ miền tính 63 × 63 km và đồ thị diễn biến lưu lượng bốn nguồn sông, mưa giờ hiệu chỉnh được tổng hợp trên Hình {F_FORCING_DOMAIN} và Bảng {T_FORCING}.",
    ]

    sec_3_2_3_between_figs = [
        f"Cần phân biệt giữa độ phân giải gốc 0,25° của bộ dữ liệu tái phân tích ERA5 [17] với khung trích xuất vùng gồm 16 nút theo lưới 4 × 4 (E1 đến E16, bước lưới khoảng 0,433° theo vĩ độ và 0,467° theo kinh độ, phủ từ 12,3°N đến 13,6°N và từ 108,4°E đến 109,8°E) trên Hình {F_ERA5_GRID}. Trong cấu hình này, nút E11 nằm bên trong miền tính 63 × 63 km, còn các nút lân cận bao quanh vùng chuyển tiếp Tây Nguyên – duyên hải Phú Yên; chuỗi mưa giờ tại 16 nút được lấy trung bình cộng thành một chuỗi mưa chung cho toàn miền 63 × 63 km rồi nhân hệ số ×2,0 theo tổng lượng mưa đợt [19] để bù sai số ước lượng thấp đỉnh mưa của lưới tái phân tích thô. Do chưa có chuỗi mưa giờ thực đo tại từng trạm để hiệu chỉnh theo giờ hoặc nội suy phân bố mưa giữa sườn núi phía Tây và đồng bằng phía Đông, việc dùng một chuỗi mưa trung bình nhân hệ số cố định ×2,0 là bước đơn giản hóa đầu vào cần lưu ý khi phân tích kết quả.",
    ]

    tab_forcing = [
        ["Nguồn biên nước đầu vào (0–105 giờ)", "Cực đại 0–105h (tại 102h)", "Thời điểm đỉnh", "Tổng lượng 0–105h"],
        ["(1) Nguồn Sông Ba Hạ (trục sông Ba)", "6.857,14 m³/s\n(5.000,00 m³/s)", "Đang tăng ở 105h", "553,06 triệu m³ (32,3%)"],
        ["(2) Cụm Tây Nam – Hồ Sông Hinh", "4.007,14 m³/s\n(1.885,00 m³/s)", "Giờ thứ 15", "814,37 triệu m³ (47,6%)"],
        ["(3) Nguồn sông Kỳ Lộ (Phú Giang)", "1.192,31 m³/s\n(961,54 m³/s)", "Đang tăng ở 105h", "200,22 triệu m³ (11,7%)"],
        ["(4) Nhánh Tuy An – hạ lưu Kỳ Lộ", "875,00 m³/s\n(750,00 m³/s)", "Đang tăng ở 105h", "143,24 triệu m³ (8,4%)"],
        ["Tổng cộng 4 nguồn sông (trước làm tròn)", "—", "—", "1.710,88 triệu m³ (100%)"],
        ["Mưa diện rộng (ERA5 ×2,0)", "8,51 mm/h\n(2,88 mm/h)", "Giờ thứ 79", "Tích lũy 344,71 mm"],
    ]

    sec_3_2_3_after_tab = [
        f"Kết hợp Hình {F_FORCING_DOMAIN}b–c và Bảng {T_FORCING}, tổng lượng nước cấp vào toàn miền tính đến tròn mốc 105,0 giờ đạt 3.079,03 triệu m³, gồm 1.710,88 triệu m³ từ bốn cửa sông thượng nguồn và 1.368,15 triệu m³ từ mưa diện rộng (tương ứng tích phân 344,71 mm rơi đều trên diện tích 3.969 km²; nếu tính tới mốc dừng GPU 105,19 giờ, lượng mưa đạt 1.370,75 triệu m³ như ghi nhận tại Mục 3.2.2). Diễn biến mưa lũ trong 105 giờ gồm ba đợt nối tiếp nhau. Trong 30 giờ đầu (ngày 26/11), lưu lượng cụm Tây Nam tại hồ Sông Hinh tăng nhanh và đạt đỉnh 4.007,14 m³/s vào giờ thứ 15, tổng lượng đạt 814,37 triệu m³ (47,6% tổng lượng bốn sông) làm mực nước thượng lưu dâng sớm. Từ giờ thứ 28 đến giờ thứ 96 (ngày 27–29/11), mưa diện rộng ERA5 (×2,0) duy trì liên tục với cường độ lớn nhất 8,51 mm/h vào giờ thứ 79; tổng mưa tích lũy đạt 344,71 mm, nằm trong khoảng mưa đợt thực đo 250–428 mm tại các trạm Sơn Hòa, Sông Hinh và Tuy An [9], [20], [23].",
        "Sang ngày 30/11 (giai đoạn 96–105 giờ), khi các hồ chứa đã tích đầy nước sau nhiều ngày mưa, lưu lượng tại nguồn Sông Ba Hạ tăng nhanh từ 2.000 m³/s lên 5.000,00 m³/s ở mốc 102 giờ (gần thời điểm vệ tinh Sentinel-1A chụp ảnh lúc 101,6 giờ) và đạt 6.857,14 m³/s tại giờ thứ 105, tương ứng với nhánh lũ lên trước mức xả đỉnh 9.400 m³/s của Thủy điện Sông Ba Hạ vào chiều 30/11/2021 [8], [22], [23]. Cùng lúc đó, lưu lượng sông Kỳ Lộ và nhánh Tuy An ở phía Bắc cũng tăng lên 1.192,31 m³/s và 875,00 m³/s tại giờ thứ 105, gây ngập đồng thời trên cả ba lưu vực sông Ba, Bàn Thạch và Kỳ Lộ [24].",
    ]

    # 3.2.4. Dữ liệu viễn thám Sentinel-1A và dữ liệu thực địa sưu tầm phục vụ kiểm chứng
    sec_3_2_4_before_figs = [
        f"Dữ liệu đối chứng kết quả mô phỏng gồm hai nguồn: (1) ảnh vệ tinh Sentinel-1A SAR tự tải và tiền xử lý (Hình {F_SAR_DATA}), và (2) số liệu thực địa sưu tầm năm 2021 từ hai công bố khoa học [8], [9] (Hình {F_FIELD_HWM}).",
    ]

    sec_3_2_4_between = [
        f"Cảnh Sentinel-1A SAR [14] chụp lúc 05:36 ICT ngày 30/11/2021 (101,6 giờ, sát mốc 102 giờ; Hình {F_SAR_DATA}) sau hiệu chỉnh RTC, phân ngưỡng Otsu (−8,83 dB) và lọc WF ≤ 0,5 phủ 2.848.260 ô hợp lệ (2.563,43 km²) với 516,84 km² mặt nước gốc (khuyết góc Tây Nam và có nhiễu bóng sườn núi cần lọc HAND [21] ở Mục 3.5.1).",
    ]

    sec_3_2_4_after = [
        f"Trên Hình {F_FIELD_HWM}, hai bộ số liệu thực địa sưu tầm gồm thống kê diện tích ngập 4 địa phương đồng bằng Tuy Hòa (tổng 310,22 km²) từ bản đồ 1:10.000 và 109 điểm GPS/RTK của Lê Đức Hạnh và cộng sự (2022) [9], cùng 20 vết lũ (17 tọa độ duy nhất do làm tròn 0,01°) dọc bờ Nam sông Ba hạ từ 17,60 m xuống 4,08–5,77 m của Lương Hữu Dũng và cộng sự (2024) [8].",
    ]

    # ==================== 3.3. THIẾT LẬP MÔ HÌNH VÀ KẾT QUẢ HIỆU CHỈNH DEM TẠI PHÚ YÊN ====================
    # 3.3.1. Cấu hình miền tính và bố trí bốn hộp nguồn xả lũ
    sec_3_3_1_before_cfg = [
        "Miền tính 63 × 63 km (hệ WGS 84 / UTM 49N, EPSG:32649: X = 270.000–333.000 m, Y = 1.415.000–1.478.000 m) đặt biên Tây ngay sau hai hồ thủy điện Sông Ba Hạ và Sông Hinh [8], [22], [23] và mở rộng tới hạ lưu Kỳ Lộ – Đầm Ô Loan [24] – Biển Đông.",
        f"Lưới 2.100 × 2.100 ô (4,41 triệu ô, 30 m; GPU Python/CuPy R2) khởi tạo mực nước tĩnh 1,0 m (EGM2008) ở cửa sông – biển, áp biên Tây tường kín (loại 0) và ba biên còn lại thoát tự do (loại 2) [4] (Bảng {T_BGCFG}).",
    ]

    tab_bgflood_config = [
        ["Thông số cấu hình", "Giá trị thiết lập", "Cơ sở lựa chọn / Ý nghĩa"],
        ["Miền tính và độ phân giải", "63 × 63 km (2.100 × 2.100 ô; 30 m)", "Hệ WGS 84 / UTM 49N (EPSG:32649), phủ hạ du sông Ba – Kỳ Lộ"],
        ["Chia khối tính toán GPU", "17.424 khối (16 × 16 ô/khối)", "Tính toán song song theo khối trên GPU (~14,89 GB / 16 GB VRAM)"],
        ["Ngưỡng lọc địa hình đáy", "−4,0 m", "Giữ đủ 4,41 triệu ô (cao độ thấp nhất −3,0 m) [4]"],
        ["Trạng thái ban đầu", "Mực nước nền 1,0 m; vận tốc 0 m/s", "Điền nước cửa sông/biển; đất ≥ 1,0 m khởi đầu khô [4]"],
        ["Ma sát bề mặt và thấm đất", "Nhám 30 m; cấu hình GPU thấm < 0,01%", "Manning 0,033–0,150 [10]; đất bão hòa thấm < 0,01% [23] (không dùng lớp IL/CL GIS)"],
        ["Nguồn xả lũ 4 sông", "4 hộp nguồn diện tích theo giờ", "Bơm lưu lượng thẳng đứng tại 4 cửa vào thượng nguồn [4]"],
        ["Mưa diện rộng", "Chuỗi mưa giờ ERA5 (×2,0)", "Tích lũy 344,71 mm trong 105 giờ [17],\u00a0[20]"],
        ["Điều kiện 4 biên miền tính", "Biên Tây đóng; Đông, Bắc, Nam mở", "Ngăn thất thoát phía núi, thoát lũ tự do ra biển [4]"],
        ["Bước tính và xuất kết quả", "CFL = 0,5; xuất mỗi 3 giờ", "Co giãn Δt tự động; lưu 35 khung (3–105 giờ)"],
    ]

    sec_3_3_1_after_cfg_fig = [
        f"Sơ đồ bố trí miền tính, bốn điều kiện biên và vị trí bốn vùng cấp lưu lượng sông tại Phú Yên được thể hiện trên Hình {F_FORCING_DOMAIN}a. Tâm và phần lớn diện tích của bốn hộp nguồn (1)–(4) đều đặt trong địa bàn các huyện miền núi thượng nguồn (Sơn Hòa, Sông Hinh và Đồng Xuân; riêng góc Đông Nam hộp nguồn 4 chồng khoảng 0,18–0,19 km² sang địa phận đầu nguồn huyện Tuy An). Khoảng cách dẫn dòng tự nhiên dài từ 5 km đến trên 30 km trước khi chảy vào đồng bằng Tuy Hòa và Tuy An giúp trường vận tốc hai chiều ổn định dần và giảm nhiễu cục bộ quanh vùng cấp nước. Tọa độ giới hạn, số ô lưới nhận nước (N_hộp), diện tích phủ trên lưới (A_hộp = N_hộp × 900 m²) và vai trò thủy văn từng cửa vào được tổng hợp trong Bảng {T_RBOX}.",
    ]

    tab_river_boxes = [
        ["Hộp nguồn đầu vào", "Tọa độ hộp WGS 84 / UTM 49N (m) và vị trí", "Số ô cấp nguồn, diện tích và đáy DEM", "Vai trò công trình – thủy văn trong miền tính"],
        [
            "(1) Nguồn Sông Ba Hạ",
            "E: 270.030 – 270.630\nN: 1.441.000 – 1.443.000\n(Huyện Sơn Hòa)",
            "N_hộp = 1.496 ô (22 × 68)\nA_hộp = 1,35 km²\nz_min = 102,00 m",
            "Cửa xả chính từ bậc thang cuối sông Ba, dẫn toàn bộ dòng lũ qua đập Đồng Cam ra cửa Đà Diễn [8], [22], [23].",
        ],
        [
            "(2) Cụm Tây Nam – Hồ Sông Hinh",
            "E: 276.000 – 277.000\nN: 1.424.500 – 1.425.500\n(Huyện Sông Hinh)",
            "N_hộp = 1.225 ô (35 × 35)\nA_hộp = 1,10 km²\nMặt hồ 208,00\u00a0m",
            "Đệm xung lũ lớn trên mặt hồ Sông Hinh (47,74 km²), nhập hữu ngạn sông Ba phía trên đập Đồng Cam [8], [22].",
        ],
        [
            "(3) Nguồn sông Kỳ Lộ",
            "E: 289.000 – 290.000\nN: 1.476.500 – 1.477.500\n(Huyện Đồng Xuân)",
            "N_hộp = 1.190 ô (34 × 35)\nA_hộp = 1,07 km²\nz_min = 9,00 m",
            "Đón dòng thượng nguồn trục chính sông Kỳ Lộ tại Phú Giang chảy qua đập Tam Giang ra cửa Tiên Châu [5], [24].",
        ],
        [
            "(4) Nhánh Tuy An – hạ lưu Kỳ Lộ",
            "E: 301.000 – 302.000\nN: 1.473.500 – 1.474.500\n(Giáp ranh Tuy An)",
            "N_hộp = 1.190 ô (34 × 35)\nA_hộp = 1,07 km²\nz_min = 4,10 m",
            "Bổ sung nhập lưu khu giữa phía Bắc Tuy An trước nút phân lưu Ngân Sơn – Đầm Ô Loan [24].",
        ],
    ]

    sec_3_3_1_boxes_explain = [
        f"Lưu ý về sự khác biệt giữa diện tích hình chữ nhật tọa độ (1,20; 1,00; 1,00; 1,00 km²) với diện tích cấp nguồn thực tế A_hộp trên lưới tính 30 m (1,35; 1,10; 1,07; 1,07 km² trong Bảng {T_RBOX}): hàm nạp nguồn sông của mô hình kích hoạt mọi ô 30 × 30 m có biên chạm hoặc giao với khung tọa độ khai báo (tâm ô nằm trong biên mở rộng ±15 m), làm tổng số ô kích hoạt đạt lần lượt 1.496, 1.225, 1.190 và 1.190 ô (diện tích trên lưới A_hộp = N_hộp × 900 m²). Vị trí đặt bốn hộp nguồn được xác định dựa trên đặc điểm công trình và địa hình của từng lưu vực:",
        ("BOLD_PREFIX", "Hộp nguồn (1) – Sông Ba Hạ: ", "Theo Quyết định 878/QĐ-TTg [22], công trình có mực nước chết MNC = 101,00 m, mực nước dâng bình thường MNDBT = 105,00 m và dung tích toàn bộ W_tb = 349,70 triệu m³. Việc bố trí hộp nguồn trên nhánh lòng hồ cách tuyến đập 2,3–3,1 km tại cao độ nền DEM 102,00 m [16] nằm sát biên Tây đóng kín giúp tiếp nhận ổn định giai đoạn tăng nhanh lưu lượng xả lên 5.000,00 m³/s lúc 102 giờ và 6.857,14 m³/s lúc 105 giờ (trên nhánh lũ lên hướng tới đỉnh xả thực tế 9.400 m³/s vào chiều 30/11 khiến mực nước trạm Phú Lâm đạt 4,63 m [23]) để truyền dẫn qua Củng Sơn về đồng bằng Tuy Hòa [8]."),
        ("BOLD_PREFIX", "Hộp nguồn (2) – Cụm Tây Nam tại lòng hồ Sông Hinh: ", "Với dung tích W_tb = 357,00 triệu m³ và MNDBT = 209,00 m [22], mặt nước hồ phẳng ở cao độ 208,00 m [15], [16] giúp phân tán lưu lượng đỉnh 4.007,14 m³/s lúc giờ thứ 15 mà không làm tăng đột ngột vận tốc cục bộ. Cần lưu ý rằng trên địa hình DEM tự nhiên (không mô phỏng đường hầm dẫn nước ngầm xuyên lưu vực sang nhà máy thủy điện phía sông Bàn Thạch), dòng nước từ hồ chảy theo sông Hinh – sông Con nhập hữu ngạn sông Ba phía trên đập Đồng Cam [8], [22]; còn lũ trên hạ lưu sông Bánh Lái – Bàn Thạch thoát ra cửa Đà Nông chủ yếu hình thành từ mưa ERA5 (×2,0) [17] kết hợp dòng tràn liên thông phía Nam sông Ba [9]."),
        ("BOLD_PREFIX", "Hộp nguồn (3) và (4) – Hệ thống sông Kỳ Lộ và Đầm Ô Loan: ", "Ở phía Bắc Phú Yên, hộp nguồn (3) đặt tại Phú Giang cách biên Bắc 500 m đón toàn bộ dòng chính sông Kỳ Lộ từ thượng nguồn [5], còn hộp nguồn (4) đặt trước nút phân lưu Ngân Sơn 4,5–5,5 km nhằm bổ sung dòng khu giữa tách hai hướng qua đập Tam Giang ra cửa Tiên Châu và theo sông Cái đổ vào Đầm Ô Loan, mô phỏng diễn biến ngập tại khu vực Đồng Xuân – Tuy An [24]."),
        f"Trên cùng nền lưới và bộ điều kiện biên giữ nguyên nêu trên, hai kịch bản địa hình đối chứng BASE và CENTRAL được thiết lập chạy song song như tóm tắt tại Bảng {T_SCEN}.",
    ]

    tab_scenario_pair = [
        ["Hạng mục thiết lập", "Phương án địa hình gốc (BASE)", "Phương án đào lòng dẫn (CENTRAL)"],
        ["Bản đồ địa hình DEM 30\u00a0m", "Copernicus DEM 30 m nguyên bản", "Copernicus DEM + đào cosin 41 đoạn B1 + 66 ô mở thông"],
        ["Lưới tính toán 30 m", "2.100 × 2.100 ô (63 × 63 km)", "Giữ nguyên như phương án BASE"],
        ["Mưa, 4 nguồn sông, nhám và thấm", "Mưa ERA5 (×2,0) + 4 sông + nhám 30 m + thấm đồng nhất", "Giữ nguyên như phương án BASE"],
        ["Chuỗi kết quả đầu ra", "35 khung (3–105h); kiểm chứng SAR tại 102h", "35 khung (3–105h); kiểm chứng SAR tại 102h"],
    ]

    # 3.3.2. Kết quả hiệu chỉnh địa hình lòng dẫn (phương án CENTRAL) và tác động thủy lực
    sec_3_3_2_before_tabs = [
        f"Triển khai quy trình lọc mạng sông Mục 2.3 trên khu vực Phú Yên chọn lọc được 41 đoạn sông lớn phạm vi B1 với tổng chiều dài 102,82 km (loại trừ 2 kênh tưới Đồng Cam dài 55,21 km và 7 đoạn Đầm Ô Loan; hành lang đào theo mặt nạ nước nhiều năm này bao phủ cả 5.178 ô bãi cát bồi lòng sông mang mã WF ≤ 0,5 trong ảnh đơn năm WorldCover 2021), kết hợp mở thông 66 ô (47 cụm) cầu cống cục bộ như tổng hợp trong Bảng {T_RSCOPE}. Xét theo từng hệ thống sông, lưu vực sông Ba chiếm phần lớn với 32 đoạn (76,01 km; 11.377 ô duy nhất hay 10,24 km²; thể tích đào 8,37 triệu m³ tương đương 82,3% tổng B1, mức hạ sâu nhất 1,65 m); tiếp theo là sông Bàn Thạch với 6 đoạn (18,85 km; 6.171 ô hay 5,55 km²; 1,47 triệu m³ hay 14,4%, tối đa 0,59 m) và sông Kỳ Lộ với 3 đoạn (7,96 km; 772 ô hay 0,69 km²; 0,33 triệu m³ hay 3,3%, tối đa 0,91 m); tổng cộng 18.320 ô duy nhất (18.321 lượt ô khi tính gộp 1 ô giao giữa sông Ba và nhánh Bàn Thạch). Về công thức tính độ sâu đại diện, 1 đoạn thượng lưu phi thủy triều (2,44%) thỏa mãn nghiệm dòng chảy đều Manning (6) [3], còn lại 37 đoạn vùng chịu ảnh hưởng thủy triều (90,24%) và 3 đoạn nội địa có nghiệm Manning dưới 0,10 m (7,32%) được tính nối tiếp bằng biến thể hàm lũy thừa hiệu chỉnh từ HydroMT (7) sử dụng lưu lượng trung bình nhiều năm Q_mean và bỏ ngưỡng sàn 1,0 m [5], [18].",
    ]

    tab_river_scopes = [
        ["Phạm vi khảo sát trên lưới 30 m", "Quy mô", "Tiêu chí lọc GIS", "Xử lý trong phương án CENTRAL"],
        ["Khơi thông điểm nghẽn cục bộ", "66 ô (47 cụm)", "Cụm ≤ 4 ô cầu cống chắn ngang đường thoát nước", "Mở thông cục bộ (tối đa 1,00 m)"],
        ["Phạm vi B1 (Phạm vi chính)", "41 đoạn (102,82 km)", "Sông tự nhiên rộng W ≥ 60 m, trừ đầm Ô Loan và kênh tưới", "Đào mặt cắt lòng máng hình cosin"],
        ["Phạm vi B2 (Mở rộng)", "82 đoạn", "Toàn bộ nhánh tự nhiên 3 hệ thống sông (cả < 60 m)", "Chỉ thống kê mạng sông, không đào"],
        ["Phạm vi B3 (Toàn vùng)", "89 đoạn", "Gồm thêm 7 đoạn đáy phẳng ven Đầm Ô Loan", "Kiểm tra biên sàn, giữ nguyên đáy"],
    ]

    sec_3_3_2_between_tabs = [
        f"Bảng {T_VARIANTS} đối chiếu diện tích, thể tích đào và cao độ đáy thấp nhất trên 41 đoạn sông B1 ứng với ba mức độ sâu ước lượng gồm mức thấp (LOW), mức trung tâm (CENTRAL) và mức cao (HIGH).",
    ]

    tab_dem_variants = [
        ["Đại lượng hình học (riêng 41 đoạn B1)", "Mức thấp (LOW)", "Mức trung tâm (CENTRAL)", "Mức cao (HIGH)"],
        ["Số ô lòng sông có thay đổi (ô)", "18.312", "18.320", "18.326"],
        ["Diện tích mặt bằng vùng đào (km²)", "16,48", "16,49", "16,49"],
        ["Tổng thể tích lòng dẫn đào hạ (triệu m³)", "3,56", "10,17", "20,34"],
        ["Mức hạ đáy lớn nhất tại tim sông (m)", "0,58", "1,65", "3,29"],
        ["Cao độ đáy thấp nhất sau khi đào (m)", "−0,38", "−1,15", "−2,79"],
    ]

    sec_3_3_2_after_variants = [
        f"Số liệu Bảng {T_VARIANTS} cho thấy cả ba phương án LOW, CENTRAL và HIGH trên phạm vi B1 đều duy trì cao độ đáy thấp nhất (−0,38 m đến −2,79 m) nằm cao hơn ngưỡng sàn z_floor = −3,50 m (không có ô nào chạm mức sàn giới hạn hay xuống dưới ngưỡng lọc −4,00 m). Trong phép kiểm tra mở rộng trên phạm vi B3 mức HIGH (89 đoạn bao gồm cả Đầm Ô Loan), cận ước lượng theo đoạn chạm −3,81 m đã được giới hạn lại ở mức −3,50 m, giữ cao độ đáy thấp nhất trên các ô DEM ở mức −3,44 m theo đúng điều kiện số 2. Khi hợp nhất mức CENTRAL của 41 đoạn B1 (10,17 triệu m³, chiếm 99,7%) với 66 ô mở thông cầu cống (0,031 triệu m³, chiếm 0,3%) theo quy tắc lấy giá trị hạ đáy lớn nhất, lớp DEM sau hiệu chỉnh có 18.385 ô thay đổi (16,55 km²), tổng thể tích đào đạt 10,20 triệu m³ (10.201.295,70 m³), 0 ô bị đắp cao và giữ nguyên cao độ DEM gốc tại toàn bộ 187 ô khu vực đập dâng Đồng Cam (chi tiết từng đoạn xem Bảng A.1, Phụ lục A).",
        f"Về tính ổn định số học và cân bằng thể tích toàn miền khi vận hành trên GPU, mô phỏng CENTRAL thực hiện 913.522 bước thời gian co giãn CFL (trung bình Δt ≈ 0,414 s cho 105 giờ lũ) với 0 ô chiều sâu âm, 0 giá trị NaN và sai lệch khép kín mặt nước |η − (z + h)| ≤ 0,12 mm trên toàn bộ 35 khung kết quả. Xét cân bằng thể tích toàn miền trong giai đoạn 0–105,0 giờ: tổng nguồn nước cấp vào đạt 3.079,03 triệu m³ (1.710,88 triệu m³ từ bốn cửa sông và 1.368,15 triệu m³ từ mưa); so với trạng thái khởi tạo tĩnh t = 0 (794,47 triệu m³ ở BASE và 796,48 triệu m³ ở CENTRAL), thể tích trữ nước toàn miền tại giờ thứ 105 đạt 3.782,14 triệu m³ (BASE) và 3.783,80 triệu m³ (CENTRAL), tương ứng mức gia tăng ròng +2.987,67 triệu m³ và +2.987,33 triệu m³ (riêng trên phần đất liền WF ≤ 0,5 tăng +1.230,89 so với +1.221,18 triệu m³, cho thấy CENTRAL giữ ít hơn 9,71 triệu m³ trên bãi bồi). Sau khi trừ thấm lũy kế (0,066 triệu m³), phần chênh 91,30 triệu m³ (2,97% tổng nguồn vào ở BASE) và 91,63 triệu m³ (2,98% ở CENTRAL) biểu thị tổng lượng nước đã thoát qua ba biên mở ra Biển Đông (do thông lượng qua biên mở không xuất tách riêng theo từng bước CFL nên phần thoát biên được ước tính từ số dư cân bằng thể tích). Phân bố không gian mức hạ đáy kèm tác động thủy lực tại 102 giờ được tổng hợp trên Hình {F_BEDLOW_DIFF}.",
    ]

    sec_3_3_2_between_figs = [
        f"Quan sát Hình {F_BEDLOW_DIFF}a–b trên tập 17.373 ô đào sâu trên 1 cm (15,64 km²), phân bố tần suất mức hạ đáy có dạng lệch phải với giá trị trung bình 0,652 m, trung vị 0,471 m và cực đại 1,647 m tại tim hạ lưu sông Ba; hai đỉnh phụ tại dải 0,01–0,6 m và 1,4–1,7 m phản ánh lần lượt phần mái dốc thoải ven bờ của mặt cắt cosin và dải lạch sâu trung tâm sông Ba. Khi đặt hai kịch bản vào cùng đợt lũ 102 giờ, chiều sâu nước trung bình trong lòng dẫn tăng từ 4,69 m (BASE) lên 5,23 m (CENTRAL, tức Δh = +0,55 m), đồng thời cao độ mặt nước hạ thấp trung bình Δη = −0,106 m (trung vị −0,073 m), phù hợp với đồng nhất thức hình học (1) (trước khi làm tròn hai chữ số thập phân). Phân bố chênh lệch không gian Δh và Δη tại đồng bằng Tuy Hòa được thể hiện trên Hình {F_BEDLOW_DIFF}c–d, còn so sánh định lượng diện tích ngập theo 7 ngưỡng độ sâu giữa hai kịch bản được vẽ trên biểu đồ Hình {F_DIFF7}.",
    ]

    sec_3_3_2_after_tab = [
        f"Kết hợp Hình {F_BEDLOW_DIFF}c–d và Hình {F_DIFF7} cho thấy hai xu hướng thay đổi thủy lực khi mở sâu lòng dẫn. Một mặt, dọc tim sông Ba và sông Bàn Thạch xuất hiện dải màu xanh đậm (Δh tăng từ +0,50 đến trên +1,20 m), làm cao độ mặt nước sông hạ thấp 10–25 cm từ sau đập Đồng Cam ra gần cửa biển. Nhờ mực nước sông hạ thấp, lượng nước tràn bờ sang hai cánh đồng Phú Hòa và Tây Hòa giảm theo, làm độ sâu ngập ngoài bãi giảm phổ biến 0,05–0,25 m (vùng màu cam trên Hình {F_BEDLOW_DIFF}c) và diện tích ngập thu hẹp trên cả 7 ngưỡng độ sâu (Hình {F_DIFF7}, giảm 4,99 km² tương đương 0,93% tại ngưỡng h >\u00a00,3\u00a0m và giảm 5,51 km² tương đương 1,23% tại h >\u00a00,5\u00a0m). Riêng vùng nền địa hình thấp dưới 25 m ở đồng bằng Tuy Hòa giảm 4,62 km² (từ 312,31 xuống 307,68 km², chiếm 92,7% tổng mức giảm ngập toàn miền), tập trung chủ yếu tại hai huyện Tây Hòa (−2,56 km²) và Phú Hòa (−1,56 km²).",
        f"Mặt khác, quan sát vùng ven biển bờ Bắc cửa Đà Diễn thuộc TP. Tuy Hòa trên Hình {F_BEDLOW_DIFF}d xuất hiện một dải màu đỏ cục bộ có cao độ mặt nước tăng nhẹ Δη >\u00a0+0,005\u00a0m (bao phủ tổng cộng 10,26 km² dọc bờ Bắc cửa sông và ven biển TP. Tuy Hòa, gồm 6,57 km² đất liền WF ≤ 0,5 và 3,69 km² mặt nước cửa sông – ven biển, với mức tăng trung bình +1,8 cm, phân vị 95% là +2,3 cm và cực đại +7,5 cm). Hiện tượng mặt nước dâng nhẹ cục bộ này xuất phát từ sự thu hẹp tiết diện thoát lũ tại cửa Đà Diễn: khi lòng sông Ba phía trên được đào sâu làm lưu lượng đơn vị trung bình q trong lòng dẫn tăng +9,07% (từ 6,18 lên 6,74 m²/s), dòng lũ dồn nhanh hơn về đoạn cửa sông vốn bị chắn bởi dải cồn cát và trụ cầu, gây nước dềnh nhẹ vài xen-ti-mét phía bờ Bắc trước khi thoát ra Biển Đông.",
    ]

    # ==================== 3.4. KẾT QUẢ MÔ PHỎNG TRUYỀN LŨ & BẢN ĐỒ ĐỘ SÂU NGẬP ====================
    sec_3_4_1_before = [
        f"Diễn biến vùng ngập của phương án CENTRAL qua sáu mốc thời gian (15 giờ, 30 giờ, 39 giờ, 57 giờ, 84 giờ và 102 giờ ứng với thời điểm chụp ảnh SAR), đường cong diện tích ngập 35 khung (3–105 giờ) và đường chênh lệch CENTRAL − BASE được tổng hợp trên Hình {F_6STAGE_TS}. Số liệu diện tích ngập, thể tích nước trên đất liền, vận tốc trung bình và lưu lượng đơn vị tại chín mốc đại diện được trình bày tại Bảng {T_MILE9} (đầy đủ 35 mốc xem Bảng B.1, Phụ lục B).",
    ]

    milestone_rows = [
        ["Khung / Thời gian", "Ngập > 0,3 m (km²)", "Ngập sâu > 1,0 m (km²)", "Thể tích nước (triệu m³)", "Vận tốc trung bình |U| (m/s)", "Lưu lượng đơn vị q (m²/s)"],
        ["Khung 1 (3 giờ)", "16,17", "8,05", "18,13", "0,001", "0,001"],
        ["Khung 5 (15 giờ)", "52,29", "40,42", "120,31", "0,195", "0,476"],
        ["Khung 10 (30 giờ)", "196,64", "90,00", "355,65", "0,723", "3,558"],
        ["Khung 16 (48 giờ)", "399,47", "187,42", "683,42", "0,810", "4,657"],
        ["Khung 22 (66 giờ)", "462,65", "235,78", "857,87", "0,827", "4,819"],
        ["Khung 28 (84 giờ)", "514,75", "281,94", "1.042,10", "0,889", "5,452"],
        ["Khung 32 (96 giờ)", "524,06", "299,38", "1.118,97", "0,892", "5,465"],
        ["Khung 34 (102 giờ)", "532,45", "307,87", "1.173,18", "0,999", "6,735"],
        ["Khung 35 (105 giờ)", "540,14", "315,52", "1.226,27", "1,100", "8,231"],
    ]

    sec_3_4_1_after = [
        f"Từ Hình {F_6STAGE_TS} và Bảng {T_MILE9}, quá trình truyền lũ tháng 11/2021 có thể chia thành bốn giai đoạn. Ở giai đoạn khởi phát (3–15 giờ, Hình {F_6STAGE_TS}a), lưu lượng xả đợt đầu từ hồ Sông Hinh (4.007,14 m³/s lúc giờ thứ 15) làm diện tích đất ngập toàn miền tăng từ 16,17 km² lên 52,29 km² (thể tích 120,31 triệu m³). Tuy nhiên, xét theo địa giới hành chính thì 43,91 km² (84,0% tổng vùng ngập) vẫn nằm trong các thung lũng miền núi thuộc huyện Sông Hinh (26,28 km²) và huyện Đồng Xuân (12,35 km²), còn 5 địa phương hạ lưu mới ngập 8,38 km² do sóng lũ cần thời gian truyền qua đoạn sông dốc phía trên đập Đồng Cam.",
        f"Trên đường cong chênh lệch CENTRAL − BASE (Hình {F_6STAGE_TS}h), ba mốc sớm từ 3 đến 9 giờ ghi nhận giá trị dương nhỏ (+0,2214 km² và +0,2336 triệu m³ tại 3 giờ, giảm còn +0,1719 km² tại 6 giờ và +0,1386 km² tại 9 giờ). Đối chiếu với điều kiện khởi tạo tĩnh ở t = 0 xác nhận phần chênh dương này trùng khớp đến bốn chữ số thập phân với 246 ô lòng sông sát cửa biển đã được đào hạ đáy nhưng mang mã đất liền WF ≤ 0,5 trong ảnh WorldCover 2021: khi điền mực nước tĩnh ban đầu 1,0 m, các ô đào sâu này lập tức đạt chiều sâu h > 0,3 m ở CENTRAL ngay từ t = 0 trong khi vận tốc dòng chảy thực ở giờ thứ 3 gần như bằng không (|U| = 0,001 m/s). Như vậy, chênh lệch dương 3–9 giờ xuất phát từ điều kiện khởi tạo tĩnh ở vùng cửa biển và cần tách riêng khỏi diện tích ngập do sóng lũ truyền đến khi xét giai đoạn đầu; từ mốc 12 giờ chênh lệch chuyển âm lần đầu (−0,153 km²), dao động nhẹ +0,08 km² ở giờ thứ 15 khi mũi lũ chạm bãi, rồi duy trì âm liên tục từ giờ thứ 18 (−0,08 km²) và tăng dần mức giảm đến −4,99 km² (102 giờ) và −5,06 km² (105 giờ).",
        f"Sang giai đoạn mở rộng nhanh (15–57 giờ, Hình {F_6STAGE_TS}b–d), mưa lớn diện rộng ERA5 (cường độ 6–8 mm/h) kết hợp với dòng lũ từ sông Ba và sông Kỳ Lộ tràn bờ làm diện tích đất ngập tăng gần tám lần, từ 52,29 km² lên 196,64 km² (30 giờ), 399,47 km² (48 giờ, thể tích 683,42 triệu m³) và phủ gần hết các cánh đồng thấp Tuy Hòa vào giờ thứ 57. Trong giai đoạn tích nước cận đỉnh (57–96 giờ, Hình {F_6STAGE_TS}e), diện tích ngập tăng tiếp lên 462,65 km² (66 giờ), 514,75 km² (84 giờ) và 524,06 km² (96 giờ); phần diện tích ngập sâu trên 1,0 m tăng gần gấp rưỡi lên 299,38 km² (tổng thể tích đạt 1.118,97 triệu m³) do lượng nước dồn về lớn hơn khả năng thoát qua các cửa biển hẹp.",
        f"Trong giai đoạn xả lũ lớn cuối đợt (96–105 giờ, Hình {F_6STAGE_TS}f), lưu lượng từ nguồn Sông Ba Hạ tăng hơn ba lần trong chín giờ cuối (Bảng {T_FORCING}): diện tích ngập toàn miền chỉ mở rộng thêm 16,08 km² (từ 524,06 lên 532,45 km² ở 102 giờ và 540,14 km² ở 105 giờ, tăng 3,1%), nhưng thể tích nước trên đất tăng thêm 107,30 triệu m³ (lên 1.226,27 triệu m³), vận tốc trung bình trong lòng dẫn tăng từ 0,892 lên 0,999 m/s (102 giờ) và 1,100 m/s (105 giờ), còn lưu lượng đơn vị tăng từ 5,465 lên 6,735 và 8,231 m²/s. Nguyên nhân là tại mốc 96 giờ, biên ngập trên đồng bằng Tuy Hòa đã tiến sát chân các dải đồi núi dốc nên ít lan rộng thêm theo phương ngang; lượng nước xả bổ sung chủ yếu làm dâng chiều sâu cột nước và tăng vận tốc chảy dọc trục sông chính. Quá trình lan truyền lũ và biến đổi trường vận tốc, lưu lượng đơn vị qua 35 mốc thời gian (bước xuất 3 giờ, giai đoạn 3–105 giờ) được xuất thành hai video kèm khung hình đại diện tại mốc 102 giờ trong Phụ lục C.",
    ]

    # 3.4.2. Trường vận tốc dòng chảy và lưu lượng đơn vị tại đồng bằng Tuy Hòa
    sec_3_4_2_before = [
        f"Tại khu vực đồng bằng Tuy Hòa ở thời điểm 102 giờ, Hình {F_HYDRO_DEPTH} trình bày trường độ lớn vận tốc |U| kèm vectơ hướng chảy (Hình {F_HYDRO_DEPTH}a), trường lưu lượng đơn vị q = h · |U| (Hình {F_HYDRO_DEPTH}b) và bản đồ phân cấp 6 cấp độ sâu ngập lụt (Hình {F_HYDRO_DEPTH}c). Các thông số thủy lực thống kê theo ba vùng địa hình – dòng chảy được tổng hợp tại Bảng {T_REGIME}.",
    ]

    regime_rows = [
        ["Phân vùng dòng chảy (t ≈ 102 giờ)", "Diện tích (km²)", "Độ sâu trung bình CENTRAL (m)", "Vận tốc trung vị |U| (m/s)", "Phân vị 95% |U| (m/s)", "Lưu lượng đơn vị trung bình q BASE / CENTRAL (m²/s)"],
        ["Lòng sông đào hạ (>\u00a01\u00a0cm, 17.373 ô)", "15,64", "5,23", "0,90", "2,90", "6,175 / 6,735 (+9,07%)"],
        ["Đồng bằng ngập thấp (nền <\u00a025\u00a0m)", "307,68", "2,47", "0,03", "0,79", "0,453 / 0,451 (−0,44%)"],
        ["Sườn dốc thượng lưu (nền ≥\u00a025\u00a0m)", "224,77", "1,67", "0,77", "5,47", "1,788 / 1,784 (−0,22%)"],
        ["Toàn miền đất ngập (h\u00a0>\u00a00,3\u00a0m)", "532,45", "2,13", "0,06", "3,81", "1,017 / 1,014 (−0,30%)"],
    ]

    sec_3_4_2_after = [
        f"Kết quả trên Hình {F_HYDRO_DEPTH}a–b và Bảng {T_REGIME} cho thấy sự chênh lệch lớn về chế độ dòng chảy giữa lòng dẫn chính và vùng bãi bồi. Trên 15,64 km² lòng dẫn đã đào hạ (17.373 ô), nước chảy tập trung theo hướng Tây – Đông qua đập Đồng Cam ra cửa Đà Diễn và dọc sông Bàn Thạch ra cửa Đà Nông với độ sâu trung bình 5,23 m, vận tốc trung vị đạt 0,90 m/s và phân vị 95% đạt 2,90 m/s (cục bộ vượt 2,2 m/s tại các đoạn thu hẹp sau đập và cổ chai cửa sông). Nhờ mở sâu tiết diện ướt cục bộ, lưu lượng đơn vị trung bình trên các ô lòng dẫn đạt 6,735 m²/s ở CENTRAL, tăng +9,07% so với mức 6,175 m²/s của BASE và cao gấp gần 15 lần mức 0,451 m²/s trên 307,68 km² đồng bằng ngập thấp; lưu ý rằng q = h · |U| (m²/s) là cường độ lưu lượng trên mỗi mét bề rộng ô lưới chứ chưa phải tổng lưu lượng mặt cắt Q (m³/s). Chênh lệch giữa vận tốc trung bình số học 0,999 m/s trong Bảng {T_MILE9} và vận tốc trung vị 0,90 m/s trong Bảng {T_REGIME} cho thấy phân bố vận tốc lòng sông lệch phải: một tỷ lệ nhỏ ô tại các đoạn dốc và cửa thoát có tốc độ cao (phân vị 95% đạt 2,90 m/s) làm giá trị trung bình lớn hơn trung vị.",
        "Trái ngược với trục sông chính, trên 307,68 km² đồng bằng ngập thấp (nền địa hình dưới 25 m), nước ngập sâu (trung bình 2,47 m) nhưng chảy chậm với vận tốc trung vị chỉ 0,03 m/s (phân vị 95% là 0,79 m/s), trong khi vùng sườn dốc thượng lưu (224,77 km², nền từ 25 m trở lên) có độ sâu nông hơn (1,67 m) nhưng dòng chảy mặt xiết theo sườn núi (phân vị 95% đạt 5,47 m/s). Tình trạng ứ nước trên đồng bằng Tuy Hòa xảy ra đồng thời do độ dốc nền nhỏ (< 2°), sức cản lớp phủ ruộng lúa – dân cư và sự cản trở thoát lũ của đê bao, nền Quốc lộ 1A, đường sắt Bắc – Nam cùng dải cồn cát ven biển.",
    ]

    # 3.4.3. Bản đồ phân cấp 6 cấp độ sâu ngập lụt tại thời điểm 102 giờ
    sec_3_4_3_before = [
        f"Bản đồ phân cấp 6 cấp độ sâu ngập lụt trên đất liền tại đồng bằng Tuy Hòa ở mốc 102 giờ (06:00 ngày 30/11/2021, ứng với cảnh ảnh Sentinel-1A 05:36 trên nhánh lũ lên, lọc WF ≤ 0,5 và h > 0,3 m) được trình bày trên Hình {F_HYDRO_DEPTH}c, thể hiện mức độ ngập tăng dần từ rìa gò đồi chân núi xuống các cánh đồng trũng ven sông Ba, sông Bàn Thạch và khu vực ven biển Đông Hòa – Tuy Hòa. Diện tích từng cấp độ sâu của hai kịch bản BASE và CENTRAL được thống kê trong Bảng {T_DEPTH6}.",
    ]

    tab_depth_6classes = [
        ["Cấp độ sâu ngập (t ≈ 102 giờ)", "Diện tích BASE (km²)", "Diện tích CENTRAL (km²)", "Tỷ trọng CENTRAL (%)", "Khu vực phân bố chính"],
        ["Từ 0,3 m đến 0,5 m", "88,16", "88,68", "16,65", "Dải chuyển tiếp rìa gò đồi và nền cao ven đô thị"],
        ["Từ 0,5 m đến 1,0 m", "138,01", "135,90", "25,52", "Cánh đồng bậc cao, khu dân cư ven quốc lộ, thị trấn"],
        ["Từ 1,0 m đến 2,0 m", "128,31", "126,71", "23,80", "Đồng lúa Phú Hòa, Tây Hòa, Đông Hòa và TP. Tuy Hòa"],
        ["Từ 2,0 m đến 3,0 m", "69,92", "69,24", "13,00", "Ruộng trũng thấp hai bên bãi bồi sông Ba, Bàn Thạch"],
        ["Từ 3,0 m đến 5,0 m", "64,42", "63,67", "11,96", "Bồn trũng cổ sát sông và hạ lưu sông Kỳ Lộ – Tuy An"],
        ["Ngập rất sâu trên 5,0\u00a0m", "48,62", "48,26", "9,06", "Thung lũng hẹp dồn nước thượng lưu và sát bờ sông"],
        ["Tổng cộng đất ngập (h > 0,3 m)", "537,44", "532,45", "100,00", "Giảm 4,99 km² ngập tràn bãi ở CENTRAL (làm tròn 0,01 km²)"],
    ]

    sec_3_4_3_after = [
        f"Số liệu Bảng {T_DEPTH6} và phân bố trên Hình {F_HYDRO_DEPTH}c cho thấy diện tích ngập tại hạ lưu Phú Yên tập trung chủ yếu ở các cấp trung bình và sâu. Hai cấp độ sâu phổ biến nhất là 0,5–1,0 m (135,90 km², chiếm 25,52%) và 1,0–2,0 m (126,71 km², chiếm 23,80%), phân bố rộng trên các cánh đồng lúa và khu dân cư ven trục giao thông chính tại Phú Hòa, Tây Hòa, Đông Hòa và TP. Tuy Hòa. Toàn bộ nhóm ngập sâu trên 1,0 m đạt 307,87 km² (chiếm 57,82% tổng diện tích đất ngập), trong đó các vùng ngập từ 3,0–5,0 m (63,67 km², 11,96%) và trên 5,0 m (48,26 km², 9,06%) tập trung tại các bồn trũng cổ ven sông Ba, dải trũng hạ lưu Kỳ Lộ – Tuy An và các thung lũng hẹp thượng nguồn.",
        f"So sánh hai kịch bản trên Bảng {T_DEPTH6}, phương án đào lòng dẫn CENTRAL làm giảm diện tích ở cả năm cấp độ sâu từ 0,5 m trở lên, giảm nhiều nhất tại hai cấp 0,5–1,0 m (−2,11 km², từ 138,01 xuống 135,90 km²) và 1,0–2,0 m (−1,60 km², từ 128,31 xuống 126,71 km²), tiếp theo là cấp 3,0–5,0 m (−0,75 km²), 2,0–3,0 m (−0,68 km²) và trên 5,0 m (−0,36 km²). Ngược lại, cấp nông nhất 0,3–0,5 m tăng nhẹ +0,52 km² (từ 88,16 lên 88,68 km²), do khi mực nước lũ trên bãi bồi hạ thấp 10–25 cm, phần diện tích hạ từ cấp 0,5–1,0 m xuống cấp 0,3–0,5 m lớn hơn phần diện tích rìa nông rút xuống dưới ngưỡng 0,3 m.",
    ]

    # 3.4.4 (Tùy chọn cho bản hỏi thầy Cường)
    if include_exposure:
        sec_3_4_4_part1 = [
            f"Để thống kê diện tích dân cư, sản xuất nông nghiệp bị ngập và lập bản đồ phân vùng cảnh báo, đồ án chồng xếp trường độ sâu ngập h và lưu lượng đơn vị q lúc 102 giờ với lớp đất xây dựng dân cư, đất canh tác nông nghiệp (WorldCover 2021) và bản đồ ranh giới hành chính tỉnh Phú Yên. Diện tích hai nhóm đất này chịu ngập trên toàn khung (trước khi lọc mặt nạ WF ≤ 0,5) giữa BASE và CENTRAL được trình bày tại Bảng {T_EXP_LULC}, còn phân bố không gian chi tiết tại đồng bằng Tuy Hòa được thể hiện trên Hình {F_EXP_MAP}.",
        ]
        tab_exposure_lulc = [
            ["Nhóm đất sử dụng (h > 0,3 m)", "Diện tích BASE (km² / ha)", "Diện tích CENTRAL (km² / ha)", "Chênh lệch (km² / ha)"],
            ["Đất xây dựng khu dân cư – đô thị", "12,43 (1.242,7)", "12,39 (1.239,2)", "−0,04 (−3,5)"],
            ["Đất canh tác nông nghiệp", "229,38 (22.938,4)", "225,07 (22.507,3)", "−4,31 (−431,2)"],
        ]
        sec_3_4_4_mid = [
            f"Theo Bảng {T_EXP_LULC} và Hình {F_EXP_MAP}, trong phương án CENTRAL diện tích đất canh tác nông nghiệp bị ngập giảm 431,2 ha (−1,88%, từ 22.938,4 xuống 22.507,3 ha), chiếm 86% tổng phần diện tích ngập tràn bãi được cắt giảm nhờ đào lòng sông, do các dải giảm ngập tập trung trên vùng ruộng lúa ven hai bờ sông Ba thuộc Tây Hòa và Phú Hòa. Trong khi đó, đất xây dựng khu dân cư – đô thị chỉ giảm nhẹ 3,5 ha (từ 1.242,7 xuống 1.239,2 ha) do phần lớn cụm đô thị nằm gần cửa biển Tuy Hòa – Đông Hòa và các thị trấn dọc Quốc lộ 1A có nền cao hoặc chịu ảnh hưởng dềnh nước vùng cửa biển. Thống kê trên mặt nạ đất liền (WF ≤ 0,5) tại 8 huyện, thị xã, thành phố trong khung miền tính được biểu diễn trên Hình {F_EXP_CHART} và tổng hợp trong Bảng {T_EXP_DIST}.",
        ]
        tab_district_exposure = [
            ["Đơn vị hành chính", "Tổng đất ngập (km² / %)", "Dân cư ngập (ha / %)", "Dân cư > 1 m (ha)", "Cây trồng ngập (ha / %)", "Cây trồng > 1 m (ha)"],
            ["Huyện Tây Hòa", "110,24 (17,8%)", "71,5 (5,3%)", "10,0", "5.211,2 (42,6%)", "2.210,3"],
            ["Huyện Tuy An", "70,76 (18,6%)", "233,8 (15,6%)", "109,1", "3.359,7 (59,3%)", "2.858,4"],
            ["TX. Đông Hòa", "69,51 (27,7%)", "198,7 (11,2%)", "35,5", "4.159,3 (67,9%)", "2.166,6"],
            ["Huyện Sông Hinh", "67,04 (15,6%)", "31,9 (8,2%)", "10,1", "1.098,6 (17,6%)", "717,2"],
            ["Huyện Sơn Hòa", "60,96 (8,5%)", "39,2 (5,8%)", "11,9", "1.309,6 (9,6%)", "637,3"],
            ["Huyện Phú Hòa", "55,53 (22,2%)", "96,5 (8,1%)", "25,7", "3.568,6 (48,0%)", "2.027,2"],
            ["Huyện Đồng Xuân", "49,48 (22,2%)", "194,7 (60,2%)", "179,1", "1.517,5 (59,9%)", "1.372,4"],
            ["TP. Tuy Hòa", "35,64 (33,4%)", "337,7 (17,5%)", "115,3", "2.072,6 (84,1%)", "1.389,2"],
            ["Rìa khung (giáp ranh)", "13,28", "28,0", "11,1", "157,5", "76,5"],
            ["Toàn miền đất liền*", "532,45", "1.232,1*", "507,7", "22.454,4*", "13.455,3"],
        ]
        sec_3_4_4_part2 = [
            f"Lưu ý về quy ước dấu sao (*) giữa Bảng {T_EXP_LULC} và Bảng {T_EXP_DIST}–{T_WARN_4}: trong khi Bảng {T_EXP_LULC} thống kê toàn khung không lọc mặt nước (1.239,2 ha dân cư và 22.507,3 ha cây trồng; hiệu số −431,2 ha cây trồng tính trực tiếp trước làm tròn 0,1 ha), Bảng {T_EXP_DIST} và Bảng {T_WARN_4} thống kê chặt trên mặt nạ đất liền WF ≤ 0,5 và cộng tổng trực tiếp trên mảng phân số 10 m trước khi làm tròn 0,1 ha từng dòng (đạt 1.232,1* ha dân cư và 22.454,4* ha cây trồng, loại trừ 7,1 ha ô ven bờ và 52,9 ha ô ruộng giao lạch nước có WF > 0,5; riêng hàng Cấp 3–4 ở Bảng {T_WARN_4} ghi đúng tổng cộng hai dòng làm tròn 235,4 + 280,6 = 516,0 ha). Trong đó, 8 địa phương thuộc tỉnh Phú Yên chiếm 519,17 km² đất ngập (1.204,2 ha dân cư và 22.296,9 ha cây trồng), còn hàng Rìa khung (13,28 km²) gộp phần diện tích nhỏ thuộc rìa Nam TX. Sông Cầu (0,11 km²) và các dải biên giáp tỉnh Gia Lai, Đắk Lắk, Khánh Hòa nằm bên trong khung vuông 63 × 63 km.",
            f"Hình {F_EXP_CHART} và Bảng {T_EXP_DIST} cho thấy sự khác biệt giữa diện tích ngập tuyệt đối và tỷ lệ ngập tương đối theo quỹ đất từng huyện. Về khu dân cư, TP. Tuy Hòa có diện tích ngập lớn nhất với 337,7 ha (17,5% quỹ đất xây dựng), tiếp theo là Tuy An (233,8 ha) và TX. Đông Hòa (198,7 ha); tuy nhiên, huyện Đồng Xuân có tỷ lệ đất dân cư bị ngập cao nhất với 194,7 ha, chiếm 60,2% quỹ đất xây dựng toàn huyện trong miền tính, trong đó 179,1 ha (92,0%) bị ngập sâu trên 1,0 m do khu dân cư phân bố dọc thung lũng hẹp sông Kỳ Lộ [24]. Về sản xuất nông nghiệp, bốn địa phương có diện tích lúa và hoa màu ngập lớn nhất gồm Tây Hòa (5.211,2 ha), TX. Đông Hòa (4.159,3 ha), Phú Hòa (3.568,6 ha) và Tuy An (3.359,7 ha), chiếm 73,1% tổng diện tích cây trồng bị ngập trong 8 địa phương; riêng TP. Tuy Hòa có 84,1% diện tích đất canh tác bị ngập. Kết hợp chiều sâu ngập h và lưu lượng đơn vị q = h · |U|, bản đồ phân vùng bốn cấp cảnh báo nguy hiểm lũ lụt tại đồng bằng Tuy Hòa được trình bày trên Hình {F_WARN_MAP} và thống kê toàn miền trong Bảng {T_WARN_4}.",
        ]
        tab_warning_4levels = [
            ["Cấp cảnh báo lũ lụt", "Tiêu chí thủy lực (h và q)", "Diện tích (km² / %)", "Dân cư (ha)", "Cây trồng (ha)", "Khuyến nghị ứng phó thực tế"],
            ["Cấp 1 – Thấp (Xanh)", "0,3 < h ≤\u00a00,5\u00a0m và q ≤\u00a00,5\u00a0m²/s", "61,85 (11,62%)", "337,6", "3.036,1", "Theo dõi bản tin lũ; khơi thông rãnh thoát nước."],
            ["Cấp 2 – Trung bình (Vàng)", "0,5 < h ≤\u00a01,0\u00a0m hoặc 0,5 < q ≤\u00a01,0\u00a0m²/s", "117,53 (22,07%)", "378,4", "5.880,3", "Cảnh báo ngập sân nhà, úng lúa; kê cao tài sản."],
            ["Cấp 3 – Cao (Cam)", "1,0 < h ≤\u00a02,0\u00a0m hoặc 1,0 < q ≤\u00a01,5\u00a0m²/s", "121,29 (22,78%)", "235,4", "6.434,1", "Chốt chặn ngầm tràn ngập sâu; di dời nhà thấp."],
            ["Cấp 4 – Rất cao (Đỏ)", "h >\u00a02,0\u00a0m hoặc dòng xiết q >\u00a01,5\u00a0m²/s", "231,78 (43,53%)", "280,6", "7.104,0", "Sơ tán khẩn cấp hành lang sát sông trước đỉnh xả."],
            ["Tổng vùng ngập đất liền*", "Toàn bộ ô đất WF ≤\u00a00,5 có h >\u00a00,3\u00a0m", "532,45 (100,00%)", "1.232,1*", "22.454,4*", "516,0 ha dân cư và 13.538,1 ha cây trồng thuộc Cấp 3–4."],
        ]
        sec_3_4_4_part3 = [
            f"So sánh Hình {F_WARN_MAP} và Bảng {T_WARN_4} với bảng phân cấp độ sâu thuần túy (Bảng {T_DEPTH6}) cho thấy vai trò bổ sung của tiêu chí lưu lượng đơn vị q khi phân vùng cảnh báo. Trong khi diện tích ngập sâu h > 2,0 m trên toàn miền là 181,16 km² (làm tròn 0,01 km² so với tổng ba hàng sâu nhất Bảng {T_DEPTH6}), tổng diện tích thuộc Cấp 4 – Rất cao đạt 231,78 km² (chiếm 43,53% vùng ngập); phần tăng thêm 50,62 km² (56.245 ô lưới) là các vị trí có chiều sâu dưới 2,0 m nhưng vận tốc chảy xiết làm q vượt 1,5 m²/s, bao gồm 49,78 km² (55.316 ô) trên các khe suối sườn dốc thượng nguồn (nền ≥ 25 m) và 0,84 km² (929 ô) dọc hai hành lang bờ sông trên đồng bằng thấp (nền < 25 m). Xét trên 56.245 ô này ở độ phân giải lớp phủ 10 m, diện tích đất xây dựng đạt 13,59 ha (nằm trong 141 ô 30 m chiếm đa số dân cư) và đất canh tác đạt 101,15 ha (1.065 ô 30 m chiếm đa số nông nghiệp), trong đó đồng bằng thấp chiếm 3,49 ha dân cư (38 ô 30 m) và 1,30 ha canh tác (11 ô 30 m). Tính gộp Cấp 3 và Cấp 4, vùng ưu tiên ứng phó bao phủ 353,07 km² (66,31% vùng ngập), gồm 516,0 ha khu dân cư và 13.538,1 ha đất canh tác.",
        ]
    else:
        sec_3_4_4_part1 = tab_exposure_lulc = sec_3_4_4_mid = tab_district_exposure = sec_3_4_4_part2 = tab_warning_4levels = sec_3_4_4_part3 = []

    # ==================== 3.5. KIỂM CHỨNG VỚI SENTINEL-1 + NGUỒN [1] + NGUỒN [2] ====================
    sec_3_5_1_before = [
        f"Bản đồ vùng ngập trên đất liền (h > 0,3 m, WF ≤ 0,5) tại thời điểm 102 giờ của hai phương án BASE và CENTRAL được đối chiếu từng ô với mặt nạ ngập Sentinel-1A SAR chụp lúc 05:36 ngày 30/11/2021 [14] trên 2.848.260 ô hợp lệ (2.563,43 km²). Phân bố không gian các vùng khớp ngập đúng (TP), báo ngập thừa (FP) và bỏ sót ngập (FN) được trình bày trên Hình {F_SAR}, kèm các chỉ số đánh giá tại Bảng {T_SAR}.",
    ]

    tab_sar = [
        ["Chỉ tiêu đối chiếu (2.848.260 ô = 2.563,43 km²)", "Phương án BASE", "Phương án CENTRAL", "Chênh lệch"],
        ["Khớp ngập đúng – TP (km²)", "283,17", "280,33", "−2,84"],
        ["Báo ngập thừa – FP (km²)", "217,72", "215,59", "−2,13"],
        ["Bỏ sót vùng ngập – FN (km²)", "233,67", "236,51", "+2,84"],
        ["Khớp khô đúng – TN (km²)", "1.828,87", "1.831,01", "+2,13"],
        ["Chỉ số thành công tới hạn CSI / IoU (%)", "38,55", "38,27", "−0,28"],
        ["Chỉ số F1 (%)", "55,65", "55,36", "−0,29"],
        ["Độ chính xác báo ngập Precision (%)", "56,53", "56,53", "0,00"],
        ["Tỷ lệ phát hiện đúng Recall (%)", "54,79", "54,24", "−0,55"],
    ]

    sec_3_5_1_after = [
        f"Kết quả Hình {F_SAR} và Bảng {T_SAR} cho thấy hai phương án mô phỏng tái hiện được dải ngập chính dọc châu thổ Tuy Hòa, Phú Hòa, Đông Hòa, hạ lưu sông Bàn Thạch và vùng trũng Tuy An; tổng diện tích ngập trong mặt nạ đạt 500,89 km² (BASE) và 495,92 km² (CENTRAL) so với 516,84 km² trên mặt nạ SAR gốc (có sự bù trừ đáng kể giữa diện tích báo thừa FP và bỏ sót FN). Trên mặt nạ chưa lọc nhiễu địa hình, mô hình đạt F1 55,65% (BASE) và 55,36% (CENTRAL), Precision 56,53% và CSI 38,55% (BASE) và 38,27% (CENTRAL). Phần báo ngập thừa (FP màu cam trên Hình {F_SAR}b–c) xuất hiện tập trung tại nội thị TP. Tuy Hòa và các dải dân cư, vườn cây dọc đê sông Ba do tác động từ hai phía: mô hình trên lưới 30 m chưa xét hệ thống cống thoát nước đô thị, đồng thời ảnh SAR băng tần C chịu phản xạ góc đôi giữa mặt nước và tường nhà, thân cây nên dễ bỏ sót ngập bên dưới khu dân cư [1], [6], [9].",
        "Xét riêng dịch chuyển giữa BASE và CENTRAL ở quy mô từng ô lưới, việc đào hạ đáy sông làm hạ mực nước lũ nên giảm 2.370 ô báo ngập thừa (giảm 2,13 km² FP, chuyển sang khớp khô đúng TN), nhưng đồng thời khiến 3.159 ô thuộc dải rìa ngập mỏng tụt từ trên 0,3 m xuống dưới 0,3 m (chuyển 2,84 km² từ TP sang FN). Do số ô rìa chuyển từ TP sang FN (3.159 ô) nhiều hơn số ô giảm báo thừa FP (2.370 ô), chỉ số Recall giảm 0,55 điểm phần trăm và CSI giảm 0,28 điểm phần trăm trên mặt nạ SAR gốc. Điều này cho thấy trên phạm vi rộng có nhiều ô ngập nông ven rìa, các chỉ số trùng khớp nhị phân nhạy với ngưỡng cắt h > 0,3 m hơn là mức hạ mực nước trong lòng dẫn.",
    ]

    sec_3_5_1_hand_before = [
        f"Ngoài hiện tượng tán xạ góc đôi trong đô thị, nửa phía Tây của Hình {F_SAR}a còn xuất hiện nhiều cụm điểm tối rời rạc trên sườn núi dốc cao hơn mặt nước sông hàng chục mét, làm tăng sai lệch số ô bỏ sót (FN màu xanh dương). Để kiểm tra độ nhạy của các chỉ số đối chiếu SAR khi loại nhiễu bóng radar theo nguyên lý ở Mục 1.2.1 [1], [21], mặt nạ kiểm chứng được so sánh trước và sau khi lọc theo điều kiện chỉ số HAND ≤ 15 m tại Hình {F_SAR_HAND} và Bảng {T_SAR_HAND}.",
    ]

    tab_sar_hand = [
        ["Cấu hình mặt nạ SAR kiểm chứng", "Giữ lại / Bị loại (km²)", "BASE (CSI / F1 / Recall)", "CENTRAL (CSI / F1 / Recall)"],
        ["SAR Otsu gốc (chưa lọc, HAND ≥\u00a00\u00a0m)", "516,84 / 0,00 (0,00%)", "38,55% / 55,65% / 54,79%", "38,27% / 55,36% / 54,24%"],
        ["Lọc HAND ≤ 50 m (loại sườn núi rất cao)", "454,78 / 62,06 (12,01%)", "40,98% / 58,13% / 61,08%", "40,69% / 57,84% / 60,46%"],
        ["Lọc HAND ≤ 15 m (toàn miền 2.563,43 km²)", "411,30 / 105,54 (20,42%)", "42,93% / 60,07% / 66,62%", "42,63% / 59,78% / 65,92%"],
        ["Lọc HAND ≤ 15 m (đới trũng 1.301,38 km²)", "411,30 / 105,54 (20,42%)", "47,79% / 64,68% / 66,62%", "47,48% / 64,38% / 65,92%"],
    ]

    sec_3_5_1_hand_after = [
        f"Số liệu Hình {F_SAR_HAND} và Bảng {T_SAR_HAND} cho thấy ảnh hưởng của bóng địa hình trên ảnh radar tại lưu vực miền núi dốc: ngay ở chênh cao so với dòng chảy vượt 50 m, mặt nạ Otsu gốc vẫn có 62,06 km² điểm tối. Khi áp dụng ngưỡng lọc chỉ số HAND ≤ 15 m [21], 105,54 km² điểm tối trên sườn núi phía Tây (20,42% diện tích mặt nạ SAR ban đầu, tô đỏ trên Hình {F_SAR_HAND}b) được loại bỏ, giữ lại 411,30 km² mặt nạ nước trong đới địa hình thấp dọc thung lũng và bãi bồi. Đối chiếu với trường độ sâu mô phỏng cho thấy 91,28% phần diện tích bị loại bỏ (96,34 km²) ở trạng thái không ngập (h ≤ 0,3 m) trên cả hai kịch bản BASE và CENTRAL (phần 8,72% còn lại rơi vào các khe tụ thủy dốc nhỏ chưa vượt ngưỡng tích lũy 500 ô khi trích xuất mạng dòng chảy tính HAND).",
        "Khi loại bỏ các điểm tối trên sườn núi cao khỏi miền đối chiếu, chỉ số CSI toàn miền tăng thêm 4,38 điểm phần trăm lên 42,93% (BASE) và 42,63% (CENTRAL), còn Recall tăng lên 66,62% và 65,92%; riêng trong đới địa hình thấp có HAND ≤ 15 m (1.301,38 km²), CSI đạt 47,79% (BASE) và 47,48% (CENTRAL), F1 đạt 64,68% và 64,38%. Cần lưu ý mức tăng chỉ số sau lọc đến từ việc loại bỏ 105,54 km² nhiễu bóng núi trên mặt nạ SAR chứ kết quả mô phỏng không thay đổi: trên cả mặt nạ gốc lẫn sau lọc HAND, phương án BASE vẫn cao hơn CENTRAL từ 0,28 đến 0,70 điểm phần trăm ở CSI, F1 và Recall (do một số ô rìa ngập mỏng hạ xuống dưới ngưỡng 0,3 m), trong khi Precision ở đới thấp của hai kịch bản xấp xỉ nhau (62,91% ở CENTRAL so với 62,85% ở BASE).",
    ]

    # 3.5.2. Đối sánh kết quả BASE và CENTRAL với số liệu thực địa sưu tầm năm 2021
    sec_3_5_2_before = [
        f"Do ảnh vệ tinh radar chỉ phản ánh phạm vi mặt nước nhị phân mà không đo được chiều sâu và dễ sai sót trong đô thị, cả hai kịch bản BASE và CENTRAL tiếp tục được đối sánh với hai bộ số liệu thực địa sưu tầm từ các công bố về trận lũ 26–30/11/2021: thống kê diện tích ngập trên bốn địa phương đồng bằng Tuy Hòa (thành lập từ bản đồ 1:10.000 kết hợp 109 điểm GPS/RTK) của Lê Đức Hạnh và cộng sự (2022) [9], cùng 20 bản ghi cao độ vết lũ đỉnh (17 vị trí tọa độ duy nhất) dọc bờ Nam hạ lưu sông Ba do Lương Hữu Dũng và cộng sự (2024) [8] công bố. Toàn bộ số liệu đối sánh theo đơn vị hành chính trong Bảng {T_LIT} và tương quan mực nước được minh họa trên Hình {F_LIT}.",
    ]

    tab_lit = [
        ["Tiêu chí / Đơn vị đối sánh", "Thực địa sưu tầm ([8], [9])", "Mô phỏng BASE (102h)", "Mô phỏng CENTRAL (102h)"],
        ["1. Huyện Tây Hòa [9] (hạng 1)", "127,04 km²", "112,80 km²", "110,24 km²"],
        ["2. TX. Đông Hòa [9] (hạng 2)", "89,38 km²", "70,01 km²", "69,51 km²"],
        ["3. Huyện Phú Hòa [9] (hạng 3)", "66,72 km²", "57,10 km²", "55,53 km²"],
        ["4. TP. Tuy Hòa [9] (hạng 4)", "27,08 km²", "35,68 km²", "35,64 km²"],
        ["Tổng 4 địa phương ĐB. Tuy Hòa [9]", "310,22 km² (đỉnh, h\u00a0>\u00a00\u00a0m)", "275,58 km² (h\u00a0>\u00a00,3\u00a0m)", "270,93 km² (h\u00a0>\u00a00,3\u00a0m)"],
        ["Phân bố cấp độ sâu ngập\u00a0[9]", "Phổ biến 1–3 m; sâu 4–6 m", "Phổ biến 0,5–2 m; sâu 3–5 m", "Giảm ngập bãi tràn 4,65 km²"],
        ["Xu thế 20 vết lũ sông Ba (17 tọa độ duy nhất) [8]", "Z_thực đo hạ từ 17,60 về 4,08 m", "Bias −2,06 m; MAE 2,69 m; R\u00a0=\u00a00,859 (19\u00a0ĐB: Bias −2,50 m; RMSE 2,61 m; R\u00a0=\u00a00,984)", "Bias −2,08 m; MAE 2,70 m; R\u00a0=\u00a00,858 (19\u00a0ĐB: Bias −2,52 m; RMSE 2,63 m; R\u00a0=\u00a00,984)"],
    ]

    sec_3_5_2_after = [
        f"Từ số liệu ở Bảng {T_LIT} và Hình {F_LIT} có thể rút ra bốn nhận xét:",
        ("BOLD_PREFIX", "Thứ nhất, so sánh quy mô và thứ tự diện tích ngập cấp huyện với tài liệu [9]: ", "Cả hai phương án BASE và CENTRAL đều giữ đúng thứ tự xếp hạng diện tích ngập ở cả bốn địa phương đồng bằng Tuy Hòa (Tây Hòa đứng đầu, tiếp đến Đông Hòa, Phú Hòa và TP. Tuy Hòa). Tổng diện tích ngập bốn địa phương tại mốc 102 giờ (ngưỡng h > 0,3 m) đạt 275,58 km² ở BASE và 270,93 km² ở CENTRAL (giảm 4,65 km² nhờ đào lòng dẫn, tương ứng 88,8% và 87,3% con số 310,22 km² của [9]). Tổng diện tích mô phỏng thấp hơn số liệu [9] từ 34,64 km² (BASE) đến 39,29 km² (CENTRAL) (riêng ba địa phương ngoài TP. Tuy Hòa thấp hơn từ 43,23 đến 47,86 km² trước khi bù trừ phần chênh dương ở TP. Tuy Hòa), phù hợp với thực tế là thống kê [9] nội suy đường bao đỉnh lũ cho mọi độ sâu h > 0 m, còn mô phỏng trích tại mốc 102 giờ trên nhánh lũ lên với ngưỡng lọc h > 0,3 m. Về phân bố độ sâu ngập, mô phỏng cho mức ngập phổ biến 0,5–3,0 m trên đồng lúa hai bờ sông Ba, các ổ ngập sâu 3,0–5,0 m tập trung ở Tây Hòa, Đông Hòa và vùng sát cửa Đà Diễn ngập nông hơn (1–2 m), phù hợp với ghi nhận của [9]."),
        ("BOLD_PREFIX", "Thứ hai, nguyên nhân diện tích ngập mô phỏng tại TP. Tuy Hòa cao hơn [9] (+8,56 km²): ", "Khác với ba địa phương còn lại, diện tích ngập mô phỏng tại TP. Tuy Hòa lớn hơn số liệu công bố [9] khoảng 8,56 km² (35,64 so với 27,08 km² ở CENTRAL) do tác động đồng thời của ba yếu tố: (i) mạng lưới cống thoát nước mưa đô thị và cống khẩu độ nhỏ qua nền Quốc lộ 1A chưa được thể hiện trên DEM 30 m nên nước mưa nội vùng thoát chậm; (ii) cao độ mặt đất đô thị trên Copernicus DEM chịu ảnh hưởng sai số dương của mái công trình [6] tạo thành một số vùng trũng giữ nước cục bộ; và (iii) bản đồ [9] kết hợp ảnh Sentinel-1 nên dễ sót các dải ngập nông xen kẽ trong khu dân cư do tán xạ góc đôi."),
        ("BOLD_PREFIX", "Thứ ba, kiểm chứng xu thế dốc mặt nước với 20 bản ghi vết lũ (17 tọa độ duy nhất) dọc bờ Nam sông Ba [8]: ", f"Trên Hình {F_LIT}b, ở mốc 102 giờ, đối chiếu trên toàn tập 20 bản ghi (17 vị trí tọa độ duy nhất do có 3 cặp trùng 5–7, 6–8, 11–14 khi làm tròn 0,01°) cho thấy phương án CENTRAL có độ lệch tuyệt đối lớn hơn BASE không đáng kể với Bias = −2,08 m, MAE = 2,70 m, RMSE = 2,92 m và R = 0,858 (riêng trên 17 tọa độ duy nhất đạt Bias = −1,99 m, MAE = 2,73 m, RMSE = 2,97 m, R = 0,847). Điểm lệch dương lớn là Điểm 20 ven biển Đông Hòa: do tọa độ làm tròn rơi trúng đỉnh đụn cát có cao độ Copernicus DEM 13,47 m (trung vị mực nước dòng tràn trong cửa sổ 31 × 31 ô là 11,86 m so với vết lũ 5,62 m). Khi tách riêng điểm lệch tọa độ này, 19 điểm đồng bằng đạt Bias = −2,52 m, MAE = 2,52 m, RMSE = 2,63 m và tương quan xu thế R = 0,984 (16 tọa độ duy nhất đồng bằng đạt Bias = −2,51 m, RMSE = 2,63 m, R = 0,983). Kiểm tra độ nhạy theo kích thước cửa sổ từ 15 × 15 (±210 m) đến 41 × 41 ô (±600 m, bao phủ sai số làm tròn tọa độ ±550 m) xác nhận các chỉ số ổn định cao (Bias từ −2,45 đến −2,54 m; RMSE 2,54–2,63 m; R 0,983–0,986). Như vậy, tương quan cao R = 0,984 phản ánh sự phù hợp về xu thế hạ dốc mặt nước dọc tuyến nhưng chưa thể hiện độ chính xác cao về cao độ đỉnh lũ, bởi giá trị Bias = −2,52 m phản ánh trực tiếp hai nguyên nhân: mốc 102 giờ (06:00 ngày 30/11, lưu lượng Sông Ba Hạ 5.000 m³/s) đang nằm trên nhánh lũ lên trước đỉnh xả thực tế 9.400 m³/s chiều cùng ngày [23], cộng với khả năng tồn tại chênh lệch mốc cao độ đứng giữa EGM2008 của DEM và hệ độ cao Quốc gia của vết lũ."),
        ("BOLD_PREFIX", "Thứ tư, mức hạ mực nước dọc sông và ảnh hưởng của ngưỡng lọc mẫu tại rìa bãi bồi: ", "Trên 11 điểm vết lũ nằm dọc dải thoát lũ chính bờ Nam sông Ba (gồm các điểm 2, 3, 4, 5, 6, 7, 8, 10, 15, 18 và 19), phương án CENTRAL hạ cao độ mặt nước từ 3 đến 14 cm (−0,030 đến −0,139 m) so với BASE khi lòng dẫn được mở sâu. Riêng tại ba điểm sát rìa bãi bồi (điểm 1, 12 và 17), trung vị mực nước tính riêng trên các ô có h > 0,1 m của CENTRAL lại cao hơn BASE từ 0,056 đến 0,253 m; tuy nhiên, khi kiểm tra trên cùng tập ô ngập chung của cả hai kịch bản trong cửa sổ 31 × 31 ô, đa số ô vẫn có mực nước hạ (Δη < 0 chiếm 62,0% tại điểm 1, 91,2% tại điểm 12 và 58,7% tại điểm 17, với trung vị Δη lần lượt là −0,001 m, −0,107 m và −0,180 m). Hiện tượng trung vị mực nước CENTRAL cao hơn BASE ở ba điểm này xảy ra do khi mực nước hạ xuống, các ô trũng ven rìa tụt xuống dưới ngưỡng 0,1 m và bị loại khỏi tập tính trung vị, làm trung vị dịch sang nhóm ô nền cao hơn còn giữ nước tràn."),
    ]

    # 3.5.3. Thảo luận khoa học và nguồn bất định của mô hình
    sec_3_5_3 = [
        ("BOLD_PREFIX", "Tương quan thể tích lòng dẫn đào hạ và biên độ giảm ngập: ", "Xét cân bằng thể tích toàn miền, phần dung tích lòng dẫn đào thêm trong phương án CENTRAL (10,20 triệu m³) mới bằng khoảng 0,87% (< 1%) tổng thể tích nước ngập trên đất liền ở mốc 102 giờ (1.173,18 triệu m³, lớn gấp 115 lần), do độ sâu tính từ biến thể HydroMT theo Q_mean chỉ là ước lượng cận dưới sơ bộ. Tỷ lệ chênh lệch này cho thấy nguyên nhân việc đào hạ lòng sông trên DEM không làm giảm mạnh tổng diện tích ngập của một đợt lũ lớn (diện tích đất ngập toàn miền giảm 0,93%, chỉ số trùng khớp nhị phân SAR giữa hai kịch bản xấp xỉ nhau), nhưng vẫn cải thiện khả năng dẫn lũ dọc tuyến sông chính: lưu lượng đơn vị trung bình trên các ô lòng dẫn đào hạ tăng +9,07%, mực nước ven sông hạ thấp 10–25 cm và diện tích các cấp ngập từ 0,5 m trở lên ngoài bãi bồi giảm tương ứng."),
        ("BOLD_PREFIX", "So sánh với các nghiên cứu trước và vai trò của đối chứng đa nguồn: ", "So với mô hình HEC-RAS 1D/2D sử dụng 59 mặt cắt sông đo đạc thực địa của Lương Hữu Dũng và cộng sự (2024) [8] hay bản đồ ngập 1:10.000 của Lê Đức Hạnh và cộng sự (2022) [9], hướng mô phỏng nước nông hai chiều trên GPU từ dữ liệu mở kết hợp số liệu công bố bổ sung thêm khả năng tính toán diễn biến ngập qua 35 mốc thời gian kèm trường vận tốc và lưu lượng đơn vị trên toàn đồng bằng khi chưa có bình đồ đo sâu toàn tuyến, đồng thời cho kết quả phù hợp về xu thế phân bố không gian với số liệu thực địa. Ngoài ra, quá trình kiểm chứng cũng cho thấy mỗi nguồn dữ liệu đối chứng đều có hạn chế riêng (ảnh SAR tự xử lý bị nhiễu bóng sườn núi và tán xạ góc đôi trong khu dân cư [1], [6]; bộ 20 bản ghi vết lũ có 17 tọa độ duy nhất bị làm tròn đến 0,01°), do đó cần kết hợp đối chiếu chéo nhiều nguồn độc lập khi đánh giá mô hình."),
        ("BOLD_PREFIX", "Các hạn chế và nguồn sai số chính của mô hình: ", "Kết quả mô phỏng còn chịu ảnh hưởng của bốn nhóm giả thiết và sai số đầu vào cần lưu ý. Thứ nhất, độ sâu 41 đoạn sông mới là ước lượng cận dưới sơ bộ từ Q_mean do chưa có mặt cắt đo sâu thực địa [8]. Thứ hai, dải nhân hệ số nhám đồng bằng hạ du ×1,5 đang áp cho cả 339.331 ô mặt nước mã 80 (gồm 3.796 ô đào hạ có n = 0,0495 s/m¹/³), đồng thời 25,30 km² (0,64%) đất trống mã 60 được gán chung n = 0,033 s/m¹/³. Thứ ba, chuỗi mưa ERA5 lấy trung bình từ 16 nút với hệ số nhân ×2,0 chưa phản ánh phân bố mưa theo địa hình, còn tổn thất thấm trong đợt chạy rất nhỏ (< 0,01% lượng mưa) dựa trên giả thiết đất bão hòa [23] thay vì dùng trực tiếp lớp IL/CL GIS và đo ẩm đất thực tế. Thứ tư, bản đồ 102 giờ mới phản ánh trạng thái trên nhánh lũ lên trước đỉnh xả 9.400 m³/s chiều 30/11 [23]; mô hình chưa xét dao động triều vùng cửa biển, hệ thống cống nội thị Tuy Hòa – Quốc lộ 1A và độ lệch giữa mốc cao độ EGM2008 của DEM với hệ độ cao Hòn Dấu của vết lũ."),
    ]

    # ==================== 3.6. KẾT QUẢ XÂY DỰNG CƠ SỞ DỮ LIỆU ĐỊA LÝ (GEODATABASE) TÍCH HỢP ====================
    sec_3_6_1_p1 = [
        f"Sau khi hoàn tất mô phỏng thủy động lực hai chiều bằng mô hình BG_Flood và kiểm chứng đa nguồn, toàn bộ dữ liệu đầu vào, kết quả mô phỏng, dữ liệu kiểm chứng cùng các bảng thống kê tổng hợp được tổ chức vào Cơ sở dữ liệu địa lý (GeoDatabase) trên nền tảng QGIS 3.44 [2]. Kho dữ liệu được chia thành bốn nhóm lớp chuyên đề (địa hình – mặt đệm, mạng sông – biên thủy văn, kết quả mô phỏng ngập và lớp kiểm chứng – hành chính) theo chuẩn mở OGC GeoPackage (.gpkg) kèm phần mở rộng siêu dữ liệu chuẩn ISO 19115. Sơ đồ mô hình dữ liệu logic – quan hệ thực thể (UML/ERD) gồm bốn nhóm lớp dữ liệu, ba quan hệ liên bảng và bốn khung nhìn SQL được trình bày trên Hình {F_GDB_ARCH}.",
    ]
    sec_3_6_1_p2 = [
        f"Về cấu trúc lưu trữ, tệp OGC GeoPackage (PhuYen_Flood_BGFlood_2021.gpkg, 388,0\u00a0KB) lưu 8 lớp vector R-tree, 4 bảng khóa chính (INTEGER PRIMARY KEY), 4 SQL Views và siêu dữ liệu ISO 19115. Dự án QGIS 3.44 (PhuYen_Flood_BGFlood_2021.qgz, 43,4\u00a0KB; tổng kho 103,13\u00a0MB) liên kết tương đối với 19 GeoTIFF 30\u00a0m DEFLATE (102,71\u00a0MB), giữ nguyên định dạng số thực 32 bit cho các lớp mảng tính toán và phục vụ truy vấn không gian, SQL (Bảng {T_GDB_SCHEMA}).",
    ]

    gdb_g3_desc = (
        "• 8 lớp Raster 102h: Độ sâu BASE và CENTRAL, bản đồ 6 cấp độ sâu, vận tốc |U|, lưu lượng đơn vị q, chênh lệch Δh, Δη và mức hạ đáy δz.\n"
        "• 1 bảng chuỗi thời gian: 35 mốc (3–105h) cho BASE và CENTRAL (kèm diện tích dân cư – cây trồng ngập)."
        if include_exposure
        else "• 8 lớp Raster 102h: Độ sâu BASE và CENTRAL, bản đồ 6 cấp độ sâu, vận tốc |U|, lưu lượng đơn vị q, chênh lệch Δh, Δη và mức hạ đáy δz.\n"
        "• 1 bảng chuỗi thời gian: 35 mốc (3–105h) cho cả BASE và CENTRAL."
    )
    gdb_g4_desc = (
        "• 2 lớp Raster SAR: Mặt nạ Sentinel-1A SAR gốc và sau lọc HAND ≤ 15\u00a0m.\n"
        "• 3 lớp Vector: 20 vết lũ (17 tọa độ), 9 huyện Phú Yên (kèm thống kê ngập, dân cư và cây trồng 102h), ranh giới 5 huyện hạ lưu.\n"
        "• 1 bảng danh mục QC 19 raster + 4 SQL Views (2 không gian) + ISO 19115."
        if include_exposure
        else "• 2 lớp Raster SAR: Mặt nạ Sentinel-1A SAR gốc và sau lọc HAND ≤ 15\u00a0m.\n"
        "• 3 lớp Vector: 20 vết lũ (17 tọa độ), 9 huyện Phú Yên kèm thống kê ngập 102h, ranh giới 5 huyện hạ lưu.\n"
        "• 1 bảng danh mục QC 19 raster + 4 SQL Views (2 không gian) + ISO 19115."
    )

    tab_geodatabase_schema = [
        ["Nhóm dữ liệu (Layer Group)", "Thành phần lớp / bảng dữ liệu chuẩn hóa", "Định dạng và hệ quy chiếu", "Quy mô / dải giá trị thực tế", "Kết quả kiểm định (QC) và dung lượng"],
        [
            "Nhóm 1\nĐịa hình và\nmặt đệm\n30\u00a0m",
            "• 9 lớp Raster: DEM gốc (BASE), DEM hiệu chỉnh (CENTRAL), độ dốc, HAND 30\u00a0m, WorldCover 2021, WF, Manning n, thấm tham chiếu IL và CL.\n• 1 bảng tra cứu: Quy đổi 8 mã lớp phủ sang Manning n và IL/CL.",
            "GeoTIFF 30\u00a0m (Float32 / UInt8) và Bảng SQLite (khóa chính);\nWGS 84 / UTM 49N (EPSG:32649)",
            "2.100 × 2.100 ô (4,41 triệu ô); DEM −3,00 đến 1.449,03\u00a0m; độ dốc 0–56,08°; HAND 0–614,27\u00a0m; n 0,033–0,150; bảng tra cứu 8 dòng.",
            "8/9 raster: 0 ô NoData, 0 NaN; HAND lọc 874.556 ô NoData mặt nước/biển; đồng bộ gốc và tâm ô 30\u00a0m; 42,62\u00a0MB.",
        ],
        [
            "Nhóm 2\nMạng sông và\nbiên thủy văn",
            "• 5 lớp Vector: 41 đoạn sông lớn B1 (kèm thông số hình học, độ sâu đào, Δh, Δη), 4 công trình (khóa đập Đồng Cam), 4 hộp nguồn xả, 16 nút ERA5, khung 63 × 63\u00a0km.\n• 1 bảng chuỗi giờ: Lưu lượng Q(t) 4 sông và mưa ERA5 (×2,0).",
            "OGC GeoPackage (LineString, Point, Polygon) và Bảng SQLite (khóa chính);\nWGS 84 / UTM 49N (EPSG:32649)",
            "66 đối tượng vector (41 đoạn = 102,82\u00a0km; 187 ô khóa đập); bảng biên 106 bản ghi (0–105h; tổng mưa 344,71\u00a0mm).",
            "0 lỗi hình học, 0 đối tượng rỗng/NULL; 5 chỉ mục không gian R-tree hợp lệ; lưu gọn trong .gpkg.",
        ],
        [
            "Nhóm 3\nKết quả\nBG_Flood",
            gdb_g3_desc,
            "GeoTIFF 30\u00a0m (Float32 / UInt8) và Bảng SQLite (khóa chính);\nWGS 84 / UTM 49N (EPSG:32649)",
            "4,41 triệu ô/lớp; h từ 0 đến 33,67\u00a0m; 6 cấp độ sâu; Δh −2,25 đến +2,20\u00a0m; Δη −2,25 đến +1,68\u00a0m; δz 0–1,647\u00a0m; bảng 70 bản ghi.",
            "8/8 raster: 0 ô NoData, 0 NaN; đồng bộ gốc và tâm ô 30\u00a0m; dung lượng 59,45\u00a0MB.",
        ],
        [
            "Nhóm 4\nKiểm chứng và\nphân tích vùng",
            gdb_g4_desc,
            "GeoTIFF 30\u00a0m (UInt8) và OGC GeoPackage (Point, MultiPolygon) + ISO 19115;\nWGS 84 / UTM 49N (EPSG:32649)",
            "SAR gốc 516,84\u00a0km²; sau HAND ≤ 15\u00a0m giữ 411,30\u00a0km² (loại 105,54\u00a0km²); 30 đối tượng vector; 19 hồ sơ QC; 4 SQL Views.",
            "0 lỗi hình học; 3 chỉ mục R-tree; SAR ghi rõ 733.507 ô ngoài dải quét; 2 raster 0,63\u00a0MB + .gpkg 388,0\u00a0KB.",
        ],
        [
            "Tổng hợp toàn\nkho dữ liệu",
            "19 lớp Raster GeoTIFF 30\u00a0m + 8 lớp Vector + 4 bảng thuộc tính (khóa chính) + 4 khung nhìn SQL đăng ký + 1 hồ sơ siêu dữ liệu ISO 19115 trong dự án QGIS 3.44 (.qgz).",
            "Cùng hệ tọa độ\nWGS 84 / UTM 49N\n(EPSG:32649;\nđường dẫn tương đối)",
            "31 lớp/bảng quản lý trong .qgz (96 đối tượng vector; 203 bản ghi bảng; 4,41 triệu ô/raster); 3 quan hệ liên bảng; 4 SQL Views.",
            "Di chuyển thư mục mở lại tệp .qgz đạt 31/31 lớp và 4/4 Views hợp lệ; 0 lỗi hình học; 16/19 raster 0 NoData; tổng 103,13\u00a0MB (tệp .qgz 43,4\u00a0KB).",
        ],
    ]

    sec_3_6_2 = [
        f"Kết quả kiểm tra chất lượng (QC) tệp PhuYen_Flood_BGFlood_2021.gpkg cùng 19 lớp GeoTIFF liên kết và tệp dự án PhuYen_Flood_BGFlood_2021.qgz (Bảng {T_GDB_SCHEMA}) đáp ứng ba yêu cầu chuẩn hóa kỹ thuật:",
        ("BOLD_PREFIX", "Thứ nhất, thống nhất hệ quy chiếu và khung lưới không gian 30 m: ", "Cả 27 lớp không gian (19 raster và 8 vector) được quy chuẩn về cùng hệ tọa độ phẳng WGS 84 / UTM múi 49 Bắc (EPSG:32649, mốc cao độ EGM2008). Toàn bộ 19 lớp raster sau tái lấy mẫu chia sẻ cùng một khung bao (Đông 270.000–333.000\u00a0m; Bắc 1.415.000–1.478.000\u00a0m), kích thước ma trận 2.100 × 2.100 ô (30 × 30\u00a0m) và thống nhất quy ước chuyển đổi giữa góc trên – trái của tệp GeoTIFF với tâm ô lưới thể tích hữu hạn BG_Flood, tránh hiện tượng lệch nửa bước lưới (độ lệch chéo ~21,21\u00a0m) khi chồng xếp địa hình, nhám, mạng sông và công trình."),
        ("BOLD_PREFIX", "Thứ hai, kiểm tra lỗi hình học và quản lý rõ giá trị khuyết (NoData): ", "Cả 8 lớp vector (96 đối tượng) đạt 0 lỗi hình học, 0 đối tượng rỗng/NULL và đều lập chỉ mục không gian R-tree (8 chỉ mục đăng ký chuẩn OGC) phục vụ truy vấn không gian. Toàn bộ 16 lớp raster mô phỏng đầu vào và kết quả BG_Flood đạt 0 ô NoData và 0 NaN trên đủ 4.410.000 ô; riêng ba lớp mặt nạ vật lý được ghi rõ trong danh mục QC gồm HAND 30\u00a0m (874.556 ô NoData, chủ yếu 870.613 ô mặt nước/Biển Đông), SAR Otsu gốc (733.507 ô ngoài dải quét) và SAR lọc HAND ≤ 15\u00a0m (giữ đúng 2.848.260 ô vùng đánh giá hợp lệ)."),
        ("BOLD_PREFIX", "Thứ ba, chuẩn hóa bảng thuộc tính, quan hệ liên kết, khả năng di chuyển và siêu dữ liệu ISO 19115: ", "Bốn bảng thuộc tính phi không gian (203 bản ghi) đều có khóa chính nguyên (INTEGER PRIMARY KEY) tuân thủ chuẩn OGC GeoPackage; cả bốn khung nhìn SQL (gồm hai khung nhìn không gian trên hệ WGS 84 / UTM 49N (EPSG:32649) và hai khung nhìn bảng) đều khai báo trong bảng danh mục GeoPackage và mở trực tiếp hợp lệ 4/4 qua trình đọc OGR/QGIS 3.44. Ba quan hệ liên bảng (QgsRelation) trong dự án QGIS liên kết thuộc tính giữa 20/20 vết lũ với 9 huyện, 40/41 đoạn sông B1 nằm trong địa phận Phú Yên (1 đoạn thượng nguồn mã 41352752 dài 1,30\u00a0km thuộc địa bàn huyện M'Đrắk, tỉnh Đắk Lắk) và 70/70 bản ghi 35 mốc với chuỗi biên Q(t) – mưa giờ. Hồ sơ siêu dữ liệu XML chuẩn ISO 19115 lưu trực tiếp trong phần mở rộng GeoPackage; kiểm thử sao chép toàn bộ thư mục sang vị trí khác và mở lại tệp .qgz qua PyQGIS 3.44 xác nhận sử dụng đường dẫn tương đối và 31/31 lớp tải hợp lệ."),
    ]

    sec_3_6_3_before = [
        f"Để kiểm tra khả năng quản lý tập trung, liên kết không gian và trích xuất thống kê trên Cơ sở dữ liệu địa lý vừa xây dựng, đồ án thiết kế và thực thi trực tiếp bốn phép truy vấn SQL (lưu thành 4 khung nhìn trong GeoPackage) cùng hai phép truy vấn không gian (ST_Within và ST_Intersects/ST_Length) trực tiếp trên tệp PhuYen_Flood_BGFlood_2021.gpkg. Bản đồ chồng xếp từ dự án QGIS 3.44 sau truy vấn không gian (ST_Within, ST_Intersects) cùng biểu đồ định lượng hai phép truy vấn SQL 1 và SQL 2 được thể hiện trên Hình {F_GDB_QGIS}, và toàn bộ kết quả trích xuất thực tế được tổng hợp trong Bảng {T_GDB_QUERY}.",
    ]

    tab_geodatabase_queries = [
        ["Phép truy vấn SQL / Không gian (.gpkg)", "Mục tiêu và điều kiện lọc phân tích", "Kết quả định lượng trích xuất thực tế từ GeoDatabase"],
        [
            "Truy vấn SQL 1\nNgập sâu và giảm ngập theo huyện",
            "Lọc các địa phương ngập chính (h > 0,3\u00a0m từ 1\u00a0km² trở lên), tính ngập sâu h > 1,0\u00a0m, tỷ trọng ngập sâu và chênh lệch CENTRAL − BASE.",
            "8 huyện chính: 524,16 → 519,17\u00a0km² (> 0,3\u00a0m; −4,99\u00a0km²) và 305,16 → 301,75\u00a0km² (> 1,0\u00a0m; −3,40\u00a0km²). 5 huyện hạ lưu chiếm 93,0% giảm ngập (−4,64\u00a0km²) và 91,2% giảm ngập sâu (−3,10\u00a0km²). Tây Hòa cao nhất (53,85\u00a0km² > 1\u00a0m; giảm −1,94\u00a0km²); Đồng Xuân có tỷ trọng ngập sâu cao nhất (78,63%).",
        ],
        [
            "Truy vấn SQL 2\nXếp hạng 41 đoạn sông B1 theo Δη",
            "Truy vấn và nhóm 41 đoạn B1 theo hệ thống sông, phân vùng duy nhất 18.320 ô đào B1 theo công thức cosin; lọc các đoạn hạ Δη mạnh nhất.",
            "Toàn bộ Top 8 đoạn hạ mực nước mạnh nhất (Δη −0,207 đến −0,354\u00a0m; d 1,566–1,638\u00a0m; lớn nhất ở đoạn 41348477: −0,354\u00a0m, 41347900: −0,352\u00a0m và đoạn 41348400 dài 6,85\u00a0km đào 857,0 nghìn m³) đều thuộc Sông Ba (Δη TB −0,148\u00a0m), lớn hơn nhiều so với Sông Bàn Thạch (−0,005\u00a0m) và Sông Kỳ Lộ (0,000\u00a0m).",
        ],
        [
            "Truy vấn SQL 3\nLọc đối chiếu 20 vết lũ sông Ba",
            "Phân nhóm theo điều kiện lọc 19 điểm đồng bằng (16 tọa độ duy nhất) với điểm ngoại lai #20; lọc điểm hạ mực nước Δη ≤ −0,03\u00a0m.",
            "Nhóm 19 điểm đồng bằng: Z_thực đo TB 10,277\u00a0m; CENTRAL TB 7,760\u00a0m (Bias −2,517\u00a0m; 13/19 điểm có Δη < 0). Đúng 11 điểm bờ Nam Tây Hòa hạ ≥ 3\u00a0cm (mạnh nhất #18: −0,139\u00a0m; #2: −0,130\u00a0m). Tách riêng điểm ngoại lai đụn cát #20 (Bias +6,240\u00a0m).",
        ],
        [
            "Truy vấn SQL 4\nJOIN biên Q(t) – mưa với 35 mốc lũ",
            "Kết nối liên bảng giữa chuỗi giờ Q(t)/mưa ERA5 và chuỗi 35 khung BASE – CENTRAL tại 9 mốc đặc trưng (3–105h).",
            "Khớp trực tiếp xung xả Sông Hinh (4.007,14\u00a0m³/s ở 15h; 52,29\u00a0km²) và pha tăng xả Sông Ba Hạ (5.000,00 → 6.857,14\u00a0m³/s ở 102–105h) với mức tăng vận tốc lòng dẫn (0,999 → 1,100\u00a0m/s) và lưu lượng đơn vị (6,735 → 8,231\u00a0m²/s).",
        ],
        [
            "Truy vấn không gian\nST_Within và\nST_Intersects",
            "Phép nối hình học trực tiếp trên .gpkg: định vị 20 điểm vết lũ trong đa giác huyện (ST_Within) và tính chiều dài đoạn B1 cắt qua từng huyện (ST_Intersects).",
            "ST_Within xác định 14 điểm đồng bằng thuộc huyện Tây Hòa (11 điểm hạ ≥ 3\u00a0cm; Bias −2,716\u00a0m) và 6 điểm thuộc TX. Đông Hòa (5 đồng bằng Bias −1,961\u00a0m + #20). ST_Intersects trích 101,28\u00a0km lòng dẫn B1 qua 7 địa phương Phú Yên (TX. Đông Hòa 22,63\u00a0km; Tây Hòa 19,83\u00a0km; Sông Hinh 18,57\u00a0km; Phú Hòa 18,56\u00a0km; Sơn Hòa 13,21\u00a0km; Tuy An 7,96\u00a0km; TP. Tuy Hòa 0,51\u00a0km) cùng 1,30\u00a0km đoạn 41352752 phía M'Đrắk (Đắk Lắk; phần chênh ~0,24\u00a0km tới 102,82\u00a0km nằm ở cửa sông ngoài đường bờ GADM).",
        ],
    ]

    sec_3_6_3_p1 = (
        f"Kết quả trên Hình {F_GDB_QGIS} và Bảng {T_GDB_QUERY} minh họa ba khả năng khai thác dữ liệu của GeoDatabase. Thứ nhất, Truy vấn SQL 1 (khớp số liệu tổng hợp 519,17\u00a0km², 1.204,2\u00a0ha dân cư và 22.296,9\u00a0ha cây trồng trên 8 huyện từ lưới 30\u00a0m; bảng 35 mốc ghi đồng bộ mức giảm −431,2\u00a0ha cây trồng ngập tại 102h) giúp tổng hợp nhanh phân hóa ngập sâu, thiệt hại dân cư – cây trồng theo từng đơn vị hành chính mà không cần chạy lại phép chồng xếp raster: bên cạnh huyện Tây Hòa và huyện Phú Hòa có mức giảm ngập lớn nhất (−4,12\u00a0km² ở h > 0,3\u00a0m), truy vấn còn cho thấy tỷ trọng ngập sâu cao tại huyện Đồng Xuân (78,63%), huyện Sông Hinh (68,06%), huyện Tuy An (65,93%) và TP. Tuy Hòa (60,63%), đồng thời làm nền dẫn xuất bốn cấp tham khảo từ ba lớp (h, q, WF ≤ 0,5) trong QGIS."
        if include_exposure
        else f"Kết quả trên Hình {F_GDB_QGIS} và Bảng {T_GDB_QUERY} minh họa ba khả năng khai thác dữ liệu của GeoDatabase. Thứ nhất, Truy vấn SQL 1 (khớp số liệu tổng hợp 519,17\u00a0km² từ lưới 30\u00a0m) tổng hợp nhanh phân bố ngập sâu theo từng đơn vị hành chính mà không cần chạy lại phép chồng xếp raster: bên cạnh huyện Tây Hòa và huyện Phú Hòa có mức giảm ngập lớn nhất khi đào lòng dẫn sông Ba (giảm −4,12\u00a0km² ở ngưỡng 0,3\u00a0m và −2,69\u00a0km² ở ngưỡng ngập sâu trên 1,0\u00a0m), truy vấn còn cho thấy tỷ trọng ngập sâu cao tại huyện Đồng Xuân (78,63%), huyện Sông Hinh (68,06%), huyện Tuy An (65,93%) và TP. Tuy Hòa (60,63%), làm thông tin tham khảo ban đầu về phân bố mức độ ngập giữa các địa phương."
    )

    sec_3_6_3_after = [
        sec_3_6_3_p1,
        "Thứ hai, kết hợp Truy vấn SQL 2–4 với hai phép truy vấn không gian ST_Within và ST_Intersects cho phép đối chiếu giữa vị trí hình học, thông số đào đáy và mức thay đổi thủy lực tại từng đoạn sông và điểm vết lũ. Toàn bộ tám đoạn sông có mức hạ mặt nước trung bình mạnh nhất (−0,207 đến −0,354\u00a0m) đều nằm trên hành lang trung – hạ lưu sông Ba qua Sông Hinh, Sơn Hòa, Tây Hòa và Phú Hòa; trong khi sáu đoạn có độ sâu đào tim sông lớn nhất phía cửa biển Đà Diễn (1,644–1,647\u00a0m) tuy tăng chiều sâu lòng dẫn thêm +0,76 đến +1,19\u00a0m nhưng mực nước chỉ hạ nhẹ (−0,049 đến −0,097\u00a0m, riêng đoạn sát cửa 41347969 tăng nhẹ +0,010\u00a0m), thể hiện ảnh hưởng cản thoát nước vùng cửa biển ngay từ bảng thuộc tính. Tương tự, ST_Within kết hợp SQL 3 lọc tách nhóm 19 điểm đồng bằng khỏi điểm lệch tọa độ #20 và khoanh đúng 11 điểm hạ mực nước từ 3\u00a0cm trở lên dọc bờ Nam Tây Hòa, còn SQL 4 kết nối chuỗi biên lưu lượng – mưa theo giờ với diễn biến ngập 35 mốc trong cùng một câu lệnh SQL.",
        "Thứ ba, về khả năng tái sử dụng và mở rộng, việc tổ chức dữ liệu vào chuẩn mở OGC GeoPackage kết hợp GeoTIFF trên cùng lưới 30\u00a0m trong QGIS 3.44 giúp tra cứu, bổ sung kịch bản xả lũ hoặc chia sẻ bản đồ WebGIS thuận tiện trên cấu trúc bảng thuộc tính thống nhất. Đồng thời, tập hợp các lớp đặc trưng không gian (DEM hiệu chỉnh, độ dốc, HAND, lớp phủ, nhám Manning, khoảng cách mạng sông cùng trường độ sâu mô phỏng BG_Flood trên cùng lưới 30\u00a0m) tạo cấu trúc dữ liệu mẫu thuận tiện cho việc bổ sung thêm các kịch bản đã hiệu chỉnh nhằm phục vụ phân tích thống kê hoặc thử nghiệm mô hình học máy ước lượng nhanh ngập lụt (GeoAI) ở các nghiên cứu tiếp theo.",
    ]

    # ==================== KẾT LUẬN VÀ KIẾN NGHỊ ====================
    if include_exposure:
        kl_map = (
            "Thứ ba, chuỗi 35 mốc (3–105 giờ) tái hiện bốn giai đoạn truyền lũ, mở rộng đất ngập từ 16,17 lên 540,14 km² (1.226,27 triệu m³) và làm rõ chênh lệch q gần 15 lần giữa lòng dẫn (6,735 m²/s) với đồng bằng ứ đọng (0,451 m²/s; trung vị 0,03 m/s). Tại mốc 102 giờ, đồ án lập bản đồ phân cấp 6 cấp độ sâu 30 m (537,44 km² BASE; 532,45 km² CENTRAL), ghi nhận 1.204,2 ha dân cư và 22.296,9 ha cây trồng ngập tại 8 địa phương (CENTRAL giảm 431,2 ha cây trồng; Đồng Xuân 60,2% dân cư) cùng phân vùng 4 cấp cảnh báo (516,0 ha dân cư và 13.538,1 ha cây trồng ở Cấp 3–4)."
        )
    else:
        kl_map = (
            "Thứ ba, chuỗi 35 mốc mô phỏng (3–105 giờ) phản ánh bốn giai đoạn truyền lũ ra đồng bằng Tuy Hòa, mở rộng vùng ngập đất liền từ 16,17 lên 540,14 km² (1.226,27 triệu m³ nước). Tại mốc 102 giờ, kết quả cho thấy chênh lệch lưu lượng đơn vị q gần 15 lần giữa lòng sông (6,735 m²/s; trung vị vận tốc 0,90 m/s) và đồng bằng ứ đọng (0,451 m²/s; trung vị 0,03 m/s; sâu trung bình 2,47 m), đồng thời thành lập bản đồ phân cấp 6 cấp độ sâu ngập 30 m (537,44 km² ở BASE; 532,45 km² ở CENTRAL) kèm trường vận tốc và lưu lượng đơn vị hạ lưu."
        )

    ket_luan_1 = [
        "Đồ án đã xây dựng và áp dụng thử nghiệm quy trình tích hợp dữ liệu mở GIS 30 m, hiệu chỉnh hạ thấp đáy sông có ràng buộc an toàn trên DEM, mô phỏng thủy động lực hai chiều trên GPU bằng mô hình BG_Flood và đóng gói Cơ sở dữ liệu địa lý cho đợt lũ ngày 26–30/11/2021 tại hạ lưu sông Ba – tỉnh Phú Yên với năm kết quả chính:",
        "Thứ nhất, chuẩn hóa bộ dữ liệu mở GIS 30 m về cùng hệ tọa độ WGS 84 / UTM múi 49 Bắc (EPSG:32649, cao độ EGM2008, khung bao 63 × 63 km, đồng bộ quy ước tâm ô lưới 30 m giữa GeoTIFF và BG_Flood) gồm Copernicus DEM, độ dốc, HAND 30 m, mạng sông HydroRIVERS – đập Đồng Cam, ESA WorldCover 2021, nhám Manning, thấm tham chiếu IL/CL, mặt nước WF, mưa ERA5 hiệu chỉnh ×2,0 (344,71 mm; 1.368,15 triệu m³/105h), lưu lượng 4 cửa sông (1.710,88 triệu m³), ảnh Sentinel-1A SAR tự xử lý và số liệu thực địa sưu tầm.",
        "Thứ hai, quy trình đào mặt cắt lòng máng hình cosin cho 41 đoạn sông lớn phạm vi B1 (102,82 km; 10,17 triệu m³ ước lượng cận dưới từ biến thể HydroMT dùng Q_mean) ghép 66 ô cầu cống (0,031 triệu m³), chặn sàn cao độ −3,50 m và giữ nguyên cao độ DEM gốc tại 187 ô khu vực đập Đồng Cam đạt tổng thể tích đào 10,20 triệu m³. Trên kênh mẫu đồng thể tích, mặt cắt cosin giảm 54,33% RMSE độ sâu (IoU 0,75) và khóa ngưỡng tràn giảm 60,28% sai số; trong thực nghiệm Phú Yên (913.522 bước CFL, thoát biên mở ~2,98%), CENTRAL tăng +9,07% lưu lượng đơn vị trung bình lòng dẫn (6,175 lên 6,735 m²/s), hạ mực nước sông trung bình 0,106 m và giảm 4,99 km² ngập tràn bãi.",
        kl_map,
        "Thứ tư, kết quả kiểm chứng đa nguồn tại mốc 102 giờ (trên nhánh lũ lên, khi chưa hiệu chỉnh tham số bằng số liệu thực đo) cho thấy sự phù hợp bước đầu về xu thế phân bố ngập không gian. Đối chiếu Sentinel-1A SAR cho kết quả tương đương giữa BASE và CENTRAL (CSI gốc 38,55% và 38,27%; sau lọc 105,54 km² bóng núi bằng HAND ≤ 15 m đạt 42,93% và 42,63% trên toàn miền, 47,79% và 47,48% trong đới địa hình thấp, Precision 62,85% và 62,91%). Đối chiếu thực địa sưu tầm giữ đúng thứ tự diện tích ngập ở cả 4 địa phương đồng bằng Tuy Hòa [9] (275,58 và 270,93 so với 310,22 km²) và phản ánh xu thế hạ dốc mặt nước dọc 20 bản ghi (17 tọa độ duy nhất) vết lũ sông Ba [8] (19 điểm đồng bằng: Bias −2,52 m, RMSE 2,63 m trước đỉnh xả, R = 0,984; R = 0,983 trên 16 tọa độ duy nhất).",
        "Thứ năm, toàn bộ dữ liệu đầu vào, kết quả mô phỏng và kiểm chứng được tổ chức vào tệp Cơ sở dữ liệu địa lý GeoPackage (PhuYen_Flood_BGFlood_2021.gpkg, 388,0\u00a0KB; 8 chỉ mục R-tree, 3 quan hệ liên bảng, 4 SQL Views, ISO 19115) liên kết theo đường dẫn tương đối với 19 GeoTIFF 30\u00a0m DEFLATE (102,71\u00a0MB) trong dự án QGIS 3.44 (PhuYen_Flood_BGFlood_2021.qgz, 43,4\u00a0KB; tổng 103,13\u00a0MB). Kiểm tra kỹ thuật xác nhận 31/31 lớp và 4/4 Views mở hợp lệ trên hệ WGS 84 / UTM 49N (EPSG:32649), 0 lỗi hình học, 0 NoData trên 16 lớp mô phỏng, đồng bộ quy ước tâm ô 30\u00a0m và hỗ trợ thực thi trực tiếp các truy vấn SQL, ST_Within, ST_Intersects theo huyện, đoạn sông và vết lũ.",
    ]

    kn_4 = (
        "Bốn là, sau khi mô hình được hiệu chỉnh bổ sung bằng số liệu thực đo, nghiên cứu xuất bản kho GeoDatabase OGC GeoPackage và thư viện kịch bản lên WebGIS nhằm cung cấp thông tin tham khảo về vùng ngập theo các cấp xả liên hồ chứa."
        if include_exposure
        else "Bốn là, sau khi mô hình được hiệu chỉnh bổ sung bằng số liệu thực đo, nghiên cứu xuất bản kho GeoDatabase OGC GeoPackage và thư viện kịch bản lên WebGIS nhằm cung cấp thông tin tham khảo về phạm vi và độ sâu ngập theo các cấp xả liên hồ chứa."
    )

    ket_luan_2 = [
        "Trên cơ sở đánh giá các nguồn bất định của mô hình và yêu cầu ứng dụng thực tiễn, đồ án kiến nghị bốn hướng phát triển tiếp theo:",
        "Một là, bổ sung mặt cắt đo sâu sông Ba, Bàn Thạch kết hợp DEM tỷ lệ 1:10.000–1:2.000; tách nhám lòng kênh hở (0,033 s/m¹/³) khỏi vùng nhân đồng bằng ×1,5, hiệu chỉnh lớp thấm IL/CL lũ đầu mùa và tích hợp mưa ra-đa, trạm mặt đất cùng lưu lượng thực đo tại Củng Sơn, Phú Lâm.",
        "Hai là, kéo dài mô phỏng vượt 120–144 giờ để bao quát đỉnh xả cực đại và pha lũ rút; tích hợp triều biến thiên theo giờ tại cửa Đà Diễn – Đà Nông, cống qua Quốc lộ 1A – đường sắt – nội thị Tuy Hòa và hiệu chỉnh đồng bộ mốc cao độ đứng EGM2008 với hệ Quốc gia Hòn Dấu.",
        "Ba là, khai thác tốc độ GPU để mô phỏng thêm kịch bản mưa thiết kế, tổ hợp xả liên hồ và triều vào cùng cấu trúc GeoDatabase 30 m, từng bước tạo bộ dữ liệu mô phỏng phục vụ thử nghiệm mô hình học máy kết hợp dữ liệu không gian (GeoAI) ước tính nhanh diện tích ngập.",
        kn_4,
    ]

    return {
        "labels": {
            "F_STUDY": F_STUDY, "T_DATA": T_DATA,
            "F_4INP": F_4INP, "F_RIVER_NET": F_RIVER_NET,
            "F_WORLDCOVER": F_WORLDCOVER, "T_MANNING": T_MANNING,
            "F_ERA5_GRID": F_ERA5_GRID, "F_FORCING_DOMAIN": F_FORCING_DOMAIN, "T_FORCING": T_FORCING,
            "F_SAR_DATA": F_SAR_DATA, "F_FIELD_HWM": F_FIELD_HWM,
            "T_BGCFG": T_BGCFG, "T_RBOX": T_RBOX, "T_SCEN": T_SCEN,
            "T_RSCOPE": T_RSCOPE, "T_VARIANTS": T_VARIANTS, "F_BEDLOW_DIFF": F_BEDLOW_DIFF, "F_DIFF7": F_DIFF7,
            "F_6STAGE_TS": F_6STAGE_TS, "T_MILE9": T_MILE9,
            "F_HYDRO_DEPTH": F_HYDRO_DEPTH, "T_REGIME": T_REGIME, "T_DEPTH6": T_DEPTH6,
            "T_EXP_LULC": T_EXP_LULC, "F_EXP_MAP": F_EXP_MAP, "F_EXP_CHART": F_EXP_CHART,
            "T_EXP_DIST": T_EXP_DIST, "F_WARN_MAP": F_WARN_MAP, "T_WARN_4": T_WARN_4,
            "F_SAR": F_SAR, "T_SAR": T_SAR, "F_SAR_HAND": F_SAR_HAND, "T_SAR_HAND": T_SAR_HAND,
            "T_LIT": T_LIT, "F_LIT": F_LIT,
            "F_GDB_ARCH": F_GDB_ARCH, "T_GDB_SCHEMA": T_GDB_SCHEMA,
            "F_GDB_QGIS": F_GDB_QGIS, "T_GDB_QUERY": T_GDB_QUERY,
            "ch3_fig_count": f_idx, "ch3_tab_count": t_idx,
        },
        "sec_3_1_before_fig": sec_3_1_before_fig,
        "sec_3_1_after_fig": sec_3_1_after_fig,
        "sec_3_2_intro": sec_3_2_intro,
        "tab_datasets": tab_datasets,
        "sec_3_2_1_before_fig1": sec_3_2_1_before_fig1,
        "sec_3_2_1_between_figs": sec_3_2_1_between_figs,
        "sec_3_2_1_after_fig2": sec_3_2_1_after_fig2,
        "sec_3_2_2_before_fig": sec_3_2_2_before_fig,
        "sec_3_2_2_between": sec_3_2_2_between,
        "tab_manning": tab_manning,
        "sec_3_2_2_after_tab": sec_3_2_2_after_tab,
        "sec_3_2_3_before_fig1": sec_3_2_3_before_fig1,
        "sec_3_2_3_between_figs": sec_3_2_3_between_figs,
        "tab_forcing": tab_forcing,
        "sec_3_2_3_after_tab": sec_3_2_3_after_tab,
        "sec_3_2_4_before_figs": sec_3_2_4_before_figs,
        "sec_3_2_4_between": sec_3_2_4_between,
        "sec_3_2_4_after": sec_3_2_4_after,
        "sec_3_3_1_before_cfg": sec_3_3_1_before_cfg,
        "tab_bgflood_config": tab_bgflood_config,
        "sec_3_3_1_after_cfg_fig": sec_3_3_1_after_cfg_fig,
        "tab_river_boxes": tab_river_boxes,
        "sec_3_3_1_boxes_explain": sec_3_3_1_boxes_explain,
        "tab_scenario_pair": tab_scenario_pair,
        "sec_3_3_2_before_tabs": sec_3_3_2_before_tabs,
        "tab_river_scopes": tab_river_scopes,
        "sec_3_3_2_between_tabs": sec_3_3_2_between_tabs,
        "tab_dem_variants": tab_dem_variants,
        "sec_3_3_2_after_variants": sec_3_3_2_after_variants,
        "sec_3_3_2_between_figs": sec_3_3_2_between_figs,
        "sec_3_3_2_after_tab": sec_3_3_2_after_tab,
        "sec_3_4_1_before": sec_3_4_1_before,
        "milestone_rows": milestone_rows,
        "sec_3_4_1_after": sec_3_4_1_after,
        "sec_3_4_2_before": sec_3_4_2_before,
        "regime_rows": regime_rows,
        "sec_3_4_2_after": sec_3_4_2_after,
        "sec_3_4_3_before": sec_3_4_3_before,
        "tab_depth_6classes": tab_depth_6classes,
        "sec_3_4_3_after": sec_3_4_3_after,
        "sec_3_4_4_part1": sec_3_4_4_part1,
        "tab_exposure_lulc": tab_exposure_lulc,
        "sec_3_4_4_mid": sec_3_4_4_mid,
        "tab_district_exposure": tab_district_exposure,
        "sec_3_4_4_part2": sec_3_4_4_part2,
        "tab_warning_4levels": tab_warning_4levels,
        "sec_3_4_4_part3": sec_3_4_4_part3,
        "sec_3_5_1_before": sec_3_5_1_before,
        "tab_sar": tab_sar,
        "sec_3_5_1_after": sec_3_5_1_after,
        "sec_3_5_1_hand_before": sec_3_5_1_hand_before,
        "tab_sar_hand": tab_sar_hand,
        "sec_3_5_1_hand_after": sec_3_5_1_hand_after,
        "sec_3_5_2_before": sec_3_5_2_before,
        "tab_lit": tab_lit,
        "sec_3_5_2_after": sec_3_5_2_after,
        "sec_3_5_3": sec_3_5_3,
        "sec_3_6_1_p1": sec_3_6_1_p1,
        "sec_3_6_1_p2": sec_3_6_1_p2,
        "tab_geodatabase_schema": tab_geodatabase_schema,
        "sec_3_6_2": sec_3_6_2,
        "sec_3_6_3_before": sec_3_6_3_before,
        "tab_geodatabase_queries": tab_geodatabase_queries,
        "sec_3_6_3_after": sec_3_6_3_after,
        "ket_luan_1": ket_luan_1,
        "ket_luan_2": ket_luan_2,
    }
