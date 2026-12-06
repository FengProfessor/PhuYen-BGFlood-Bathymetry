> **ĐẠI HỌC QUỐC GIA HÀ NỘI – TRƯỜNG ĐẠI HỌC CÔNG NGHỆ (VNU-UET)**  
> **Đồ án tốt nghiệp đại học:** *Nghiên cứu ứng dụng mô hình thủy động lực kết hợp hiệu chỉnh DEM trong thành lập bản đồ độ sâu ngập lụt*  
> **Sinh viên thực hiện:** Võ Tá Phong · **Cán bộ hướng dẫn:** TS. Hà Minh Cường, ThS. Hoàng Tích Phúc · **Năm:** 2026

---

# TÓM TẮT

Lũ lụt tại các đồng bằng ven biển miền Trung Việt Nam diễn biến nhanh và phức tạp do mưa lớn diện rộng trên địa hình dốc kết hợp dòng chảy tập trung từ thượng nguồn đổ về. Để mô phỏng liên tục quá trình nước dâng, vận tốc dòng chảy và phân bố độ sâu ngập theo thời gian, cần kết hợp mô hình toán thủy động lực hai chiều với dữ liệu viễn thám và hệ thống thông tin địa lý (GIS).

Đồ án ứng dụng mô hình thủy động lực hai chiều mã nguồn mở BG_Flood chạy trên bộ xử lý đồ họa (GPU) kết hợp đào hạ thấp lòng sông trên mô hình số độ cao (DEM) để thành lập bản đồ độ sâu ngập lụt tại hạ lưu sông Ba – tỉnh Phú Yên trong đợt lũ ngày 26–30/11/2021. Bộ dữ liệu mở được đồng bộ về lưới 30 m trên hệ tọa độ WGS 84 / UTM 49N gồm Copernicus DEM, độ dốc, chỉ số HAND, lớp phủ ESA WorldCover, tỷ lệ nước WF, hệ số nhám Manning, lớp thấm tham chiếu, mạng sông HydroRIVERS, mưa ERA5 (×2,0) và lưu lượng 4 nguồn sông; trên nền này, đồ án đào mặt cắt cosin (ước lượng cận dưới, giảm 54,33% RMSE trên kênh mẫu) cho 41 đoạn sông lớn (W ≥ 60 m) kết hợp mở thông 66 ô cầu cống, giữ nguyên đập Đồng Cam và giới hạn sàn đáy cửa biển.

Mô phỏng trên lưới 2.100 × 2.100 ô (3.969 km², độ phân giải 30 m) bằng GPU qua 35 mốc thời gian (3–105 giờ) mô phỏng bốn giai đoạn truyền lũ ra đồng bằng Tuy Hòa, với diện tích đất ngập trên 0,3 m mở rộng từ 16,17 km² lên 540,14 km². So với DEM gốc (BASE), phương án đào lòng dẫn (CENTRAL, tổng thể tích hạ đáy 10,20 triệu m³) giúp tăng 9,07% lưu lượng đơn vị trung bình trong lòng dẫn, hạ thấp mặt nước sông trung bình 0,106 m và giảm 4,99 km² diện tích ngập tràn bãi tại mốc 102 giờ.

Tại mốc 102 giờ trên nhánh lũ lên, đồ án lập bản đồ trạng thái 6 cấp độ sâu ngập (537,44 km² ở BASE; 532,45 km² ở CENTRAL với h > 0,3 m) kèm trường vận tốc và lưu lượng đơn vị tại Tuy Hòa. Đối chiếu ảnh Sentinel-1A SAR đạt CSI 38,55% và 38,27%; khi phân tích độ nhạy lọc bóng núi HAND ≤ 15 m, CSI đạt 42,93%–42,63% toàn miền và 47,79%–47,48% ở đới thấp. Kết quả giữ đúng thứ tự ngập của 4 địa phương công bố (275,58 và 270,93 so với 310,22 km²) và xu thế dốc mặt nước tại 20 bản ghi vết lũ (19 điểm đồng bằng đạt R = 0,984, Bias −2,52 m trước đỉnh xả). Toàn bộ dữ liệu được chuẩn hóa vào GeoDatabase trên QGIS (GeoPackage) phục vụ truy vấn và trích xuất báo cáo.

**Từ khóa:** Mô phỏng ngập lụt hai chiều, BG_Flood, hiệu chỉnh DEM lòng sông, Manning, Sentinel-1, GeoDatabase/QGIS, Phú Yên.

# LỜI CAM ĐOAN

Em xin cam đoan đồ án tốt nghiệp “Nghiên cứu ứng dụng mô hình thủy động lực kết hợp hiệu chỉnh DEM trong thành lập bản đồ độ sâu ngập lụt” là công trình nghiên cứu do em thực hiện dưới sự hướng dẫn trực tiếp của TS. Hà Minh Cường và ThS. Hoàng Tích Phúc.

Các nguồn dữ liệu mở, phần mềm mã nguồn mở, công thức lý thuyết và tài liệu tham khảo sử dụng trong đồ án đều được trích dẫn nguồn gốc rõ ràng. Toàn bộ số liệu mô phỏng, bảng thống kê và bản đồ trình bày trong đồ án là kết quả chạy thực nghiệm trung thực trên bộ dữ liệu của đề tài, không sao chép trái phép từ bất kỳ công trình nào khác.

> **Hà Nội, ngày … tháng … năm 2026* **Sinh viên** **Võ Tá Phong***

# LỜI CẢM ƠN

Trước hết, em xin bày tỏ lòng biết ơn chân thành tới TS. Hà Minh Cường và ThS. Hoàng Tích Phúc đã tận tình định hướng đề tài, hướng dẫn phương pháp nghiên cứu, giải đáp các vướng mắc chuyên môn và góp ý chỉnh sửa chi tiết bản thảo trong suốt quá trình em thực hiện đồ án tốt nghiệp.

Em xin trân trọng cảm ơn quý thầy cô trong Viện Công nghệ Hàng không Vũ trụ và Trường Đại học Công nghệ – Đại học Quốc gia Hà Nội đã truyền đạt cho em những kiến thức nền tảng quý báu về viễn thám, hệ thống thông tin địa lý (GIS), lập trình tính toán và mô hình hóa trong suốt những năm học đại học.

Mặc dù bản thân đã cố gắng trong quá trình tìm hiểu và thực hiện, song do thời gian và kinh nghiệm thực tế của sinh viên còn hạn chế nên đồ án khó tránh khỏi những thiếu sót nhất định. Em rất mong nhận được ý kiến đóng góp của quý thầy cô trong Hội đồng chấm đồ án để đề tài được hoàn thiện hơn.

**MỤC LỤC**

# DANH MỤC THUẬT NGỮ VÀ TỪ VIẾT TẮT

| **Thuật ngữ / Viết tắt** | **Giải nghĩa tiếng Việt** | **Thuật ngữ tiếng Anh** |
| --- | --- | --- |
| B1, B2, B3 | Các phạm vi hạ thấp đáy sông trong miền tính | Channel Dredging Scope Levels 1–3 |
| BASE | Kịch bản nền sử dụng DEM gốc chưa hiệu chỉnh đáy | Baseline Unmodified-DEM Scenario |
| BG_Flood | Mô hình thủy động lực hai chiều lưới khối GPU | Block-uniform Quadtree Grid Flood model |
| CENTRAL | Kịch bản chính sử dụng DEM đào đáy hình cosin | Central Bathymetry-Corrected Scenario |
| CFL | Điều kiện ổn định bước thời gian | Courant–Friedrichs–Lewy |
| CL | Tốc độ tổn thất thấm liên tục | Continuous Loss |
| CSI | Chỉ số thành công tới hạn | Critical Success Index |
| DEM | Mô hình số độ cao | Digital Elevation Model |
| DSM | Mô hình số bề mặt | Digital Surface Model |
| DTM | Mô hình số địa hình mặt đất | Digital Terrain Model |
| EGM2008 | Mô hình trọng trường Trái Đất 2008 (mốc cao độ) | Earth Gravitational Model 2008 |
| EPSG | Hệ thống mã định danh hệ quy chiếu tọa độ | European Petroleum Survey Group |
| ERA5 | Bộ tái phân tích khí tượng toàn cầu thế hệ 5 | ECMWF Reanalysis v5 |
| ESA | Cơ quan Vũ trụ châu Âu | European Space Agency |
| F1 | Trung bình điều hòa giữa Precision và Recall | F1-score |
| FN | Số ô bỏ sót vùng ngập | False Negative |
| FP | Số ô báo ngập thừa | False Positive |
| GDAL | Thư viện trừu tượng hóa dữ liệu không gian | Geospatial Data Abstraction Library |
| GeoAI | Trí tuệ nhân tạo kết hợp dữ liệu không gian địa lý | Geospatial Artificial Intelligence |
| GeoDatabase | Cơ sở dữ liệu địa lý nhiều lớp | Geographic Database |
| GeoPackage | Định dạng CSDL địa lý mở chuẩn OGC (.gpkg) | OGC GeoPackage |
| GeoTIFF | Định dạng ảnh raster kèm siêu dữ liệu địa lý | Geographic Tagged Image File Format |
| GIS | Hệ thống thông tin địa lý | Geographic Information System |
| GPU | Bộ xử lý đồ họa | Graphics Processing Unit |
| HAND | Độ cao so với dòng chảy gần nhất | Height Above the Nearest Drainage |
| HEC-RAS | Hệ thống phân tích thủy lực sông (USACE) | Hydrologic Engineering Center's RAS |
| HIGH | Phương án độ sâu lòng dẫn mức cao (×2,0) | High-Depth Bathymetry Variant |
| IL | Tổn thất thấm ban đầu | Initial Loss |
| IoU | Chỉ số giao trên hợp | Intersection over Union |
| ISO 19115 | Tiêu chuẩn quốc tế về siêu dữ liệu địa lý | ISO 19115 Geographic Metadata Standard |
| IW | Chế độ quét dải rộng giao thoa Sentinel-1 | Interferometric Wide swath |
| LOW | Phương án độ sâu lòng dẫn mức thấp (×0,35) | Low-Depth Bathymetry Variant |
| MAE | Sai số tuyệt đối trung bình | Mean Absolute Error |
| NoData | Giá trị đánh dấu ô khuyết dữ liệu / ngoài vùng | No Data Value |
| OGC | Tổ chức Không gian Địa lý Mở | Open Geospatial Consortium |
| QGIS | Hệ thống thông tin địa lý mã nguồn mở | Open Source Geographic Information System |
| RMSE | Sai số trung bình phương căn bậc hai | Root Mean Square Error |
| RTC | Hiệu chỉnh bức xạ địa hình ảnh radar | Radiometric Terrain Correction |
| RTK | Đo động thời gian thực độ chính xác cao | Real-Time Kinematic |
| SAR | Radar khẩu độ tổng hợp | Synthetic Aperture Radar |
| SQL | Ngôn ngữ truy vấn có cấu trúc | Structured Query Language |
| SWE | Hệ phương trình nước nông | Shallow Water Equations |
| TN | Số ô khớp khô đúng | True Negative |
| TP | Số ô khớp ngập đúng | True Positive |
| UTM | Phép chiếu tọa độ phẳng ngang Mercator | Universal Transverse Mercator |
| WF | Tỷ lệ mặt nước thường xuyên trên ô lưới | Permanent Water Fraction |
| WGS 84 | Hệ trắc địa thế giới năm 1984 | World Geodetic System 1984 |

# Mở đầu

## 1. Đặt vấn đề

Các đồng bằng hẹp ven biển Nam Trung Bộ thường xảy ra lũ lên nhanh từ dãy Trường Sơn khi mưa lớn trùng với thời điểm xả lũ hồ chứa thượng nguồn [1], [2]. Đợt mưa lũ ngày 26–30/11/2021 tại tỉnh Phú Yên (mưa trạm đạt 671,8–683 mm, đỉnh lũ vượt báo động 3 là 0,9 m) làm ngập khoảng 17.845 ngôi nhà và hơn 1.800 ha lúa, hoa màu tại đồng bằng Tuy Hòa [2], [3].

Ảnh vệ tinh radar Sentinel-1 SAR có khả năng quan trắc mặt nước xuyên mây [4], [5], nhưng bị giới hạn bởi chu kỳ chụp lặp lại và không đo trực tiếp chiều sâu hay vận tốc dòng chảy. Do đó, việc mô phỏng diễn biến ngập lụt liên tục theo thời gian cần đến mô hình toán thủy động lực hai chiều [1], [6].

Khi thiết lập mô hình 2D ở độ phân giải 30 m từ nguồn dữ liệu mở, có hai vấn đề kỹ thuật cần giải quyết: đồng bộ các lớp địa hình, mạng sông [7], lớp phủ, nhám Manning và biên thủy văn về cùng lưới tính GIS; đồng thời bổ sung phần lòng dẫn dưới mặt nước còn thiếu trên DEM vệ tinh [8] mà không làm sai lệch cao độ đập dâng hay vùng cửa biển. Đồ án thực hiện đề tài: “Nghiên cứu ứng dụng mô hình thủy động lực kết hợp hiệu chỉnh DEM trong thành lập bản đồ độ sâu ngập lụt”, áp dụng cho đợt lũ tháng 11/2021 tại hạ lưu sông Ba – tỉnh Phú Yên.

## 2. Mục tiêu và nội dung nghiên cứu

Mục tiêu chung của đồ án là ứng dụng mô hình thủy động lực hai chiều BG_Flood chạy trên GPU kết hợp quy trình đào hạ thấp lòng sông trên dữ liệu DEM và tích hợp dữ liệu GIS độ phân giải 30 m nhằm mô phỏng diễn biến ngập lụt, thành lập bản đồ độ sâu ngập, đánh giá tác động thủy lực của địa hình lòng dẫn tại hạ lưu sông Ba, tỉnh Phú Yên và đóng gói toàn bộ dữ liệu vào Cơ sở dữ liệu địa lý trong QGIS.

Bốn nội dung thực hiện của đồ án gồm:

**Thứ nhất**, hệ thống hóa cơ sở lý thuyết về ngập lụt, viễn thám radar Sentinel-1, GIS và GeoPackage, hạn chế lòng dẫn trên DEM, hệ phương trình nước nông hai chiều, kiến trúc khối GPU của BG_Flood, ước lượng độ sâu lòng sông và các chỉ số đánh giá.

**Thứ hai**, biên tập đồng bộ bộ dữ liệu GIS 30 m (hệ WGS 84 / UTM múi 49 Bắc – EPSG:32649) cho Phú Yên gồm Copernicus DEM, độ dốc, chỉ số HAND, mạng sông HydroRIVERS, đập Đồng Cam, ESA WorldCover, nhám Manning, thấm GIS (IL, CL), tỷ lệ nước WF, mưa ERA5, lưu lượng 4 cửa sông và dữ liệu kiểm chứng.

**Thứ ba**, xây dựng thuật toán đào mặt cắt cosin cho 41 đoạn sông lớn (W ≥ 60 m) kết hợp mở thông 66 ô cầu cống kèm ba điều kiện an toàn, kiểm chứng kênh mẫu, đánh giá độ nhạy LOW, CENTRAL, HIGH và thiết lập BG_Flood trên Python/CuPy.

**Thứ tư**, vận hành mô phỏng đợt lũ tháng 11/2021 tại Phú Yên qua 35 mốc thời gian cho cả hai phương án DEM gốc (BASE) và DEM đã đào lòng dẫn (CENTRAL); phân tích trường dòng chảy, thành lập bản đồ phân cấp độ sâu ngập lụt, kiểm chứng với ảnh Sentinel-1 cùng các số liệu thực địa công bố [1], [2], đồng thời tích hợp toàn bộ dữ liệu vào Cơ sở dữ liệu địa lý chuẩn hóa (GeoDatabase/QGIS) phục vụ quản lý, truy vấn và trích xuất báo cáo.

## 3. Đối tượng và phạm vi nghiên cứu

Đối tượng nghiên cứu của đồ án là quá trình mô phỏng dòng chảy ngập lụt hai chiều bằng mô hình BG_Flood (chiều sâu nước h, cao độ mặt nước η, vận tốc u, v, lưu lượng đơn vị q), phương pháp biên tập dữ liệu GIS, đào hạ thấp lòng dẫn trên DEM, kiểm chứng bản đồ độ sâu ngập lụt và cấu trúc Cơ sở dữ liệu địa lý (OGC GeoPackage trong QGIS).

Phạm vi không gian là khung lưới đều 2.100 × 2.100 ô độ phân giải 30 m (63 × 63 km = 3.969 km², hệ WGS 84 / UTM múi 49 Bắc – EPSG:32649) phủ hạ lưu sông Ba, Bàn Thạch, Kỳ Lộ và đồng bằng Tuy Hòa. Phạm vi thời gian mô phỏng trận lũ 26–30/11/2021 qua 35 mốc (3–105 giờ, bước xuất 3 giờ), lấy mốc 102 giờ (06:00 ngày 30/11) đối chiếu ảnh Sentinel-1A chụp lúc 05:36 cùng ngày.

## 4. Quan điểm và phương pháp nghiên cứu

Đồ án tiếp cận theo hướng thực nghiệm đối chứng: giữ nguyên biên mưa, lưu lượng, hệ số nhám và cấu hình bộ giải giữa hai kịch bản DEM gốc (BASE) và DEM đào lòng sông (CENTRAL) nhằm đánh giá riêng tác động của địa hình lòng dẫn.

Đồ án kết hợp bốn nhóm phương pháp: (1) kế thừa dữ liệu mở toàn cầu và số liệu thực địa đã công bố [1], [2]; (2) xử lý dữ liệu GIS và viễn thám bằng QGIS/Python để đồng bộ lưới 30 m, tách mặt nước từ ảnh Sentinel-1 bằng hiệu chỉnh RTC, ngưỡng Otsu và chỉ số HAND, gán nhám Manning, tham số thấm IL, CL và đào hạ lòng sông trên DEM; (3) kiểm chuẩn trên kênh mẫu và mô phỏng thủy động lực 2D trên GPU bằng BG_Flood; (4) kiểm chứng đa nguồn và đóng gói vào GeoPackage (chỉ mục R-tree, chuẩn ISO 19115) phục vụ truy vấn SQL trích xuất báo cáo.

## 5. Ý nghĩa khoa học và thực tiễn của đề tài

Về học thuật, đồ án xây dựng và thử nghiệm quy trình tích hợp dữ liệu mở 30 m cho mô hình 2D trên GPU và định lượng tác động thủy lực khi đào lòng dẫn trên DEM vệ tinh.

Về mặt thực tiễn, đồ án tổ chức bộ Cơ sở dữ liệu địa lý trên QGIS (OGC GeoPackage liên kết 19 lớp raster 30 m) cùng bộ bản đồ diễn biến truyền lũ, trường vận tốc dòng chảy và 6 cấp độ sâu ngập lụt cho khu vực hạ lưu sông Ba và đồng bằng Tuy Hòa, thuận tiện cho quản lý tập trung, truy vấn không gian và đối chiếu với ảnh vệ tinh radar cùng số liệu thực địa năm 2021.

## 6. Cấu trúc của đồ án

Ngoài Mở đầu, Kết luận, Tài liệu tham khảo và Phụ lục, đồ án gồm 3 chương:

Chương 1: Tổng quan tài liệu và cơ sở lý thuyết về ngập lụt, SAR, GIS – GeoDatabase, DEM, mô hình BG_Flood, ước lượng độ sâu lòng sông và chỉ số đánh giá.

Chương 2: Phương pháp nghiên cứu, quy trình biên tập GIS – GeoDatabase, đào lòng dẫn trên DEM kèm đối chứng kênh mẫu và thiết lập, kiểm chứng mô hình thủy động lực trên GPU.

Chương 3: Kết quả thực nghiệm và thảo luận. Chương này giới thiệu đặc điểm khu vực nghiên cứu Phú Yên, mô tả bộ dữ liệu GIS đã biên tập, trình bày cấu hình mô hình BG_Flood cùng bốn hộp nguồn xả lũ, phân tích kết quả đào DEM lòng sông, diễn biến lan truyền lũ, trường vận tốc, lưu lượng đơn vị và bản đồ 6 cấp độ sâu ngập lụt, đối chiếu hai phương án BASE và CENTRAL với ảnh Sentinel-1 và số liệu thực địa năm 2021, đồng thời trình bày kết quả xây dựng Cơ sở dữ liệu địa lý trong QGIS.
