# Chương 2: Phương pháp nghiên cứu và quy trình thực hiện

## 2.1. Sơ đồ tổng thể quy trình nghiên cứu

Quy trình thực hiện của đồ án gồm năm bước chính (Hình 2.1): chuẩn hóa bộ dữ liệu GIS về lưới 30 m, đào hạ thấp lòng sông trên DEM, mô phỏng thủy động lực hai chiều trên GPU, kiểm chứng với dữ liệu đa nguồn và đóng gói Cơ sở dữ liệu địa lý trong QGIS.

![Hình 2.1: Sơ đồ tổng thể quy trình nghiên cứu và danh mục dữ liệu của đồ án](../../docs/figures/fig02_workflow.png)

*Hình 2.1: Sơ đồ tổng thể quy trình nghiên cứu và danh mục dữ liệu của đồ án*

Trên Hình 2.1, quy trình gồm bốn khối dữ liệu đầu vào bên trái và ba khối xử lý nối tiếp ở bên phải:

Bốn khối đầu vào (chi tiết tại Bảng 3.1) gồm 8 lớp địa hình – mặt đệm 30 m (Copernicus DEM [18], độ dốc, chỉ số HAND [15], ESA WorldCover [17], nhám Manning [11], thấm GIS IL/CL, tỷ lệ nước WF, mạng sông và đập [7]), mưa ERA5 [3], [20], [21] kèm lưu lượng bốn sông, tham số thủy lực và bộ kiểm chứng độc lập (Sentinel-1A SAR [9] lọc Otsu – HAND, 20 vết lũ [1] và thống kê 4 địa phương [2]).

Ba khối xử lý bên phải thực hiện tuần tự: (1) lọc 41 đoạn sông chính B1 kết hợp mở thông 66 ô cầu cống, đào mặt cắt cosin kèm điều kiện giữ nguyên cao độ đập Đồng Cam và giới hạn sàn đáy để tạo cặp địa hình BASE/CENTRAL (Mục 2.3); (2) giải 2D SWE trên GPU cho cùng điều kiện biên để trích trường độ sâu h, mặt nước η, vận tốc |U| và lưu lượng đơn vị q (Mục 2.4); và (3) Khối Kết quả và GeoDatabase tổng hợp diễn biến truyền lũ (3–105 giờ), trường vận tốc – lưu lượng đơn vị và bản đồ 6 cấp độ sâu, đối chiếu với ảnh Sentinel-1A SAR [9], 20 vết lũ [1] và thống kê hành chính [2] rồi đóng gói vào GeoPackage trên QGIS [16].

## 2.2. Quy trình biên tập, xử lý và đóng gói bộ dữ liệu trên GIS

Để tránh sai lệch thông lượng do khác biệt phép chiếu, độ phân giải và quy ước gốc lưới giữa các nguồn dữ liệu mở [16], dữ liệu được chuẩn hóa theo ba bước:

### 2.2.1. Đồng bộ hệ tọa độ, khung quy chiếu lưới 30 m và địa hình nền

Bước 1 đồng bộ hệ tọa độ và tâm lưới bằng phần mềm QGIS 3.44 và Python (thư viện GDAL và Rasterio): tái chiếu toàn bộ lớp về hệ tọa độ phẳng WGS 84 / UTM múi 49 Bắc (EPSG:32649, cùng elipxôit WGS 84 với các bộ dữ liệu mở toàn cầu) [16], lấy mẫu lại về ô vuông Δx = Δy = 30 m trên mốc cao độ đứng EGM2008 (dùng bilinear cho DEM/HAND, láng giềng gần cho mặt nạ SAR, mode cho WorldCover và trung bình nhị phân cho WF).

Tệp GeoTIFF định vị theo góc trên bên trái x_UL, y_UL nên tâm ô tại hàng r, cột c là x_c = x_UL + (c + 0,5)Δx và y_r = y_UL − (r + 0,5)Δy; trong khi tệp ASCII Grid của BG_Flood tính tâm ô từ gốc dưới bên trái x_0 = x_ll + Δx/2, y_0 = y_ll + Δy/2 [12]. Bước xuất dữ liệu đối chiếu tọa độ tâm ô theo cả hai chiều chuyển đổi để tránh lệch nửa bước lưới (khoảng 21,21 m theo đường chéo) giữa tệp GeoTIFF và lưới tính. Từ lớp DEM 30 m này, độ dốc sườn S được tính bằng sai phân trung tâm bậc hai với g_x = (z(r, c + 1) − z(r, c − 1))/(2Δx), g_y = (z(r − 1, c) − z(r + 1, c))/(2Δy), S = (180°/π)·arctan(√(g_x² + g_y²)), và chỉ số HAND 30 m [15] được trích xuất trên cùng lưới ô vuông.

### 2.2.2. Biên tập bản đồ nhám Manning, thấm tham chiếu và mặt nạ nước

Bước 2 xây dựng nhám, thấm tham chiếu và tỷ lệ nước từ ESA WorldCover 2021 (10 m) [17]: mỗi ô 30 m gộp 9 điểm ảnh 10 m theo lớp đa số để gán Manning cơ sở n [6], [11] và lớp thấm tham chiếu IL, CL [12] (đồng bằng hạ du nhân ×1,5, trần 0,150 s/m^1/3 để bù vi địa hình [11]; cấu hình chạy lũ cuối mùa sử dụng thấm đồng nhất nhỏ ở Mục 3.2.2). Ngoài ra, tỷ lệ diện tích nước WF (từ 0 đến 1) được tính trung bình từ 9 điểm ảnh 10 m để tách mặt nước thường xuyên (WF > 0,5) khỏi phần đất liền (WF ≤ 0,5).

### 2.2.3. Chuẩn hóa biên thủy văn, ảnh radar và đóng gói GeoDatabase

Bước 3 chuẩn hóa biên thủy văn, lọc SAR và đóng gói GeoDatabase trong QGIS [16]: chuỗi mưa giờ ERA5 [20] hiệu chỉnh biên độ theo trạm đo [3], [21] và quy đổi m/s đồng bộ với chuỗi lưu lượng Q(t); ảnh Sentinel-1A SAR [9] sau hiệu chỉnh RTC tách nước theo Otsu [5] rồi lọc HAND [15] và WF ≤ 0,5. Toàn bộ đầu vào, kết quả và kiểm chứng được gom vào bốn nhóm lớp trong tệp OGC GeoPackage (.gpkg) kèm chỉ mục R-tree, khóa chính nguyên, khung nhìn SQL và siêu dữ liệu ISO 19115, liên kết tương đối với các GeoTIFF 30 m DEFLATE trong dự án QGIS 3.44 (.qgz) [16].

## 2.3. Phương pháp đào hạ thấp lòng sông (khoét đáy) trên DEM

Do DEM vệ tinh không phản ánh phần đáy sông nằm dưới mặt nước [8], đồ án thực hiện đào hạ thấp lòng dẫn trên lưới 30 m theo mặt cắt giả định kèm các điều kiện giới hạn cao độ.

### 2.3.1. Lọc đoạn sông lớn (phạm vi B1) và ước tính độ sâu lòng dẫn

Kết hợp mạng tim sông HydroRIVERS [7] với mặt nạ tần suất xuất hiện mặt nước nhiều năm từ 20% trở lên (bao gồm cả dải bãi bồi ven lòng sông, khác với mặt nạ một năm WF ≤ 0,5 dùng khi thống kê ngập ở Mục 2.2.2), quy trình chọn các tuyến sông tự nhiên rộng W ≥ 60 m (phạm vi B1, không xét kênh tưới hẹp và đầm phá đáy phẳng) và mở thông các cụm cầu cống hẹp (≤ 4 ô) chắn ngang dòng chảy trên DSM [10].

Độ sâu lòng dẫn đại diện d (m) được tính theo hai trường hợp ở Mục 1.4.1: đoạn phi thủy triều dốc dương (d ≥ 0,10 m) giải phương trình Manning (6) [6]; vùng thủy triều hoặc mặt nước phẳng chuyển sang biến thể hàm lũy thừa hiệu chỉnh từ HydroMT dùng lưu lượng trung bình nhiều năm Q_mean và bỏ sàn 1,0 m (7) [7], [19].

### 2.3.2. Đào mặt cắt ngang lòng máng cosin và ba điều kiện an toàn

Để tránh tạo bờ vách đứng như mặt cắt chữ nhật hay đáy nhọn chữ V, độ sâu hạ đáy δz(s) theo khoảng cách ngang s từ tim sông (0 ≤ s ≤ W/2) được phân bố theo hàm cosin:

$$
w(s) = \cos^2\!\left(\frac{\pi}{2}\min\!\left(\frac{s}{W/2},\, 1\right)\right); \qquad \delta z = d \cdot w(s) \qquad (10)
$$

Tại tim sông (s = 0), mức hạ đáy đạt cực đại δz = d (độ sâu trung bình trên mặt cắt bằng d/2) và giảm dần về 0 tại hai bờ (s → W/2, Hình 2.2a), giúp hạn chế dao động số do thay đổi cao độ đột ngột [12] (minh họa mặt cắt hạ lưu sông Ba trên Hình 2.2c). Tại các nút nhập lưu, mức hạ đáy lấy giá trị lớn nhất giữa các nhánh thay vì cộng dồn. Quá trình hiệu chỉnh đáy phải thỏa mãn đồng thời ba điều kiện an toàn:

**Điều kiện 1 (Chỉ hạ thấp, không đắp cao):** δz_eff ≥ 0 tại mọi ô, bảo đảm không đắp cao cản dòng.

**Điều kiện 2 (Giới hạn sàn cao độ đáy an toàn):** Giới hạn z_mới = min(z_gốc, max(z_gốc − δz, z_floor)) với z_floor = −3,50 m nhằm giữ khoảng cách 0,50 m phía trên ngưỡng lọc đáy −4,00 m vùng cửa biển [12] (Hình 2.2b).

**Điều kiện 3 (Khóa bảo vệ công trình đầu mối):** Đặt δz = 0 tại các ô khu vực đập dâng đầu mối để giữ nguyên cao độ DEM gốc tại tuyến công trình.

![Hình 2.2: Phương pháp đào hạ thấp lòng sông: (a) Hàm trọng số mặt cắt cosin; (b) Ngưỡng sàn an toàn (−3,50 m); (c) Mặt cắt ngang tại hạ lưu sông Ba; (d) Kết quả kiểm chứng trên kênh mẫu 8.192 ô](../../docs/figures/fig04_bathymetry_method1.jpg)

*Hình 2.2: Phương pháp đào hạ thấp lòng sông: (a) Hàm trọng số mặt cắt cosin; (b) Ngưỡng sàn an toàn (−3,50 m); (c) Mặt cắt ngang tại hạ lưu sông Ba; (d) Kết quả kiểm chứng trên kênh mẫu 8.192 ô*

Ảnh hưởng của độ sâu ước lượng được kiểm tra thêm qua ba mức LOW, CENTRAL và HIGH để đối chiếu thể tích đào và kiểm tra điều kiện giới hạn sàn đáy vùng cửa biển.

### 2.3.3. Đối chứng lựa chọn mặt cắt lòng máng cosin trên kênh mẫu

Để tách riêng vai trò hình dáng mặt cắt khỏi sai số mưa – nhám, đồ án chạy đối chứng trên kênh mẫu tổng hợp (64 × 128 = 8.192 ô, Δx = 30 m, 992 ô đào, xung lũ tam giác đỉnh Q = 200 m³/s trong 3.600 s) giữa mặt cắt cosin (10) và mặt cắt đáy phẳng (Hình 2.2d, Bảng 2.1).

*Bảng 2.1: Kết quả đối chứng hình dáng mặt cắt ngang lòng dẫn trên kênh mẫu tại thời điểm 3.600 giây*

| **Phương án đào mặt cắt** **trên kênh mẫu** | **Tổng thể tích đào** **(m³)** | **Sai số RMSE độ sâu nước h (m)** | **Độ trùng khớp IoU** **(h > 0,3 m)** |  |
| --- | --- | --- | --- | --- |
|  |  | **Tại t = 3.600 s** | **Cực đại theo t** |  |
| Đào mặt cắt chữ nhật sâu đều 2,0 m | 1.785.600 | 0,175 | 0,190 | 0,60 |
| Đào đáy phẳng cùng thể tích (992 ô) | 901.295 | 0,175 | 0,190 | 0,60 |
| Đào mặt cắt lòng máng cosin (992 ô) | 901.295 | 0,080 (−54,33%) | 0,081 | 0,75 |

Kết quả ở Bảng 2.1 và Hình 2.2d cho thấy khi giữ cùng thể tích đào 901.295 m³ trên 992 ô, phương án đáy phẳng cho RMSE bằng 0,175 m (IoU = 0,60), trong khi mặt cắt cosin giảm 54,33% RMSE xuống 0,080 m (IoU = 0,75). Bên cạnh đó, việc giữ nguyên cao độ tại ngưỡng chắn ngang 24 ô giúp giảm 60,28% sai số độ sâu (từ 0,188 xuống 0,075 m, IoU = 0,85), làm cơ sở áp dụng cho mạng lưới sông thực tế ở Chương 3.

## 2.4. Thiết lập mô hình BG_Flood trên GPU và phương pháp đánh giá

### 2.4.1. Nguyên tắc thiết lập miền tính, điều kiện biên và nguồn xả lũ

Miền tính đặt biên thượng nguồn ngay sau các hồ chứa điều tiết chính để đưa trực tiếp lưu lượng xả vào mô hình, mở rộng biên hạ lưu ra biển và chọn kích thước lưới phù hợp với dung lượng bộ nhớ GPU [12]. Trạng thái ban đầu gán mực nước tĩnh cho vùng biển và cửa sông; biên phía Tây đặt điều kiện tường kín phản xạ và ba biên còn lại đặt điều kiện thoát tự do [12].

Lưu lượng Q(t) cấp phân bố đều trên các hộp nguồn chữ nhật với cường độ dâng mực nước q_r = Q(t)/A_hộp (với 1 km² = 10⁶ m²) cộng vào vế phải phương trình (2), giữ vận tốc ngang khởi tạo bằng 0 nhằm tránh sốc bước thời gian CFL (5) [12].

Cặp thí nghiệm đối chứng BASE (DEM gốc) và CENTRAL (DEM đã đào B1 kèm các ô cầu cống) giữ nguyên mưa, lưu lượng, nhám Manning, thấm và điều kiện biên nhằm đánh giá riêng tác động thủy lực của bước đào lòng dẫn.

### 2.4.2. Phương pháp thành lập bản đồ độ sâu ngập và kiểm chứng thực tế

Từ kết quả BASE và CENTRAL, bước hậu xử lý lọc bỏ mặt nước thường xuyên (WF ≤ 0,5), trích xuất ngưỡng h > 0,3 m và phân thành 6 cấp độ sâu (0,3–0,5; 0,5–1,0; 1,0–2,0; 2,0–3,0; 3,0–5,0 và > 5,0 m) [11], kết hợp trường vận tốc |U| và lưu lượng đơn vị q = h·|U| để nhận diện hành lang thoát lũ và vùng ứ đọng.

Kết quả mô phỏng của hai kịch bản BASE và CENTRAL được đối chiếu với ba nguồn dữ liệu độc lập. Thứ nhất là mặt nạ ngập trích xuất từ ảnh Sentinel-1A SAR [9], đánh giá theo từng ô lưới qua các chỉ số TP, FP, FN, CSI, F1, Precision và Recall trước và sau khi lọc nhiễu bóng sườn núi bằng chỉ số HAND [15] (đồng thời lưu ý hạn chế bỏ sót ngập do tán xạ góc đôi tại khu dân cư của ảnh radar [2], [4], [10]).

Thứ hai là số liệu diện tích ngập và cấp độ sâu theo đơn vị hành chính từ bản đồ 1:10.000 kết hợp 109 điểm GPS/RTK của Lê Đức Hạnh và cộng sự (2022) [2]. Thứ ba là tập 20 bản ghi vết lũ (17 tọa độ duy nhất do làm tròn 0,01°) dọc bờ Nam sông Ba của Lương Hữu Dũng và cộng sự (2024) [1], đánh giá xu thế dốc mặt nước theo Bias, MAE, RMSE và R tại trung vị các ô ngập (h > 0,1 m) trong cửa sổ 31 × 31 ô (kiểm tra độ nhạy từ 15 × 15 tới 41 × 41 ô bao phủ khoảng sai số tọa độ ±550 m).
