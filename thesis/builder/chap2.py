# -*- coding: utf-8 -*-
"""
Chương 2: Phương pháp nghiên cứu và quy trình thực hiện.

Chuẩn hóa theo ranh giới ĐATN (Việt Anh & ThS. Hoàng Tích Phúc):
- Chương 2 chỉ trình bày phương pháp luận, quy trình chuẩn hóa GIS, thuật toán đào lòng dẫn
  (kèm đối chứng kênh mẫu Bảng 2.1) và nguyên tắc thiết lập – kiểm chứng mô hình BG_Flood.
- Toàn bộ cấu hình, số liệu vùng nghiên cứu, 4 hộp nguồn xả lũ và thống kê đào DEM tại Phú Yên
  được đưa về Chương 3 (Mục 3.2 và Mục 3.3).
- Câu văn gọn 20–38 từ, không lạm dụng ngoặc đơn hay tên tệp/hàm/biến mã nguồn.
"""
from __future__ import annotations

# ==================== 2.1. SƠ ĐỒ QUY TRÌNH NGHIÊN CỨU TỔNG THỂ ====================
SEC_2_1_INTRO = [
    "Quy trình thực hiện của đồ án gồm năm bước chính (Hình 2.1): chuẩn hóa bộ dữ liệu GIS về lưới 30 m, đào hạ thấp lòng sông trên DEM, mô phỏng thủy động lực hai chiều trên GPU, kiểm chứng với dữ liệu đa nguồn và đóng gói Cơ sở dữ liệu địa lý trong QGIS.",
]


def get_sec_2_1_after_fig(include_exposure: bool) -> list[str]:
    p_out = (
        "Khối Kết quả và GeoDatabase tổng hợp diễn biến truyền lũ (3–105 giờ), trường vận tốc – lưu lượng đơn vị, bản đồ 6 cấp độ sâu, ảnh hưởng dân cư – cây trồng cùng 4 cấp cảnh báo, đối chiếu với ảnh Sentinel-1A SAR [14], 20 vết lũ [8] và thống kê hành chính [9] rồi đóng gói vào GeoPackage trên QGIS [2]."
        if include_exposure
        else "Khối Kết quả và GeoDatabase tổng hợp diễn biến truyền lũ (3–105 giờ), trường vận tốc – lưu lượng đơn vị và bản đồ 6 cấp độ sâu, đối chiếu với ảnh Sentinel-1A SAR [14], 20 vết lũ [8] và thống kê hành chính [9] rồi đóng gói vào GeoPackage trên QGIS [2]."
    )
    return [
        "Trên Hình 2.1, quy trình gồm bốn khối dữ liệu đầu vào bên trái và ba khối xử lý nối tiếp ở bên phải:",
        "Bốn khối đầu vào (chi tiết tại Bảng 3.1) gồm 8 lớp địa hình – mặt đệm 30 m (Copernicus DEM [16], độ dốc, chỉ số HAND [21], ESA WorldCover [15], nhám Manning [10], thấm GIS IL/CL, tỷ lệ nước WF, mạng sông và đập [5]), mưa ERA5 [17], [19], [20] kèm lưu lượng bốn sông, tham số thủy lực và bộ kiểm chứng độc lập (Sentinel-1A SAR [14] lọc Otsu – HAND, 20 vết lũ [8] và thống kê 4 địa phương [9]).",
        "Ba khối xử lý bên phải thực hiện tuần tự: (1) lọc 41 đoạn sông chính B1 kết hợp mở thông 66 ô cầu cống, đào mặt cắt cosin kèm điều kiện giữ nguyên cao độ đập Đồng Cam và giới hạn sàn đáy để tạo cặp địa hình BASE/CENTRAL (Mục 2.3); (2) giải 2D SWE trên GPU cho cùng điều kiện biên để trích trường độ sâu h, mặt nước η, vận tốc |U| và lưu lượng đơn vị q (Mục 2.4); và (3) " + p_out,
    ]


# ==================== 2.2. QUY TRÌNH BIÊN TẬP, XỬ LÝ VÀ ĐÓNG GÓI BỘ DỮ LIỆU GIS ====================
SEC_2_2_INTRO = [
    "Để tránh sai lệch thông lượng do khác biệt phép chiếu, độ phân giải và quy ước gốc lưới giữa các nguồn dữ liệu mở [2], dữ liệu được chuẩn hóa theo ba bước:",
]

SEC_2_2_1 = [
    "Bước 1 đồng bộ hệ tọa độ và tâm lưới bằng phần mềm QGIS 3.44 và Python (thư viện GDAL và Rasterio): tái chiếu toàn bộ lớp về hệ tọa độ phẳng WGS 84 / UTM múi 49 Bắc (EPSG:32649, cùng elipxôit WGS 84 với các bộ dữ liệu mở toàn cầu) [2], lấy mẫu lại về ô vuông Δx = Δy = 30 m trên mốc cao độ đứng EGM2008 (dùng bilinear cho DEM/HAND, láng giềng gần cho mặt nạ SAR, mode cho WorldCover và trung bình nhị phân cho WF).",
    "Tệp GeoTIFF định vị theo góc trên bên trái x_UL, y_UL nên tâm ô tại hàng r, cột c là x_c = x_UL + (c + 0,5)Δx và y_r = y_UL − (r + 0,5)Δy; trong khi tệp ASCII Grid của BG_Flood tính tâm ô từ gốc dưới bên trái x_0 = x_ll + Δx/2, y_0 = y_ll + Δy/2 [4]. Bước xuất dữ liệu đối chiếu tọa độ tâm ô theo cả hai chiều chuyển đổi để tránh lệch nửa bước lưới (khoảng 21,21 m theo đường chéo) giữa tệp GeoTIFF và lưới tính. Từ lớp DEM 30 m này, độ dốc sườn S được tính bằng sai phân trung tâm bậc hai với g_x = (z(r, c + 1) − z(r, c − 1))/(2Δx), g_y = (z(r − 1, c) − z(r + 1, c))/(2Δy), S = (180°/π)·arctan(√(g_x² + g_y²)), và chỉ số HAND 30 m [21] được trích xuất trên cùng lưới ô vuông.",
]

SEC_2_2_2 = [
    "Bước 2 xây dựng nhám, thấm tham chiếu và tỷ lệ nước từ ESA WorldCover 2021 (10 m) [15]: mỗi ô 30 m gộp 9 điểm ảnh 10 m theo lớp đa số để gán Manning cơ sở n [3], [10] và lớp thấm tham chiếu IL, CL [4] (đồng bằng hạ du nhân ×1,5, trần 0,150 s/m¹/³ để bù vi địa hình [10]; cấu hình chạy lũ cuối mùa sử dụng thấm đồng nhất nhỏ ở Mục 3.2.2). Ngoài ra, tỷ lệ diện tích nước WF (từ 0 đến 1) được tính trung bình từ 9 điểm ảnh 10 m để tách mặt nước thường xuyên (WF > 0,5) khỏi phần đất liền (WF ≤ 0,5).",
]

SEC_2_2_3 = [
    "Bước 3 chuẩn hóa biên thủy văn, lọc SAR và đóng gói GeoDatabase trong QGIS [2]: chuỗi mưa giờ ERA5 [17] hiệu chỉnh biên độ theo trạm đo [19], [20] và quy đổi m/s đồng bộ với chuỗi lưu lượng Q(t); ảnh Sentinel-1A SAR [14] sau hiệu chỉnh RTC tách nước theo Otsu [11] rồi lọc HAND [21] và WF ≤ 0,5. Toàn bộ đầu vào, kết quả và kiểm chứng được gom vào bốn nhóm lớp trong tệp OGC GeoPackage (.gpkg) kèm chỉ mục R-tree, khóa chính nguyên, khung nhìn SQL và siêu dữ liệu ISO 19115, liên kết tương đối với các GeoTIFF 30 m DEFLATE trong dự án QGIS 3.44 (.qgz) [2].",
]

# ==================== 2.3. PHƯƠNG PHÁP ĐÀO HẠ THẤP LÒNG SÔNG TRÊN DEM ====================
SEC_2_3_INTRO = [
    "Do DEM vệ tinh không phản ánh phần đáy sông nằm dưới mặt nước [7], đồ án thực hiện đào hạ thấp lòng dẫn trên lưới 30 m theo mặt cắt giả định kèm các điều kiện giới hạn cao độ.",
]

SEC_2_3_1 = [
    "Kết hợp mạng tim sông HydroRIVERS [5] với mặt nạ tần suất xuất hiện mặt nước nhiều năm từ 20% trở lên (bao gồm cả dải bãi bồi ven lòng sông, khác với mặt nạ một năm WF ≤ 0,5 dùng khi thống kê ngập ở Mục 2.2.2), quy trình chọn các tuyến sông tự nhiên rộng W ≥ 60 m (phạm vi B1, không xét kênh tưới hẹp và đầm phá đáy phẳng) và mở thông các cụm cầu cống hẹp (≤ 4 ô) chắn ngang dòng chảy trên DSM [6].",
    "Độ sâu lòng dẫn đại diện d (m) được tính theo hai trường hợp ở Mục 1.4.1: đoạn phi thủy triều dốc dương (d ≥\u00a00,10\u00a0m) giải phương trình Manning (6) [3]; vùng thủy triều hoặc mặt nước phẳng chuyển sang biến thể hàm lũy thừa hiệu chỉnh từ HydroMT dùng lưu lượng trung bình nhiều năm Q_mean và bỏ sàn 1,0 m (7) [5], [18].",
]

SEC_2_3_2_BEFORE_EQ10 = [
    "Để tránh tạo bờ vách đứng như mặt cắt chữ nhật hay đáy nhọn chữ V, độ sâu hạ đáy δz(s) theo khoảng cách ngang s từ tim sông (0 ≤ s ≤ W/2) được phân bố theo hàm cosin:",
]

SEC_2_3_2_AFTER_EQ10_BEFORE_FIG = [
    "Tại tim sông (s = 0), mức hạ đáy đạt cực đại δz = d (độ sâu trung bình trên mặt cắt bằng d/2) và giảm dần về 0 tại hai bờ (s → W/2, Hình 2.2a), giúp hạn chế dao động số do thay đổi cao độ đột ngột [4] (minh họa mặt cắt hạ lưu sông Ba trên Hình 2.2c). Tại các nút nhập lưu, mức hạ đáy lấy giá trị lớn nhất giữa các nhánh thay vì cộng dồn. Quá trình hiệu chỉnh đáy phải thỏa mãn đồng thời ba điều kiện an toàn:",
    ("BOLD_PREFIX", "Điều kiện 1 (Chỉ hạ thấp, không đắp cao): ", "δz_eff ≥ 0 tại mọi ô, bảo đảm không đắp cao cản dòng."),
    ("BOLD_PREFIX", "Điều kiện 2 (Giới hạn sàn cao độ đáy an toàn): ", "Giới hạn z_mới = min(z_gốc, max(z_gốc − δz, z_floor)) với z_floor = −3,50 m nhằm giữ khoảng cách 0,50 m phía trên ngưỡng lọc đáy −4,00 m vùng cửa biển [4] (Hình 2.2b)."),
    ("BOLD_PREFIX", "Điều kiện 3 (Khóa bảo vệ công trình đầu mối): ", "Đặt δz = 0 tại các ô khu vực đập dâng đầu mối để giữ nguyên cao độ DEM gốc tại tuyến công trình."),
]

SEC_2_3_2_AFTER_FIG = [
    "Ảnh hưởng của độ sâu ước lượng được kiểm tra thêm qua ba mức LOW, CENTRAL và HIGH để đối chiếu thể tích đào và kiểm tra điều kiện giới hạn sàn đáy vùng cửa biển.",
]

SEC_2_3_3_SYNTHETIC = [
    "Để tách riêng vai trò hình dáng mặt cắt khỏi sai số mưa – nhám, đồ án chạy đối chứng trên kênh mẫu tổng hợp (64 × 128 = 8.192 ô, Δx = 30 m, 992 ô đào, xung lũ tam giác đỉnh Q = 200 m³/s trong 3.600 s) giữa mặt cắt cosin (10) và mặt cắt đáy phẳng (Hình 2.2d, Bảng 2.1).",
]

TAB_R3_EQVOL = [
    ["Phương án đào mặt cắt trên kênh mẫu", "Thể tích đào (m³)", "RMSE độ sâu h (m)", "RMSE độ sâu đỉnh (m)", "IoU (h > 0,3 m)"],
    ["Đào mặt cắt chữ nhật sâu đều 2,0 m", "1.785.600", "0,175", "0,190", "0,60"],
    ["Đào đáy phẳng cùng thể tích (992 ô)", "901.295", "0,175", "0,190", "0,60"],
    ["Đào mặt cắt lòng máng cosin (992 ô)", "901.295", "0,080 (−54,33%)", "0,081", "0,75"],
]

SEC_2_3_3_AFTER_TAB = [
    "Kết quả ở Bảng 2.1 và Hình 2.2d cho thấy khi giữ cùng thể tích đào 901.295 m³ trên 992 ô, phương án đáy phẳng cho RMSE bằng 0,175 m (IoU = 0,60), trong khi mặt cắt cosin giảm 54,33% RMSE xuống 0,080 m (IoU = 0,75). Bên cạnh đó, việc giữ nguyên cao độ tại ngưỡng chắn ngang 24 ô giúp giảm 60,28% sai số độ sâu (từ 0,188 xuống 0,075 m, IoU = 0,85), làm cơ sở áp dụng cho mạng lưới sông thực tế ở Chương 3.",
]

# ==================== 2.4. THIẾT LẬP MÔ HÌNH BG_FLOOD VÀ PHƯƠNG PHÁP ĐÁNH GIÁ ====================
SEC_2_4_1 = [
    "Miền tính đặt biên thượng nguồn ngay sau các hồ chứa điều tiết chính để đưa trực tiếp lưu lượng xả vào mô hình, mở rộng biên hạ lưu ra biển và chọn kích thước lưới phù hợp với dung lượng bộ nhớ GPU [4]. Trạng thái ban đầu gán mực nước tĩnh cho vùng biển và cửa sông; biên phía Tây đặt điều kiện tường kín phản xạ và ba biên còn lại đặt điều kiện thoát tự do [4].",
    "Lưu lượng Q(t) cấp phân bố đều trên các hộp nguồn chữ nhật với cường độ dâng mực nước q_r = Q(t)/A_hộp (với 1 km² = 10⁶ m²) cộng vào vế phải phương trình (2), giữ vận tốc ngang khởi tạo bằng 0 nhằm tránh sốc bước thời gian CFL (5) [4].",
    "Cặp thí nghiệm đối chứng BASE (DEM gốc) và CENTRAL (DEM đã đào B1 kèm các ô cầu cống) giữ nguyên mưa, lưu lượng, nhám Manning, thấm và điều kiện biên nhằm đánh giá riêng tác động thủy lực của bước đào lòng dẫn.",
]


def get_sec_2_4_2(include_exposure: bool) -> list[str]:
    p_map = (
        "Từ kết quả BASE và CENTRAL, bước hậu xử lý lọc bỏ mặt nước thường xuyên (WF ≤ 0,5), trích xuất ngưỡng h > 0,3 m và lập bản đồ 6 cấp độ sâu (0,3–0,5; 0,5–1,0; 1,0–2,0; 2,0–3,0; 3,0–5,0 và > 5,0 m) [10] kèm vận tốc |U| và lưu lượng đơn vị q = h·|U|. Diện tích dân cư và cây trồng ngập tích phân trực tiếp tỷ lệ điểm ảnh 10 m trong các ô đất liền có h > 0,3 m (và h > 1,0 m) theo ranh giới hành chính; đồng thời phân vùng 4 cấp cảnh báo (Cấp 1: 0,3 < h ≤ 0,5 m và q ≤ 0,5 m²/s; Cấp 2: 0,5 < h ≤ 1,0 m hoặc 0,5 < q ≤ 1,0 m²/s; Cấp 3: 1,0 < h ≤ 2,0 m hoặc 1,0 < q ≤ 1,5 m²/s; Cấp 4: h > 2,0 m hoặc q > 1,5 m²/s)."
        if include_exposure
        else "Từ kết quả BASE và CENTRAL, bước hậu xử lý lọc bỏ mặt nước thường xuyên (WF ≤ 0,5), trích xuất ngưỡng h > 0,3 m và phân thành 6 cấp độ sâu (0,3–0,5; 0,5–1,0; 1,0–2,0; 2,0–3,0; 3,0–5,0 và > 5,0 m) [10], kết hợp trường vận tốc |U| và lưu lượng đơn vị q = h·|U| để nhận diện hành lang thoát lũ và vùng ứ đọng."
    )
    p_val_1 = (
        "Kết quả mô phỏng của hai kịch bản BASE và CENTRAL được đối chiếu với ba nguồn dữ liệu độc lập. Thứ nhất là mặt nạ ngập trích xuất từ ảnh Sentinel-1A SAR [14], đánh giá theo từng ô lưới qua các chỉ số TP, FP, FN, CSI, F1, Precision và Recall trước và sau khi lọc nhiễu bóng sườn núi bằng chỉ số HAND [21] (đồng thời lưu ý hạn chế bỏ sót ngập do tán xạ góc đôi tại khu dân cư của ảnh radar [1], [6], [9])."
    )
    p_val_2 = (
        "Thứ hai là số liệu diện tích ngập và cấp độ sâu theo đơn vị hành chính từ bản đồ 1:10.000 kết hợp 109 điểm GPS/RTK của Lê Đức Hạnh và cộng sự (2022) [9]. Thứ ba là tập 20 bản ghi vết lũ (17 tọa độ duy nhất do làm tròn 0,01°) dọc bờ Nam sông Ba của Lương Hữu Dũng và cộng sự (2024) [8], đánh giá xu thế dốc mặt nước theo Bias, MAE, RMSE và R tại trung vị các ô ngập (h > 0,1 m) trong cửa sổ 31 × 31 ô (kiểm tra độ nhạy từ 15 × 15 tới 41 × 41 ô bao phủ khoảng sai số tọa độ ±550 m)."
    )
    return [p_map, p_val_1, p_val_2]
