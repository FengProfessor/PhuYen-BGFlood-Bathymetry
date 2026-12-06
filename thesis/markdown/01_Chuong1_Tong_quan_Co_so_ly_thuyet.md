# Chương 1: Tổng quan tài liệu và cơ sở lý thuyết

## 1.1. Tổng quan về ngập lụt và tình hình nghiên cứu

### 1.1.1. Khái niệm lũ lụt và đặc điểm ngập lụt ven biển miền Trung

Lũ là hiện tượng lưu lượng và mực nước sông dâng nhanh do mưa lớn hoặc xả điều tiết hồ chứa thượng nguồn; khi vượt khả năng tải của lòng dẫn kết hợp mưa tại chỗ và triều cao, nước tràn bờ gây ngập lụt vùng trũng hạ du.

Mức độ nguy hiểm phụ thuộc vào độ sâu h, vận tốc |U|, lưu lượng đơn vị q và thời gian duy trì ngập [1], [2]. Tại đồng bằng Tuy Hòa – Phú Yên, địa hình dốc gấp từ Trường Sơn xuống dải trũng ven biển bị chắn bởi cồn cát và nền Quốc lộ 1A – đường sắt, ép dòng lũ thoát qua hai cửa hẹp nên mô hình hai chiều phải mô tả đồng thời dòng chảy lòng sông lẫn tràn bãi [1], [2].

### 1.1.2. Tình hình nghiên cứu ngoài nước

Trong nghiên cứu ngập lụt hiện nay, hai hướng tiếp cận thường được kết hợp là giám sát phạm vi mặt nước bằng ảnh radar Sentinel-1 SAR xuyên mây [4], [9] (chu kỳ chụp lặp 6–12 ngày, chưa đo trực tiếp độ sâu và vận tốc) và tính toán dòng chảy bằng mô hình thủy động lực hai chiều. Trước hạn chế về chi phí bản quyền hoặc thời gian chạy CPU của MIKE FLOOD, HEC-RAS 2D và LISFLOOD-FP trên miền hàng triệu ô lưới 30 m [1], [10], [11], Bosserelle và cộng sự (2022) phát triển mô hình mã nguồn mở BG_Flood giải hệ phương trình nước nông 2D bằng lược đồ thể tích hữu hạn bậc hai trên lưới chia khối 16 × 16 ô chạy song song trên GPU [12].

Về dữ liệu địa hình, Nguyen và cộng sự (2026) chỉ ra rằng DEM vệ tinh thiếu phần địa hình đáy sông dưới mặt nước nên gây tràn bờ sớm nếu không ước lượng bổ sung độ sâu lòng dẫn [8]; Hawker và cộng sự (2024) khi đánh giá Copernicus DEM và Sentinel-1 tại Việt Nam cũng nhấn mạnh cần kiểm chứng đồng thời cao độ mặt nước, độ sâu và sai số tán xạ radar dưới thảm thực vật [10].

### 1.1.3. Tình hình nghiên cứu trong nước và hướng tiếp cận của đồ án

Ở trong nước, ảnh Sentinel-1 kết hợp GIS và DEM đã được ứng dụng tại Bình Định [5], Đồng bằng sông Cửu Long [13] và kết hợp số liệu vết lũ tại Quảng Nam [14]. Riêng tại đồng bằng Tuy Hòa – Phú Yên trong đợt lũ 26–30/11/2021, Lê Đức Hạnh và cộng sự (2022) phối hợp Sentinel-1, 109 điểm đo GPS/RTK và bản đồ 1:10.000 lập bản đồ diện tích ngập các địa phương [2]; Nguyễn Thị Minh Tâm và cộng sự (2023) xây dựng bản đồ nhám Manning từ lớp phủ cho mô hình thủy lực [11]; còn Lương Hữu Dũng và cộng sự (2024) dùng 59 mặt cắt đo đạc thực địa chạy HEC-RAS 1D/2D và khảo sát 20 vết lũ dọc sông Ba [1].

Khi không có bình đồ đo sâu toàn vùng, đồ án sử dụng mô hình nước nông hai chiều đầy đủ BG_Flood trên GPU ở độ phân giải 30 m kết hợp đào hạ thấp lòng sông có ràng buộc bảo vệ công trình trên nền Copernicus DEM, sau đó đối chiếu đa nguồn với ảnh Sentinel-1 và hai bộ số liệu thực địa công bố trên [1], [2].

## 1.2. Cơ sở lý thuyết về viễn thám, GIS và dữ liệu địa hình DEM

### 1.2.1. Viễn thám radar (SAR) và ảnh vệ tinh Sentinel-1

Trong điều kiện mây bão kéo dài, cảm biến radar chủ động Sentinel-1 băng tần C (tần số 5,405 GHz, chế độ IW, độ phân giải mặt đất ~10 m) cho phép quan trắc mặt nước bất kể ngày đêm [4], [5], [9].

Khả năng tách mặt nước dựa trên tán xạ ngược σ⁰ (dB) (Hình 1.1) [4]: đất khô, đồng ruộng tạo tán xạ khuếch tán sáng; mặt nước phẳng gây phản xạ gương cho σ⁰ rất tối (−15 đến −25 dB); còn nhà cửa, cây cao trên nước gây phản xạ góc đôi rất sáng khiến SAR dễ bỏ sót ngập trong đô thị [2], [4].

*Hình 1.1: Minh họa cơ chế tán xạ sóng radar Sentinel-1 trên mặt đất khô, mặt nước ngập phẳng và vùng nhà cửa, cây cao (Nguồn: Việt hóa từ [4])*

Sau bước hiệu chỉnh quỹ đạo, lọc nhiễu đốm và hiệu chỉnh bức xạ địa hình (RTC), ảnh σ⁰ được tách nhị phân bằng ngưỡng Otsu [5]. Để loại trừ các vùng tối do bóng địa hình trên sườn núi dốc, quy trình kết hợp thêm chỉ số Độ cao so với dòng chảy gần nhất (Height Above the Nearest Drainage – HAND) [15] đo chênh cao thẳng đứng Δz_HAND (m) tới ô dòng chảy gần nhất theo hướng dốc: vùng bãi bồi có giá trị HAND thấp được giữ lại, còn sườn núi cao (HAND > 15 m) bị loại bỏ [15].

### 1.2.2. Hệ thống thông tin địa lý, tham số hóa bề mặt và cơ sở dữ liệu

GIS đồng bộ hai mô hình dữ liệu về cùng hệ quy chiếu tọa độ (như hệ phẳng WGS 84 / UTM múi 49 Bắc – EPSG:32649 cho các bộ dữ liệu vệ tinh mở) và tâm lưới [16]: vector (điểm, đường, vùng gắn bảng thuộc tính cho sông suối, công trình, vết lũ, ranh giới) và raster (ma trận 30 × 30 m cho DEM, độ dốc, lớp phủ, nhám và độ sâu ngập).

Từ lớp phủ ESA WorldCover [17], bước tham số hóa gán hệ số nhám Manning n (s/m^1/3) kèm hiệu chỉnh bù vi địa hình trên đồng bằng [11], biên tập lớp thấm tham chiếu gồm tổn thất ban đầu IL (mm) và tốc độ thấm liên tục CL (mm/h) để quy đổi sang cường độ thấm I (m/s) trong phương trình (2) theo hệ số 1 mm/h = 1/(3,6 × 10⁶) m/s [12], đồng thời tạo mặt nạ mặt nước thường xuyên WF để tách sông hồ sẵn có khỏi vùng đất ngập lũ.

Để quản lý tập trung toàn bộ dữ liệu sau mô phỏng thay cho tệp rời rạc, kho dữ liệu được đóng gói theo chuẩn OGC GeoPackage (.gpkg) trên nền SQLite [16]: tích hợp vector gắn chỉ mục không gian R-tree (tăng tốc ST_Within, ST_Intersects), bảng thuộc tính khóa chính nguyên (INTEGER PRIMARY KEY), khung nhìn SQL Views và siêu dữ liệu ISO 19115, liên kết theo đường dẫn tương đối với các tệp ảnh GeoTIFF 30 m nén DEFLATE [16].

### 1.2.3. Mô hình số độ cao (DEM) và hạn chế thiếu lòng dẫn dưới mặt nước

Trong mô hình 2D, DEM quyết định trực tiếp hướng chảy, tiết diện thoát lũ và độ sâu ngập [10]. Cần phân biệt Mô hình số bề mặt (DSM, bao gồm cả tán cây, mái công trình và mặt nước) với Mô hình số địa hình mặt đất (DTM); dữ liệu Copernicus DEM GLO-30 thu nhận từ radar băng tần X thực chất thuộc loại DSM [10], [18].

Do sóng radar băng tần X không xuyên qua mặt nước và vùng sông hồ trong DEM vệ tinh được gán phẳng theo cao độ mặt nước lúc chụp, dữ liệu gặp ba hạn chế khi đưa vào mô phỏng thủy lực [8], [10]: sai số dương tại khu vực rừng cây và đô thị, gờ cao giả tại các cầu cống nhỏ (≤ 4 ô) chắn ngang suối, và thiếu phần lòng dẫn nằm dưới mặt nước trên các sông lớn (Hình 1.2) gây tràn bờ sớm.

*Hình 1.2: Mặt cắt ngang qua hạ lưu sông Ba (Đông WGS 84 / UTM 49N: 314,1 km) trích xuất từ Copernicus DEM 30 m gốc (BASE), đáy lòng máng cosin (CENTRAL) và mặt nước tại 102 giờ*

## 1.3. Cơ sở lý thuyết mô hình thủy động lực hai chiều BG_Flood

### 1.3.1. Hệ phương trình nước nông hai chiều (SWE)

Tại mỗi ô lưới (x, y) ở thời điểm t, gọi z (m) là cao độ đáy và h ≥ 0 (m) là chiều sâu nước; cao độ mặt nước η = z + h thỏa mãn đồng nhất thức biến thiên [6], [12]:

$$
h = \eta - z; \qquad \Delta h = \Delta \eta - \Delta z \qquad (1)
$$

Theo (1), đào hạ đáy hợp lý (Δz < 0) làm tăng chiều sâu dẫn dòng (Δh > 0) và hạ mặt nước (Δη < 0) dọc đoạn khơi sâu, hạn chế tràn bờ sớm. Độ lớn vận tốc là |U| = √(u² + v²) (m/s) và lưu lượng đơn vị cục bộ q = h · |U| (m²/s), phân biệt với tổng lưu lượng mặt cắt Q (m³/s).

Hệ phương trình nước nông Saint-Venant (2D SWE) dựa trên bảo toàn khối lượng và động lượng gồm phương trình liên tục (2) [6], [12]:

$$
\frac{\partial h}{\partial t} + \frac{\partial (hu)}{\partial x} + \frac{\partial (hv)}{\partial y} = R - I + q_r \qquad (2)
$$

Trong đó h là chiều sâu, (u, v) là vận tốc trung bình theo chiều sâu, R (m/s) là cường độ mưa, I (m/s) là tổn thất thấm và q_r (m/s) là nguồn xả sông thẳng đứng [12]. Hai phương trình động lượng theo phương x, y là:

$$
\frac{\partial (hu)}{\partial t} + \frac{\partial (hu^2 + \frac{1}{2}gh^2)}{\partial x} + \frac{\partial (huv)}{\partial y} = -gh\frac{\partial z}{\partial x} - gh S_{fx} \qquad (3)
$$

$$
\frac{\partial (hv)}{\partial t} + \frac{\partial (huv)}{\partial x} + \frac{\partial (hv^2 + \frac{1}{2}gh^2)}{\partial y} = -gh\frac{\partial z}{\partial y} - gh S_{fy} \qquad (4)
$$

Với g = 9,81 m/s², −gh ∂z/∂x, −gh ∂z/∂y là thành phần trọng lực theo dốc đáy và S_fx = n²u√(u² + v²)/h^4/3, S_fy = n²v√(u² + v²)/h^4/3 là độ dốc ma sát đáy Manning [6], [12].

### 1.3.2. Lưới thể tích hữu hạn, điều kiện ổn định CFL và khối GPU của BG_Flood

Mô hình BG_Flood giải hệ (2)–(4) bằng lược đồ thể tích hữu hạn bậc hai Kurganov–Petrova bảo toàn trạng thái tĩnh, ngưỡng khô – ướt ε = 0,0001 m (tính vận tốc khi h > 0,001 m), tái tạo Minmod (θ = 1,3) tại tâm ô Δx = Δy = 30 m (Hình 1.3a) và tích phân Predictor–Corrector [12]. Bước thời gian Δt co giãn theo điều kiện ổn định CFL [12]:

$$
\Delta t \le C \cdot \min_{i,j} \left( \frac{\Delta x}{|u| + \sqrt{gh}}, \; \frac{\Delta y}{|v| + \sqrt{gh}} \right) \qquad (5)
$$

Với C = 0,5 và vận tốc sóng √(gh), trên lưới 30 m tại Phú Yên Δt đạt trung bình ~0,41 giây/bước. Trên GPU (Hình 1.3b), miền tính chia thành các khối 16 × 16 = 256 ô bọc viền halo 1 ô (mảng 18 × 18), tự động loại khối khô dưới mặt nạ lọc đáy [12]. Bản triển khai GPU Python/CuPy nhánh R2 bổ sung tham số minmask và hoán đổi quy ước mã biên loại 1 (mực nước cho trước) với loại 2 (thoát tự do) so với tài liệu C++ gốc [12].

![Hình 1.3: Biến trạng thái tại tâm ô 30 × 30 m kèm 4 thông lượng cạnh và cấu trúc khối 16 × 16 ô bọc viền đệm halo (18 × 18) trên GPU của BG_Flood (Biên soạn từ [12])](../../docs/figures/fig03_gpu_halo_grid.png)

*Hình 1.3: Biến trạng thái tại tâm ô 30 × 30 m kèm 4 thông lượng cạnh và cấu trúc khối 16 × 16 ô bọc viền đệm halo (18 × 18) trên GPU của BG_Flood (Biên soạn từ [12])*

## 1.4. Cơ sở ước lượng độ sâu lòng sông và chỉ số đánh giá

### 1.4.1. Quan hệ hình học thủy lực ước tính độ sâu lòng dẫn

Khi thiếu bình đồ đo sâu, độ sâu tim sông đại diện d (m) được ước lượng từ quan hệ thủy lực [6], [8]. Các đoạn phi thủy triều dốc dương (d ≥ 0,10 m, nhám n = 0,035 s/m^1/3, độ dốc thủy lực S > 0) giải theo phương trình Manning [6], [8]:

$$
Q = \frac{1}{n} A R_h^{2/3} \sqrt{S}; \qquad A = W d; \qquad R_h = \frac{W d}{W + 2d} \qquad (6)
$$

Với A = W · d và bán kính thủy lực R_h. Các đoạn thủy triều hoặc mặt nước phẳng áp dụng biến thể hàm lũy thừa [8] hiệu chỉnh từ HydroMT [19]:

$$
d = c \cdot Q^f = 0{,}27 \cdot Q^{0{,}30} \qquad (7)
$$

Thay cho công thức gốc (c = 0,27, f = 0,30 theo Q_bf kèm sàn 1,0 m [19]), đồ án dùng lưu lượng trung bình nhiều năm Q_mean [7] và bỏ sàn 1,0 m để giữ ước lượng cận dưới an toàn, tránh đào quá sâu ở các nhánh nhỏ.

### 1.4.2. Các chỉ số định lượng đánh giá kết quả mô phỏng

Trên chuỗi cao độ vết lũ thực địa ηthực đo,k so với mô phỏng ηmô phỏng,k (N điểm), đồ án đánh giá đồng thời sai số cao độ và tương quan xu thế qua bốn chỉ số gồm Bias = Σ(ηmô phỏng,k − ηthực đo,k)/N, MAE = Σ|ηmô phỏng,k − ηthực đo,k|/N, RMSE = √(Σ(ηmô phỏng,k − ηthực đo,k)²/N) và hệ số tương quan Pearson R. Với ảnh Sentinel-1 SAR (ngưỡng h > 0,3 m), bốn nhóm TP, FP, FN, TN xác định CSI, F1, Precision và Recall [5], [10]:

$$
\mathrm{CSI} = \frac{\mathrm{TP}}{\mathrm{TP} + \mathrm{FP} + \mathrm{FN}}; \qquad F_1 = \frac{2\,\mathrm{TP}}{2\,\mathrm{TP} + \mathrm{FP} + \mathrm{FN}} \qquad (8)
$$

$$
\mathrm{Precision} = \frac{\mathrm{TP}}{\mathrm{TP} + \mathrm{FP}}; \qquad \mathrm{Recall} = \frac{\mathrm{TP}}{\mathrm{TP} + \mathrm{FN}} \qquad (9)
$$

Các chỉ số (8)–(9) nhận giá trị từ 0 đến 1 (0%–100%), kết hợp cùng Bias, MAE, RMSE và R để đánh giá kết quả mô phỏng của hai kịch bản BASE và CENTRAL.
