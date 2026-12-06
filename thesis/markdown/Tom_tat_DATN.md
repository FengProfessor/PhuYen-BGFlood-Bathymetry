# TÓM TẮT ĐỒ ÁN TỐT NGHIỆP ĐẠI HỌC HỆ CHÍNH QUY

- **Đề tài:** Nghiên cứu ứng dụng mô hình thủy động lực kết hợp hiệu chỉnh DEM trong thành lập bản đồ độ sâu ngập lụt
- **Sinh viên:** Võ Tá Phong · **Ngành:** Công nghệ Hàng không Vũ trụ – VNU-UET (2026)

---

**Mở đầu**

**1. Đặt vấn đề**

Khu vực duyên hải Nam Trung Bộ có địa hình dốc từ Đông Trường Sơn xuống các đồng bằng hẹp ven biển nên khi mưa lớn diện rộng trùng với thời điểm xả lũ hồ chứa thượng nguồn, nước dồn nhanh gây ngập sâu vùng hạ du. Đợt mưa lũ ngày 26–30/11/2021 tại tỉnh Phú Yên (mưa trạm đạt 671,8–683 mm, đỉnh lũ vượt báo động 3 là 0,9 m) đã làm ngập khoảng 17.845 ngôi nhà và hơn 1.800 ha lúa, hoa màu.

Ảnh vệ tinh radar Sentinel-1 SAR có khả năng quan trắc mặt nước xuyên mây nhưng chỉ ghi nhận hiện trạng rời rạc theo chu kỳ quỹ đạo và không đo trực tiếp chiều sâu ngập hay vận tốc dòng chảy. Để mô phỏng liên tục diễn biến ngập lụt theo thời gian, đồ án thực hiện đề tài: “Nghiên cứu ứng dụng mô hình thủy động lực kết hợp hiệu chỉnh DEM trong thành lập bản đồ độ sâu ngập lụt”, áp dụng thực nghiệm cho đợt lũ tháng 11/2021 tại hạ lưu sông Ba – tỉnh Phú Yên.

**2. Mục tiêu và nội dung nghiên cứu**

Mục tiêu của đồ án là kết hợp mô hình thủy động lực hai chiều mã nguồn mở BG_Flood chạy trên GPU với quy trình đào hạ thấp lòng sông trên Copernicus DEM và bộ dữ liệu GIS 30 m nhằm mô phỏng diễn biến ngập lụt đợt lũ 26–30/11/2021 tại hạ lưu sông Ba – tỉnh Phú Yên, thành lập bản đồ phân cấp độ sâu ngập và trường dòng chảy, đánh giá tác động thủy lực của bước hiệu chỉnh DEM, kiểm chứng đa nguồn và đóng gói toàn bộ dữ liệu vào GeoDatabase trên QGIS.

✓ Hệ thống hóa cơ sở lý thuyết về viễn thám radar Sentinel-1, GIS – GeoDatabase, hạn chế của DEM vệ tinh, hệ phương trình nước nông 2D SWE, cơ chế lưới khối GPU của BG_Flood và ước lượng độ sâu lòng dẫn.

✓ Chuẩn hóa đồng bộ bộ dữ liệu mở GIS 30 m trên hệ tọa độ phẳng WGS 84 / UTM múi 49 Bắc (EPSG:32649) gồm địa hình, lớp phủ, nhám Manning, mạng sông – đập, mưa ERA5 hiệu chỉnh, lưu lượng 4 nguồn sông và dữ liệu kiểm chứng.

✓ Xây dựng thuật toán đào mặt cắt lòng máng hình cosin kèm ba điều kiện an toàn trên DEM (đối chứng trên kênh mẫu) và thiết lập mô hình BG_Flood trên GPU (Python/CuPy).

✓ Thực nghiệm mô phỏng hai kịch bản đối chứng BASE và CENTRAL; lập bản đồ 6 cấp độ sâu ngập cùng trường vận tốc, lưu lượng đơn vị; kiểm chứng với ảnh Sentinel-1A SAR và số liệu thực địa; đóng gói GeoDatabase chuẩn OGC GeoPackage trong QGIS.

**3. Đối tượng và phạm vi nghiên cứu**

✓ Đối tượng: quá trình dòng chảy ngập lụt 2D (độ sâu h, mặt nước η, vận tốc |U|, lưu lượng đơn vị q), quy trình đào lòng dẫn trên DEM và cấu trúc GeoDatabase chuẩn OGC GeoPackage.

✓ Phạm vi không gian và thời gian: lưới đều 2.100 × 2.100 ô độ phân giải 30 m (63 × 63 km = 3.969 km², WGS 84 / UTM 49N – EPSG:32649) phủ hạ lưu sông Ba – đồng bằng Tuy Hòa; mô phỏng 35 mốc (3–105 giờ) đợt lũ 26–30/11/2021, mốc đối chiếu chính 102 giờ (06:00 ngày 30/11) ứng với ảnh Sentinel-1A (05:36).

**4. Quan điểm và phương pháp nghiên cứu**

Đồ án tiếp cận theo hướng thực nghiệm đối chứng: giữ nguyên biên mưa, lưu lượng, nhám và cấu hình bộ giải giữa hai kịch bản địa hình gốc (BASE) và địa hình đã đào lòng sông (CENTRAL), kết hợp bốn nhóm phương pháp gồm kế thừa dữ liệu mở và số liệu thực địa công bố, xử lý dữ liệu GIS và viễn thám trên QGIS/Python, mô phỏng thủy động lực 2D trên GPU và đóng gói, truy vấn SQL trong GeoPackage.

**5. Ý nghĩa khoa học và thực tiễn của đề tài**

Đồ án đánh giá định lượng tác động thủy lực khi khơi sâu lòng dẫn bị thiếu trên DEM vệ tinh và thử nghiệm quy trình tích hợp dữ liệu mở 30 m cho mô phỏng ngập lụt trên GPU, đồng thời cung cấp bộ bản đồ độ sâu ngập cùng kho GeoDatabase phục vụ tra cứu tham khảo kịch bản ngập lụt tại Phú Yên.

**6. Cấu trúc của đồ án**

✓ Chương 1: Tổng quan tài liệu và cơ sở lý thuyết về ngập lụt, viễn thám SAR, GIS – GeoDatabase, mô hình thủy động lực BG_Flood và ước lượng độ sâu lòng sông.

✓ Chương 2: Phương pháp nghiên cứu, quy trình chuẩn hóa GIS, đào hạ thấp lòng dẫn trên DEM và thiết lập – kiểm chứng mô hình BG_Flood.

✓ Chương 3: Kết quả thực nghiệm ứng dụng mô hình thủy động lực kết hợp hiệu chỉnh DEM trong thành lập bản đồ độ sâu ngập lụt (kèm đánh giá trường dòng chảy, kiểm chứng đa nguồn và báo cáo GeoDatabase trên QGIS).

**Chương 1: Tổng quan tài liệu và cơ sở lý thuyết**

**1.1. Tổng quan nghiên cứu ngập lụt và hướng tiếp cận**

Trong nghiên cứu ngập lụt hiện nay, hai hướng tiếp cận thường được kết hợp là giám sát phạm vi mặt nước bằng ảnh radar Sentinel-1A SAR (quan trắc xuyên mây với chu kỳ lặp 6–12 ngày, chưa đo trực tiếp độ sâu và vận tốc) và tính toán dòng chảy bằng mô hình thủy động lực hai chiều. Nhằm rút ngắn thời gian chạy mô hình trên lưới chi tiết so với tính toán tuần tự trên CPU, Bosserelle và cộng sự (2022) phát triển mô hình mã nguồn mở BG_Flood giải hệ phương trình nước nông 2D bằng lược đồ thể tích hữu hạn bậc hai trên cấu trúc lưới chia khối GPU 16 × 16 ô. Về dữ liệu địa hình, Nguyen và cộng sự (2026) cùng Hawker và cộng sự (2024) chỉ ra rằng DEM vệ tinh thiếu phần đáy sông dưới mặt nước nên dễ gây tràn bờ sớm nếu không ước lượng bổ sung độ sâu lòng dẫn.

Tại Việt Nam và ngay trên khu vực hạ lưu sông Ba – đồng bằng Tuy Hòa, Lê Đức Hạnh và cộng sự (2022) đã kết hợp ảnh Sentinel-1, bản đồ địa hình 1:10.000 và 109 điểm đo GPS/RTK để lập bản đồ ngập đợt lũ tháng 11/2021; Lương Hữu Dũng và cộng sự (2024) ứng dụng mô hình HEC-RAS 1D/2D dựa trên 59 mặt cắt đo đạc thực địa và khảo sát 20 vết lũ dọc sông Ba. Kế thừa các nghiên cứu trên khi không có bình đồ đo sâu toàn vùng, đồ án triển khai mô phỏng thủy động lực hai chiều bằng BG_Flood ở độ phân giải 30 m trên nền dữ liệu mở kết hợp đào lòng dẫn cosin và đối chiếu đa nguồn.

**1.2. Cơ sở viễn thám SAR, GIS – GeoDatabase và dữ liệu DEM**

Trong điều kiện mưa bão nhiều mây, ảnh radar băng tần C Sentinel-1A IW (độ phân giải gốc 10 m) phân biệt mặt nước dựa trên tán xạ ngược σ⁰ (dB): mặt đất ẩm có tán xạ khuếch tán sáng, mặt nước ngập phẳng cho phản xạ gương tối (−15 đến −25 dB), còn nhà cửa và tán cây gây phản xạ góc đôi rất sáng khiến radar dễ bỏ sót nước ngập trong đô thị. Trên vùng đồi núi dốc, sườn núi khuất tia chiếu tạo vùng tối do bóng địa hình; kết hợp phân ngưỡng tự động Otsu với chỉ số Độ cao so với dòng chảy gần nhất (HAND, đo chênh cao thẳng đứng so với ô dòng chảy gần nhất) giúp giữ đúng vùng bãi bồi trũng và loại trừ nhiễu bóng sườn núi.

Về quản lý dữ liệu không gian, hệ thống GIS giúp đồng bộ dữ liệu vector và raster về cùng khung lưới, chuyển đổi lớp phủ ESA WorldCover sang bản đồ hệ số nhám Manning n và tham số thấm, rồi đóng gói toàn bộ đầu vào, kết quả và kiểm chứng vào mô hình Cơ sở dữ liệu địa lý chuẩn OGC GeoPackage (.gpkg) tích hợp chỉ mục R-tree, khóa chính nguyên, khung nhìn SQL và siêu dữ liệu ISO 19115 trong QGIS 3.44.

Đối với dữ liệu địa hình, các bộ DEM vệ tinh như Copernicus DEM GLO-30 thực chất là mô hình số bề mặt (DSM). Vì sóng radar băng X không xuyên qua mặt nước nên toàn bộ tuyến sông lớn chỉ ghi nhận cao độ mặt nước lúc chụp mà thiếu phần lòng dẫn bên dưới (Hình 1.1), làm giảm tiết diện thoát lũ và gây tràn bờ sớm nếu đưa trực tiếp vào mô hình.

*Hình 1.1: Mặt cắt ngang hạ lưu sông Ba từ Copernicus DEM gốc (BASE), đáy cosin (CENTRAL) và mực nước 102 giờ*

**1.3. Mô hình thủy động lực BG_Flood và ước lượng độ sâu lòng dẫn**

Tại mỗi ô lưới 30 × 30 m, gọi z (m) là cao độ đáy và h ≥ 0 (m) là chiều sâu nước, cao độ mặt nước η = z + h thỏa mãn đồng nhất thức biến thiên khi đào đáy (nếu đào sâu hợp lý Δz < 0 thì chiều sâu dẫn dòng tăng Δh > 0 và mặt nước hạ thấp Δη < 0):

$$
h = \eta - z; \qquad \Delta h = \Delta \eta - \Delta z \qquad (1)
$$

Hệ phương trình nước nông 2D (Saint-Venant) mô tả biến thiên chiều sâu h, vận tốc (u, v), cường độ mưa R (m/s), tổn thất thấm I (m/s), nguồn xả lũ thẳng đứng q_r (m/s) và độ dốc ma sát đáy Manning S_fx, S_fy:

$$
\frac{\partial h}{\partial t} + \frac{\partial (hu)}{\partial x} + \frac{\partial (hv)}{\partial y} = R - I + q_r \qquad (2)
$$

$$
\frac{\partial (hu)}{\partial t} + \frac{\partial (hu^2 + \frac{1}{2}gh^2)}{\partial x} + \frac{\partial (huv)}{\partial y} = -gh\frac{\partial z}{\partial x} - gh S_{fx} \qquad (3)
$$

$$
\frac{\partial (hv)}{\partial t} + \frac{\partial (huv)}{\partial x} + \frac{\partial (hv^2 + \frac{1}{2}gh^2)}{\partial y} = -gh\frac{\partial z}{\partial y} - gh S_{fy} \qquad (4)
$$

Mô hình BG_Flood giải hệ (2)–(4) bằng lược đồ thể tích hữu hạn Kurganov–Petrova bậc hai (ngưỡng khô – ướt 0,0001 m; giới hạn độ dốc Minmod θ = 1,3), lưu biến tại tâm ô và tự động co giãn bước thời gian Δt theo điều kiện ổn định CFL (C = 0,5):

$$
\Delta t \le C \cdot \min_{i,j} \left( \frac{\Delta x}{|u| + \sqrt{gh}}, \; \frac{\Delta y}{|v| + \sqrt{gh}} \right) \qquad (5)
$$

Trên GPU, miền tính chia thành các khối 16 × 16 = 256 ô bọc thêm lớp viền đệm halo 1 ô (mảng 18 × 18), tự động loại bỏ các khối khô hoặc nằm dưới ngưỡng lọc đáy để tính toán song song các biến trạng thái trên GPU. Với ước lượng độ sâu lòng sông đại diện d khi thiếu bình đồ đo sâu, các đoạn phi thủy triều dốc dương (d ≥ 0,10 m) giải theo công thức Manning, còn các đoạn chịu ảnh hưởng thủy triều hoặc mặt nước phẳng áp dụng biến thể hàm lũy thừa hiệu chỉnh từ HydroMT dùng lưu lượng trung bình nhiều năm Q_mean và bỏ ngưỡng sàn 1,0 m. Kết quả mô phỏng được đánh giá theo Sai số (Bias, MAE, RMSE, R) trên cao độ mực nước và các chỉ số trùng khớp không gian CSI = TP/(TP+FP+FN), F1, Precision, Recall.

**Chương 2: Phương pháp nghiên cứu và quy trình thực hiện**

**2.1. Sơ đồ tổng thể quy trình nghiên cứu**

Quy trình thực hiện gồm năm bước chính (Hình 2.1): (1) đồng bộ 8 nhóm dữ liệu mở trên lưới 30 m (WGS 84 / UTM 49N – EPSG:32649); (2) đào mặt cắt lòng máng hình cosin cho 41 đoạn sông lớn B1 kèm 66 ô mở thông cầu cống, giữ nguyên đập Đồng Cam và giới hạn sàn đáy −3,50 m để tạo cặp địa hình BASE/CENTRAL; (3) giải 2D SWE trên GPU (3–105h); (4) phân tích truyền lũ, trường dòng chảy, bản đồ 6 cấp độ sâu và kiểm chứng đa nguồn; (5) chuẩn hóa vào GeoDatabase trên QGIS.

![Hình 2.1: Sơ đồ tổng thể quy trình nghiên cứu và đóng gói dữ liệu của đồ án](../../docs/figures/fig02_workflow.png)

*Hình 2.1: Sơ đồ tổng thể quy trình nghiên cứu và đóng gói dữ liệu của đồ án*

**2.2. Quy trình biên tập bộ dữ liệu GIS 30 m và đóng gói GeoDatabase**

Dữ liệu mở được chuẩn hóa theo ba bước bằng QGIS 3.44 và Python (GDAL/Rasterio): (i) tái chiếu về hệ tọa độ phẳng WGS 84 / UTM múi 49 Bắc (EPSG:32649), cắt lưới 30 × 30 m chuẩn EGM2008 và đối chiếu tọa độ khi chuyển đổi giữa góc trên bên trái của GeoTIFF và tâm ô lưới thể tích hữu hạn để tránh lệch nửa bước lưới (~21,21 m); (ii) tính độ dốc, chỉ số HAND 30 m, bản đồ nhám Manning cơ sở (nhân ×1,5 tại đồng bằng hạ du, trần 0,150 s/m^1/3), tỷ lệ mặt nước thường xuyên WF (chia tách WF > 0,5 khỏi đất liền WF ≤ 0,5) và lớp thấm tham chiếu IL/CL từ 9 điểm ảnh WorldCover 10 m; (iii) hiệu chỉnh chuỗi mưa giờ ERA5 ×2,0, gắn tọa độ 4 nguồn sông, lọc ảnh Sentinel-1A SAR bằng Otsu–HAND, và đóng gói toàn bộ 31 lớp/bảng vào OGC GeoPackage (.gpkg) liên kết 19 GeoTIFF DEFLATE kèm chỉ mục R-tree, 4 khung nhìn SQL và siêu dữ liệu ISO 19115.

**2.3. Phương pháp đào hạ thấp lòng sông (khoét đáy) trên DEM**

Từ mạng tim sông HydroRIVERS và mặt nạ tần suất nước nhiều năm (≥ 20%), quy trình lọc các đoạn sông tự nhiên rộng W ≥ 60 m (phạm vi B1, loại kênh tưới và đầm phá đáy phẳng), kết hợp mở thông các cụm cầu cống hẹp (≤ 4 ô) chắn ngang dòng chảy. Độ sâu hạ đáy δz(s) theo khoảng cách ngang s từ tim sông được phân bố theo hàm cosin để giảm dần về 0 tại mép bờ:

$$
Q = \frac{1}{n} A R_h^{2/3} \sqrt{S}; \qquad A = W d; \qquad R_h = \frac{W d}{W + 2d} \qquad (6)
$$

Quá trình hiệu chỉnh đáy áp dụng ba điều kiện giới hạn: (1) chỉ hạ thấp, không đắp cao (δz_eff ≥ 0); (2) giới hạn sàn cao độ đáy z_floor = −3,50 m nhằm giữ đệm 0,50 m trên ngưỡng lọc −4,00 m của cửa biển; (3) giữ nguyên cao độ DEM gốc tại khu vực đập đầu mối Đồng Cam (δz = 0). Thí nghiệm kiểm chuẩn trên kênh mẫu 8.192 ô (Hình 2.2, Bảng 2.1) cho thấy mặt cắt cosin giữ nguyên thể tích đào 901.295 m³ giúp giảm 54,33% RMSE độ sâu (từ 0,175 xuống 0,080 m, IoU tăng 0,60 → 0,75), còn việc giữ nguyên ngưỡng chắn 24 ô giảm 60,28% sai số (IoU đạt 0,85).

![Hình 2.2: Hàm trọng số cosin (a), chặn sàn an toàn −3,50 m (b), mặt cắt sông Ba (c) và kiểm chứng kênh mẫu (d)](../../docs/figures/fig04_bathymetry_method1.jpg)

*Hình 2.2: Hàm trọng số cosin (a), chặn sàn an toàn −3,50 m (b), mặt cắt sông Ba (c) và kiểm chứng kênh mẫu (d)*

*Bảng 2.1: Kết quả đối chứng mặt cắt ngang lòng dẫn trên kênh mẫu 8.192 ô tại t = 3.600 s*

| **Phương án trên kênh mẫu (8.192 ô)** | **Thể tích đào (m³)** | **RMSE tại 3.600 s (m)** | **RMSE đỉnh (m)** | **IoU (h > 0,3 m)** |
| --- | --- | --- | --- | --- |
| Đào mặt cắt chữ nhật sâu đều 2,0 m | 1.785.600 | 0,175 | 0,190 | 0,60 |
| Đào đáy phẳng cùng thể tích (992 ô) | 901.295 | 0,175 | 0,190 | 0,60 |
| Đào mặt cắt lòng máng cosin (992 ô) | 901.295 | 0,080 (−54,33%) | 0,081 | 0,75 |

**2.4. Thiết lập mô hình BG_Flood trên GPU và phương pháp kiểm chứng**

Miền tính đặt biên Tây ngay sau hai hồ chứa điều tiết lớn (tường kín loại 0), mở rộng ba biên Đông, Bắc, Nam ra Biển Đông và hạ lưu (thoát tự do loại 2), khởi tạo mực nước tĩnh 1,0 m vùng biển – cửa sông và cấp lưu lượng 4 nguồn sông qua các vùng chữ nhật (hộp nguồn) phân bố đều nhằm tránh sốc bước thời gian CFL. Hai kịch bản BASE (DEM gốc) và CENTRAL (DEM đã đào B1 + 66 ô) chạy với cùng bộ thông số đầu vào, được kiểm chứng song song với ảnh Sentinel-1A SAR (lọc HAND ≤ 15 m), thống kê ngập 4 địa phương từ tài liệu công bố (Lê Đức Hạnh và cộng sự, 2022) và 20 bản ghi vết lũ dọc sông Ba (Lương Hữu Dũng và cộng sự, 2024).

**Chương 3: Kết quả thực nghiệm và thảo luận**

**3.1. Khu vực nghiên cứu và bộ dữ liệu GIS chuẩn hóa 30 m**

Khu vực thực nghiệm bao phủ hạ lưu sông Ba, sông Bàn Thạch, sông Kỳ Lộ và đồng bằng Tuy Hòa thuộc tỉnh Phú Yên trong khung tính toán 63 × 63 km (3.969 km², 2.100 × 2.100 ô 30 m; vùng đánh giá hợp lệ chung với ảnh Sentinel-1A rộng 2.563,43 km² = 2.848.260 ô). Địa hình chuyển tiếp gấp từ sườn núi phía Tây (cao tới 1.449,03 m) xuống châu thổ Tuy Hòa thấp phẳng (< 2°, 1–15 m) bị chắn dọc bờ bởi cồn cát, Quốc lộ 1A và đường sắt Bắc – Nam, buộc nước thoát qua cửa Đà Diễn và cửa Đà Nông. Tám nhóm dữ liệu đầu vào – kiểm chứng chuẩn hóa GIS 30 m được tóm tắt tại Bảng 3.1, Hình 3.1 và Hình 3.2.

*Bảng 3.1: Danh mục bộ dữ liệu không gian, thủy văn và kiểm chứng chuẩn hóa GIS 30 m*

| **Nhóm dữ liệu** | **Nguồn và quy chuẩn** | **Quy mô / dải giá trị chính** |
| --- | --- | --- |
| Địa hình và độ dốc | Copernicus DEM GLO-30 (30 m, EGM2008) | 2.100 × 2.100 ô; −3,00 đến 1.449,03 m; 0–56,08° |
| Chỉ số HAND 30 m | Tích lũy D8 từ DEM 30 m | 0–614,27 m (khoanh đới trũng bãi bồi ≤ 15 m) |
| Lớp phủ, WF và nhám | ESA WorldCover 2021 (10 → 30 m) | 8 mã lớp phủ; Manning 0,033–0,150 s/m^1/3 |
| Mạng sông và công trình | HydroRIVERS + mặt nước 30 m | 41 đoạn B1 (102,82 km) + giữ nguyên 187 ô đập Đồng Cam |
| Mưa và biên 4 sông | ERA5 (16 nút ×2,0) và hồ chứa | 344,71 mm mưa; 4 cửa Q(t) tổng 1.710,88 tr.m³ |
| Ảnh SAR và thực địa | Sentinel-1A (30/11) + RTK và vết lũ | SAR 516,84 km² gốc; 20 vết lũ (17 tọa độ), 4 huyện |

![Hình 3.1: Bốn lớp dữ liệu địa hình và mặt đệm 30 m sau chuẩn hóa GIS (DEM, Độ dốc, HAND, Manning n)](../../docs/figures/fig01_study_area.jpg)

*Hình 3.1: Bốn lớp dữ liệu địa hình và mặt đệm 30 m sau chuẩn hóa GIS (DEM, Độ dốc, HAND, Manning n)*

Trong giai đoạn 0–105 giờ đợt lũ 26–30/11/2021 (Hình 3.2b–c), tổng lượng nước cấp vào đạt 3.079,03 triệu m³, gồm 1.710,88 triệu m³ từ bốn cửa sông (Sông Ba Hạ 553,06; Hồ Sông Hinh 814,37 đạt đỉnh 4.007,14 m³/s ở 15h; Kỳ Lộ 200,22; nhánh Tuy An 143,24 triệu m³) và 1.368,15 triệu m³ từ mưa diện rộng ERA5 hiệu chỉnh ×2,0 (tổng 344,71 mm, đỉnh 8,51 mm/h ở 79h). Bước sang sáng 30/11, lưu lượng Sông Ba Hạ tăng nhanh đạt 5.000,00 m³/s ở mốc 102 giờ (đồng bộ cảnh ảnh SAR 05:36) và 6.857,14 m³/s ở 105 giờ (trước đỉnh xả thực tế 9.400 m³/s buổi chiều).

*Hình 3.2: Miền tính 63 × 63 km, điều kiện biên và diễn biến lưu lượng 4 cửa sông – mưa ERA5 (0–105 giờ)*

**3.2. Kết quả thiết lập mô hình và hiệu chỉnh địa hình lòng dẫn (CENTRAL)**

Áp dụng quy trình đào đáy ở Mục 2.3 chọn lọc được 41 đoạn sông chính phạm vi B1 dài 102,82 km (32 đoạn sông Ba, 6 đoạn Bàn Thạch, 3 đoạn Kỳ Lộ; thể tích đào 10,17 triệu m³ trên 18.320 ô) ghép 66 ô cầu cống (0,031 triệu m³) thành tổng thể tích 10,20 triệu m³ trên 18.385 ô (16,55 km²), giữ nguyên 187 ô khu vực đập Đồng Cam và duy trì đáy thấp nhất −1,15 m cao hơn ngưỡng sàn −3,50 m. Trên GPU (17.424 khối 16 × 16, ~14,89/16 GB VRAM), mô phỏng CENTRAL thực hiện 913.522 bước CFL (Δt TB 0,414 s) với 0 ô sâu âm, 0 NaN và sai lệch khép kín mặt nước ≤ 0,12 mm (lượng thoát ba biên mở ~2,98% tổng nguồn).

*Bảng 3.2: Thông số thiết lập chính và kết quả hiệu chỉnh DEM lòng dẫn tại Phú Yên*

| **Thông số / kết quả thiết lập và đào DEM** | **Giá trị định lượng thực tế (CENTRAL so với BASE)** |
| --- | --- |
| Khung lưới và chia khối GPU | 63 × 63 km (4,41 triệu ô 30 m) → 17.424 khối 16 × 16; 913.522 bước CFL |
| 4 hộp nguồn xả lũ (0–105h) | (1) Ba Hạ 1.496 ô (1,35 km²); (2) Sông Hinh 1.225 ô; (3) Kỳ Lộ 1.190 ô; (4) Tuy An 1.190 ô |
| Quy mô đào DEM lòng dẫn | 41 đoạn B1 (102,82 km) + 66 ô cầu cống = 18.385 ô (10,20 tr.m³); giữ nguyên 187 ô Đồng Cam |
| Biến đổi thủy lực lòng dẫn (102h) | Độ sâu TB 4,69 → 5,23 m; mặt nước Δη = −0,106 m; lưu lượng q: 6,175 → 6,735 m²/s (+9,07%) |
| Thay đổi diện tích ngập bãi tràn (102h) | 537,44 → 532,45 km² (−4,99 km²; đới trũng < 25 m giảm 4,62 km² = 92,7%) |

*Hình 3.3: Phân bố mức hạ đáy (a–b), chênh lệch độ sâu Δh (c) và cao độ mặt nước Δη tại 102 giờ (d)*

Tại mốc 102 giờ (Hình 3.3, Bảng 3.2), phương án CENTRAL tăng lưu lượng đơn vị trung bình trong lòng dẫn thêm +9,07% (từ 6,175 lên 6,735 m²/s), hạ thấp mực nước sông trung bình Δη = −0,106 m (dọc trung – hạ lưu hạ 10–25 cm) và làm giảm 4,99 km² diện tích đất ngập tràn bãi (từ 537,44 xuống 532,45 km² ở ngưỡng h > 0,3 m, đạt −5,51 km² hay −1,23% ở h > 0,5 m; trong đó riêng 4 huyện đồng bằng Tuy Hòa giảm 4,65 km², chủ yếu tại Tây Hòa −2,56 km² và Phú Hòa −1,56 km²). Riêng dải bờ Bắc cửa Đà Diễn xuất hiện hiện tượng nước dềnh nhẹ cục bộ trung bình +1,8 cm (10,26 km²) do dòng lũ dồn nhanh hơn về đoạn cửa sông bị thu hẹp bởi dải cồn cát.

**3.3. Kết quả mô phỏng truyền lũ, dòng chảy và bản đồ độ sâu ngập lụt**

Chuỗi 35 mốc (3–105 giờ, Hình 3.4) phản ánh bốn giai đoạn truyền lũ: (1) khởi phát 3–15h (16,17 → 52,29 km², phần lớn 43,91 km² tập trung trong thung lũng Sông Hinh – Đồng Xuân; chênh dương nhỏ 3–9h do 246 ô cửa biển dưới mực tĩnh 1,0 m mang mã WF ≤ 0,5); (2) mở rộng nhanh 15–57h gấp gần 8 lần lên ~450 km² khi mưa lớn ERA5 kết hợp lũ tràn bờ; (3) tích nước cận đỉnh 57–96h lên 524,06 km² (1.118,97 triệu m³); và (4) xung xả mạnh 96–105h đưa diện tích ngập đạt 532,45 km² (102h) và 540,14 km² (105h, 1.226,27 triệu m³) trong khi q lòng dẫn tăng nhanh từ 5,465 lên 8,231 m²/s.

*Hình 3.4: Diễn biến lan truyền sóng lũ CENTRAL qua 6 mốc thời gian (a–f), đường cong 35 khung (g) và chênh lệch (h)*

Tại mốc 102 giờ (Hình 3.5, Bảng 3.3), lưu lượng đơn vị trung bình q chênh lệch gần 15 lần giữa 15,64 km² lòng sông đào hạ (6,735 m²/s; trung vị vận tốc 0,90 m/s, phân vị 95% đạt 2,90 m/s) và 307,68 km² đồng bằng ngập thấp ứ đọng (0,451 m²/s; trung vị vận tốc 0,03 m/s nhưng ngập sâu trung bình 2,47 m do chắn cồn cát và nền Quốc lộ 1A). Bản đồ 6 cấp độ sâu ngập trên toàn miền ghi nhận 307,87 km² (57,82%) ngập sâu trên 1,0 m (tập trung ở 0,5–2,0 m chiếm 49,32%), và CENTRAL giảm diện tích ở cả năm cấp từ 0,5 m trở lên.

*Hình 3.5: Trường vận tốc |U| (a), lưu lượng đơn vị q (b) và bản đồ 6 cấp độ sâu ngập Tuy Hòa tại 102 giờ (c)*

*Bảng 3.3: Thống kê diện tích đất liền ngập (h > 0,3 m) theo 6 cấp độ sâu tại mốc 102 giờ*

| **Cấp độ sâu ngập (t ≈ 102h)** | **BASE (km²)** | **CENTRAL (km²)** | **Tỷ trọng (%)** | **Đặc trưng dòng chảy và không gian** |
| --- | --- | --- | --- | --- |
| 0,3 – 0,5 m | 88,16 | 88,68 | 16,65 | Rìa gò đồi và nền cao ven đô thị |
| 0,5 – 1,0 m | 138,01 | 135,90 | 25,52 | Cánh đồng bậc cao, khu dân cư dọc QL1A |
| 1,0 – 2,0 m | 128,31 | 126,71 | 23,80 | Đồng lúa Phú Hòa, Tây Hòa, Đông Hòa, Tuy Hòa |
| 2,0 – 3,0 m | 69,92 | 69,24 | 13,00 | Ruộng trũng bãi bồi sông Ba, Bàn Thạch |
| 3,0 – 5,0 m | 64,42 | 63,67 | 11,96 | Bồn trũng cổ ven sông và hạ lưu Kỳ Lộ – Tuy An |
| Ngập rất sâu > 5,0 m | 48,62 | 48,26 | 9,06 | Thung lũng dồn nước thượng lưu và sát lòng sông |
| **Tổng cộng (h > 0,3 m)** | **537,44** | **532,45** | **100,00** | **Giảm 4,99 km² ngập; 307,87 km² ngập sâu > 1,0 m** |

**3.4. Kiểm chứng kết quả mô phỏng với ảnh Sentinel-1A SAR và số liệu thực địa**

Đối chiếu với ảnh Sentinel-1A SAR chụp lúc 05:36 ngày 30/11/2021 trên 2.848.260 ô hợp lệ (Bảng 3.4, Hình 3.6), diện tích ngập mô phỏng đạt 500,89 km² ở BASE và 495,92 km² ở CENTRAL so với 516,84 km² trên mặt nạ SAR gốc (có bù trừ giữa FP và FN); chỉ số CSI đạt lần lượt 38,55% và 38,27%, còn F1 đạt 55,65% và 55,36%. Khi thực hiện phân tích độ nhạy lọc bỏ 105,54 km² điểm tối do bóng sườn núi bằng điều kiện HAND ≤ 15 m (Hình 3.6b, nơi 91,28% diện tích bị loại không ngập trên mô phỏng), CSI của BASE và CENTRAL tăng lên 42,93% và 42,63% trên toàn miền, hoặc đạt 47,79% và 47,48% trong đới địa hình thấp (Precision đạt 62,85%–62,91%). Vùng báo thừa FP tại đô thị Tuy Hòa xuất hiện do lưới 30 m chưa xét cống thoát nước và ảnh SAR bị phản xạ góc đôi giữa nhà cửa với mặt nước.

![Hình 3.6: Đối chiếu không gian với Sentinel-1A SAR trước (a) và sau lọc bóng núi HAND ≤ 15 m (b–c)](../../docs/figures/fig05_domain_forcing.jpg)

*Hình 3.6: Đối chiếu không gian với Sentinel-1A SAR trước (a) và sau lọc bóng núi HAND ≤ 15 m (b–c)*

*Bảng 3.4: Tổng hợp kết quả kiểm chứng không gian Sentinel-1A SAR và số liệu thực địa sưu tầm năm 2021*

| **Cấu hình mặt nạ SAR và đối chiếu thực địa** | **Quy mô / tham chiếu** | **BASE** | **CENTRAL** |
| --- | --- | --- | --- |
| SAR Otsu gốc (2.848.260 ô = 2.563,43 km²) | Nước SAR 516,84 km² | CSI 38,55% / F1 55,65% | CSI 38,27% / F1 55,36% |
| SAR lọc HAND ≤ 15 m (toàn miền / đới thấp) | Giữ 411,30 km² (−105,54) | 42,93% / 47,79% (Pr 62,85%) | 42,63% / 47,48% (Pr 62,91%) |
| 4 địa phương ĐB. Tuy Hòa (Lê Đức Hạnh và cs., 2022) | 310,22 km² (đỉnh, h > 0 m) | 275,58 km² (đúng thứ tự) | 270,93 km² (−4,65 km²) |
| 20 vết lũ sông Ba (Lương Hữu Dũng và cs., 2024) | 19 điểm ĐB (16 tọa độ) | Bias −2,50 m; R = 0,984 | Bias −2,52 m; R = 0,984 |

Đối sánh với số liệu thực địa sưu tầm (Bảng 3.4, Hình 3.7): mô phỏng giữ đúng thứ tự xếp hạng diện tích ngập ở cả 4 địa phương đồng bằng Tuy Hòa từ Lê Đức Hạnh và cộng sự (2022) gồm Tây Hòa (110,24 km²), Đông Hòa (69,51 km²), Phú Hòa (55,53 km²) và TP. Tuy Hòa (35,64 km²; tổng 270,93 km² so với 310,22 km² ở trạng thái đỉnh h > 0 m). Với 20 bản ghi vết lũ (17 vị trí tọa độ) dọc sông Ba từ Lương Hữu Dũng và cộng sự (2024), sau khi tách riêng điểm lệch tọa độ #20 trên đụn cát ven biển, 19 điểm đồng bằng đạt tương quan xu thế dốc mặt nước R = 0,984 (16 tọa độ duy nhất R = 0,983; RMSE 2,63 m) và Bias −2,52 m phù hợp với trạng thái lũ đang lên ở 102 giờ (5.000 m³/s) trước đỉnh xả 9.400 m³/s chiều 30/11 cùng khả năng chênh hệ cao độ EGM2008 – Hòn Dấu.

Các nguồn bất định kỹ thuật chính cần lưu ý gồm: độ sâu 41 đoạn B1 là ước lượng cận dưới từ Q_mean do thiếu đo sâu thực tế; dải nhân nhám đồng bằng ×1,5 phủ cả ô nước hạ du (3.796 ô đào đáy có n = 0,0495); mưa ERA5 trung bình đồng nhất với tổn thất thấm rất nhỏ (< 0,01%); và chưa xét biên triều biến thiên hay cống thoát nước đô thị (chi tiết đối sánh thực địa tại Hình 3.7).

*Hình 3.7: Đối sánh diện tích ngập 4 địa phương (Lê Đức Hạnh và cs., 2022) và xu thế 20 vết lũ sông Ba (Lương Hữu Dũng và cs., 2024)*

**3.5. Kết quả xây dựng Cơ sở dữ liệu địa lý (GeoDatabase) tích hợp trong QGIS**

Toàn bộ dữ liệu đầu vào, kết quả mô phỏng 102h–105h, dữ liệu kiểm chứng và bảng thống kê được tổ chức thành 4 nhóm lớp trong tệp OGC GeoPackage (PhuYen_Flood_BGFlood_2021.gpkg, 388,0 KB: 8 lớp vector R-tree với 96 đối tượng, 4 bảng khóa chính với 203 bản ghi, 4 SQL Views, siêu dữ liệu ISO 19115) liên kết tương đối với 19 GeoTIFF 30 m DEFLATE (102,71 MB) trong dự án QGIS 3.44 (PhuYen_Flood_BGFlood_2021.qgz, 43,4 KB; tổng kho 103,13 MB). Kiểm tra kỹ thuật đạt 31/31 lớp và 4/4 Views hợp lệ khi di chuyển thư mục, thống nhất hệ tọa độ WGS 84 / UTM 49N (EPSG:32649), 0 lỗi hình học, 0 ô NoData trên 16 lớp mô phỏng và đồng bộ quy ước tâm ô lưới 30 m giữa GeoTIFF với BG_Flood (Hình 3.8, Bảng 3.5).

*Bảng 3.5: Kết quả thực thi các phép truy vấn SQL và không gian trên PhuYen_Flood_BGFlood_2021.gpkg*

| **Phép truy vấn SQL / Không gian (.gpkg)** | **Kết quả định lượng trích xuất trực tiếp trên GeoDatabase** |
| --- | --- |
| SQL 1: Ngập sâu và giảm ngập 8 huyện | 8 huyện chính: 524,16 → 519,17 km² (−4,99); >1 m: 305,16 → 301,75 km²; Tây Hòa −1,94 km² (>1 m); Đồng Xuân 78,63% ngập sâu. |
| SQL 2: Xếp hạng 41 đoạn sông B1 theo Δη | Top 8 đoạn hạ Δη mạnh nhất (−0,207 đến −0,354 m) đều thuộc Sông Ba (TB −0,148 m), lớn hơn nhiều so với Bàn Thạch (−0,005 m) và Kỳ Lộ. |
| SQL 3 và ST_Within: Đối chiếu 20 vết lũ | 14 điểm Tây Hòa (11 điểm hạ ≥ 3 cm; mạnh nhất #18: −0,139 m) + 6 điểm Đông Hòa (tách điểm lệch đụn cát #20 Bias +6,24 m). |
| SQL 4 và ST_Intersects: Nối biên – mạng sông | Khớp pha xả Sông Ba Hạ (5.000 → 6.857 m³/s) với mức tăng q (6,735 → 8,231 m²/s); trích 101,28 km B1 qua 7 huyện Phú Yên. |

*Hình 3.8: Minh họa tích hợp không gian trên QGIS 3.44 (a) và kết quả truy vấn SQL 1–2 từ GeoPackage (b–c)*

**Kết luận và kiến nghị**

**1. Kết luận**

Đồ án đã thử nghiệm quy trình tích hợp dữ liệu mở GIS 30 m, hiệu chỉnh lòng dẫn trên DEM, mô phỏng BG_Flood (GPU) và đóng gói GeoDatabase cho đợt lũ 26–30/11/2021 tại hạ lưu sông Ba – Phú Yên:

✓ Chuẩn hóa 8 nhóm dữ liệu mở 30 m về WGS 84 / UTM 49N – EPSG:32649 (EGM2008, đồng bộ tâm ô 30 m): DEM, HAND, WorldCover, Manning, IL/CL tham chiếu, WF, mưa ERA5 ×2,0 (344,71 mm; 1.368,15 tr.m³), 4 sông (1.710,88 tr.m³), Sentinel-1A SAR và số liệu thực địa.

✓ Đào mặt cắt cosin cho 41 đoạn B1 (102,82 km; 10,17 tr.m³ cận dưới từ biến thể HydroMT) kết hợp 66 ô cầu cống đạt 10,20 tr.m³, giới hạn sàn đáy −3,50 m và giữ nguyên DEM gốc 187 ô đập Đồng Cam. Trên kênh mẫu giảm 54,33% RMSE (IoU 0,75); trên lưu vực Phú Yên (913.522 bước CFL, thoát biên ~2,98%) tăng +9,07% q lòng dẫn, hạ mặt nước TB 0,106 m và giảm 4,99 km² ngập tràn bãi.

✓ Chuỗi 35 mốc (3–105h) phản ánh bốn giai đoạn truyền lũ ra đồng bằng Tuy Hòa, mở rộng ngập từ 16,17 lên 540,14 km² (1.226,27 tr.m³) với chênh lệch lưu lượng đơn vị q gần 15 lần giữa lòng sông (6,735 m²/s; trung vị 0,90 m/s) và đồng bằng ứ đọng (0,451 m²/s; trung vị 0,03 m/s; sâu TB 2,47 m), đồng thời lập bản đồ phân cấp 6 cấp độ sâu 30 m tại 102h (537,44 km² BASE; 532,45 km² CENTRAL).

✓ Kiểm chứng Sentinel-1A SAR đạt CSI 38,55% (BASE) và 38,27% (CENTRAL) (lọc HAND ≤ 15 m: 42,93% và 42,63% toàn miền; 47,79% và 47,48% đới thấp, Precision 62,85%–62,91%), giữ đúng thứ tự 4 địa phương (275,58 và 270,93 so với 310,22 km²) và xu thế 20 vết lũ sông Ba (19 điểm ĐB R = 0,984, Bias −2,52 m).

✓ Tổ chức dữ liệu vào GeoPackage (PhuYen_Flood_BGFlood_2021.gpkg, 388,0 KB; 8 R-tree, 4 SQL Views, ISO 19115) liên kết 19 GeoTIFF 30 m DEFLATE (102,71 MB) trong QGIS 3.44 (.qgz 43,4 KB; tổng 103,13 MB), đạt 31/31 lớp hợp lệ, 0 lỗi hình học, phục vụ tra cứu, truy vấn.

**2. Kiến nghị hướng phát triển**

✓ Bổ sung mặt cắt đo sâu sông Ba – Bàn Thạch, DEM chi tiết 1:10.000, tách nhám lòng sông hở khỏi vùng nhân đồng bằng ×1,5 và tích hợp mưa ra-đa, trạm mặt đất cùng lưu lượng thực đo.

✓ Kéo dài mô phỏng 120–144 giờ qua đỉnh xả 9.400 m³/s, bổ sung triều biến thiên, cống thoát nước đô thị và chuyển đổi đồng bộ hệ cao độ EGM2008 – Hòn Dấu.

✓ Mở rộng kịch bản mưa – xả lũ sau khi hiệu chỉnh thực đo và thử nghiệm xuất bản kho OGC GeoPackage lên WebGIS hỗ trợ tra cứu tham khảo kịch bản ngập tại Phú Yên.
