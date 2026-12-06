# -*- coding: utf-8 -*-
"""
Phần đầu, Mở đầu và Chương 1 (cập nhật 100% theo nhận xét & vết sửa Track Changes của ThS. Hoàng Tích Phúc):
- Văn phong khoa học, logic, gọn gàng vừa tầm sinh viên, khử sạch câu dẫn bình luận kiểu AI.
- Hỗ trợ cờ `include_exposure` để xuất tự động song song bản Gọn (theo thầy Phúc) và bản Có ảnh hưởng dân cư/cảnh báo (hỏi thầy Cường).
"""
from __future__ import annotations

LOI_CAM_DOAN = [
    "Em xin cam đoan đồ án tốt nghiệp “Nghiên cứu ứng dụng mô hình thủy động lực kết hợp hiệu chỉnh DEM trong thành lập bản đồ độ sâu ngập lụt” là công trình nghiên cứu do em thực hiện dưới sự hướng dẫn trực tiếp của TS. Hà Minh Cường và ThS. Hoàng Tích Phúc.",
    "Các nguồn dữ liệu mở, phần mềm mã nguồn mở, công thức lý thuyết và tài liệu tham khảo sử dụng trong đồ án đều được trích dẫn nguồn gốc rõ ràng. Toàn bộ số liệu mô phỏng, bảng thống kê và bản đồ trình bày trong đồ án là kết quả chạy thực nghiệm trung thực trên bộ dữ liệu của đề tài, không sao chép trái phép từ bất kỳ công trình nào khác.",
]

LOI_CAM_ON = [
    "Trước hết, em xin bày tỏ lòng biết ơn chân thành tới TS. Hà Minh Cường và ThS. Hoàng Tích Phúc đã tận tình định hướng đề tài, hướng dẫn phương pháp nghiên cứu, giải đáp các vướng mắc chuyên môn và góp ý chỉnh sửa chi tiết bản thảo trong suốt quá trình em thực hiện đồ án tốt nghiệp.",
    "Em xin trân trọng cảm ơn quý thầy cô trong Viện Công nghệ Hàng không Vũ trụ và Trường Đại học Công nghệ – Đại học Quốc gia Hà Nội đã truyền đạt cho em những kiến thức nền tảng quý báu về viễn thám, hệ thống thông tin địa lý (GIS), lập trình tính toán và mô hình hóa trong suốt những năm học đại học.",
    "Mặc dù bản thân đã cố gắng trong quá trình tìm hiểu và thực hiện, song do thời gian và kinh nghiệm thực tế của sinh viên còn hạn chế nên đồ án khó tránh khỏi những thiếu sót nhất định. Em rất mong nhận được ý kiến đóng góp của quý thầy cô trong Hội đồng chấm đồ án để đề tài được hoàn thiện hơn.",
]

ABBREV_ROWS = [
    ["Thuật ngữ / Viết tắt", "Giải nghĩa tiếng Việt", "Thuật ngữ tiếng Anh"],
    ["B1, B2, B3", "Các phạm vi hạ thấp đáy sông trong miền tính", "Channel Dredging Scope Levels 1–3"],
    ["BASE", "Kịch bản nền sử dụng DEM gốc chưa hiệu chỉnh đáy", "Baseline Unmodified-DEM Scenario"],
    ["BG_Flood", "Mô hình thủy động lực hai chiều lưới khối GPU", "Block-uniform Quadtree Grid Flood model"],
    ["CENTRAL", "Kịch bản chính sử dụng DEM đào đáy hình cosin", "Central Bathymetry-Corrected Scenario"],
    ["CFL", "Điều kiện ổn định bước thời gian", "Courant–Friedrichs–Lewy"],
    ["CL", "Tốc độ tổn thất thấm liên tục", "Continuous Loss"],
    ["CSI", "Chỉ số thành công tới hạn", "Critical Success Index"],
    ["DEM", "Mô hình số độ cao", "Digital Elevation Model"],
    ["DSM", "Mô hình số bề mặt", "Digital Surface Model"],
    ["DTM", "Mô hình số địa hình mặt đất", "Digital Terrain Model"],
    ["EGM2008", "Mô hình trọng trường Trái Đất 2008 (mốc cao độ)", "Earth Gravitational Model 2008"],
    ["EPSG", "Hệ thống mã định danh hệ quy chiếu tọa độ", "European Petroleum Survey Group"],
    ["ERA5", "Bộ tái phân tích khí tượng toàn cầu thế hệ 5", "ECMWF Reanalysis v5"],
    ["ESA", "Cơ quan Vũ trụ châu Âu", "European Space Agency"],
    ["F1", "Trung bình điều hòa giữa Precision và Recall", "F1-score"],
    ["FN", "Số ô bỏ sót vùng ngập", "False Negative"],
    ["FP", "Số ô báo ngập thừa", "False Positive"],
    ["GDAL", "Thư viện trừu tượng hóa dữ liệu không gian", "Geospatial Data Abstraction Library"],
    ["GeoAI", "Trí tuệ nhân tạo kết hợp dữ liệu không gian địa lý", "Geospatial Artificial Intelligence"],
    ["GeoDatabase", "Cơ sở dữ liệu địa lý nhiều lớp", "Geographic Database"],
    ["GeoPackage", "Định dạng CSDL địa lý mở chuẩn OGC (.gpkg)", "OGC GeoPackage"],
    ["GeoTIFF", "Định dạng ảnh raster kèm siêu dữ liệu địa lý", "Geographic Tagged Image File Format"],
    ["GIS", "Hệ thống thông tin địa lý", "Geographic Information System"],
    ["GPU", "Bộ xử lý đồ họa", "Graphics Processing Unit"],
    ["HAND", "Độ cao so với dòng chảy gần nhất", "Height Above the Nearest Drainage"],
    ["HEC-RAS", "Hệ thống phân tích thủy lực sông (USACE)", "Hydrologic Engineering Center's RAS"],
    ["HIGH", "Phương án độ sâu lòng dẫn mức cao (×2,0)", "High-Depth Bathymetry Variant"],
    ["IL", "Tổn thất thấm ban đầu", "Initial Loss"],
    ["IoU", "Chỉ số giao trên hợp", "Intersection over Union"],
    ["ISO 19115", "Tiêu chuẩn quốc tế về siêu dữ liệu địa lý", "ISO 19115 Geographic Metadata Standard"],
    ["IW", "Chế độ quét dải rộng giao thoa Sentinel-1", "Interferometric Wide swath"],
    ["LOW", "Phương án độ sâu lòng dẫn mức thấp (×0,35)", "Low-Depth Bathymetry Variant"],
    ["MAE", "Sai số tuyệt đối trung bình", "Mean Absolute Error"],
    ["NoData", "Giá trị đánh dấu ô khuyết dữ liệu / ngoài vùng", "No Data Value"],
    ["OGC", "Tổ chức Không gian Địa lý Mở", "Open Geospatial Consortium"],
    ["QGIS", "Hệ thống thông tin địa lý mã nguồn mở", "Open Source Geographic Information System"],
    ["RMSE", "Sai số trung bình phương căn bậc hai", "Root Mean Square Error"],
    ["RTC", "Hiệu chỉnh bức xạ địa hình ảnh radar", "Radiometric Terrain Correction"],
    ["RTK", "Đo động thời gian thực độ chính xác cao", "Real-Time Kinematic"],
    ["SAR", "Radar khẩu độ tổng hợp", "Synthetic Aperture Radar"],
    ["SQL", "Ngôn ngữ truy vấn có cấu trúc", "Structured Query Language"],
    ["SWE", "Hệ phương trình nước nông", "Shallow Water Equations"],
    ["TN", "Số ô khớp khô đúng", "True Negative"],
    ["TP", "Số ô khớp ngập đúng", "True Positive"],
    ["UTM", "Phép chiếu tọa độ phẳng ngang Mercator", "Universal Transverse Mercator"],
    ["WF", "Tỷ lệ mặt nước thường xuyên trên ô lưới", "Permanent Water Fraction"],
    ["WGS 84", "Hệ trắc địa thế giới năm 1984", "World Geodetic System 1984"],
]


def get_tom_tat(include_exposure: bool) -> list[str]:
    p1 = (
        "Lũ lụt tại các đồng bằng ven biển miền Trung Việt Nam diễn biến nhanh và phức tạp do mưa lớn diện rộng trên địa hình dốc kết hợp dòng chảy tập trung từ thượng nguồn đổ về. "
        "Để mô phỏng liên tục quá trình nước dâng, vận tốc dòng chảy và phân bố độ sâu ngập theo thời gian, cần kết hợp mô hình toán thủy động lực hai chiều với dữ liệu viễn thám và hệ thống thông tin địa lý (GIS)."
    )
    p2 = (
        "Đồ án ứng dụng mô hình thủy động lực hai chiều mã nguồn mở BG_Flood chạy trên bộ xử lý đồ họa (GPU) kết hợp đào hạ thấp lòng sông trên mô hình số độ cao (DEM) để thành lập bản đồ độ sâu ngập lụt tại hạ lưu sông Ba – tỉnh Phú Yên trong đợt lũ ngày 26–30/11/2021. "
        "Bộ dữ liệu mở được đồng bộ về lưới 30 m trên hệ tọa độ WGS 84 / UTM 49N gồm Copernicus DEM, độ dốc, chỉ số HAND, lớp phủ ESA WorldCover, tỷ lệ nước WF, hệ số nhám Manning, lớp thấm tham chiếu, mạng sông HydroRIVERS, mưa ERA5 (×2,0) và lưu lượng 4 nguồn sông; trên nền này, đồ án đào mặt cắt cosin (ước lượng cận dưới, giảm 54,33% RMSE trên kênh mẫu) cho 41 đoạn sông lớn (W ≥ 60 m) kết hợp mở thông 66 ô cầu cống, giữ nguyên đập Đồng Cam và giới hạn sàn đáy cửa biển."
    )
    p3 = (
        "Mô phỏng trên lưới 2.100 × 2.100 ô (3.969 km², độ phân giải 30 m) bằng GPU qua 35 mốc thời gian (3–105 giờ) mô phỏng bốn giai đoạn truyền lũ ra đồng bằng Tuy Hòa, với diện tích đất ngập trên 0,3 m mở rộng từ 16,17 km² lên 540,14 km². "
        "So với DEM gốc (BASE), phương án đào lòng dẫn (CENTRAL, tổng thể tích hạ đáy 10,20 triệu m³) giúp tăng 9,07% lưu lượng đơn vị trung bình trong lòng dẫn, hạ thấp mặt nước sông trung bình 0,106 m và giảm 4,99 km² diện tích ngập tràn bãi tại mốc 102 giờ."
    )
    if include_exposure:
        p4 = (
            "Tại mốc 102 giờ (nhánh lũ lên), đồ án lập bản đồ trạng thái 6 cấp độ sâu ngập (537,44 km² BASE; 532,45 km² CENTRAL, h > 0,3 m) kèm vận tốc, lưu lượng đơn vị; ghi nhận 1.204,2 ha dân cư, 22.296,9 ha cây trồng ngập tại 8 địa phương (CENTRAL giảm 431,2 ha cây trồng) và phân vùng 4 cấp cảnh báo (516,0 ha dân cư Cấp 3–4). "
            "Đối chiếu Sentinel-1A SAR đạt CSI 38,55%–38,27% (phân tích độ nhạy lọc bóng núi HAND ≤ 15 m: 42,93%–42,63% toàn miền; 47,79%–47,48% đới thấp), giữ đúng thứ tự ngập 4 địa phương công bố (275,58; 270,93 so với 310,22 km²) và 20 bản ghi vết lũ (19 điểm đồng bằng: R = 0,984; Bias −2,52 m trước đỉnh xả). Toàn bộ dữ liệu được chuẩn hóa vào GeoDatabase trên QGIS (GeoPackage)."
        )
    else:
        p4 = (
            "Tại mốc 102 giờ trên nhánh lũ lên, đồ án lập bản đồ trạng thái 6 cấp độ sâu ngập (537,44 km² ở BASE; 532,45 km² ở CENTRAL với h > 0,3 m) kèm trường vận tốc và lưu lượng đơn vị tại Tuy Hòa. "
            "Đối chiếu ảnh Sentinel-1A SAR đạt CSI 38,55% và 38,27%; khi phân tích độ nhạy lọc bóng núi HAND ≤ 15 m, CSI đạt 42,93%–42,63% toàn miền và 47,79%–47,48% ở đới thấp. "
            "Kết quả giữ đúng thứ tự ngập của 4 địa phương công bố (275,58 và 270,93 so với 310,22 km²) và xu thế dốc mặt nước tại 20 bản ghi vết lũ (19 điểm đồng bằng đạt R = 0,984, Bias −2,52 m trước đỉnh xả). Toàn bộ dữ liệu được chuẩn hóa vào GeoDatabase trên QGIS (GeoPackage) phục vụ truy vấn và trích xuất báo cáo."
        )
    p5 = "Từ khóa: Mô phỏng ngập lụt hai chiều, BG_Flood, hiệu chỉnh DEM lòng sông, Manning, Sentinel-1, GeoDatabase/QGIS, Phú Yên."
    return [p1, p2, p3, p4, p5]


def get_mo_dau(include_exposure: bool) -> list[tuple[str, list[str]]]:
    nv4 = (
        ("Thứ tư", ", vận hành mô phỏng đợt lũ tháng 11/2021 tại Phú Yên qua 35 mốc thời gian cho cả hai phương án DEM gốc (BASE) và DEM đã đào lòng dẫn (CENTRAL); thành lập bản đồ phân cấp độ sâu ngập lụt, đánh giá ảnh hưởng tới dân cư và cây trồng phục vụ phân vùng cảnh báo, đối chiếu kết quả với ảnh Sentinel-1 cùng các số liệu thực địa công bố [8], [9], đồng thời tích hợp toàn bộ dữ liệu vào Cơ sở dữ liệu địa lý chuẩn hóa (GeoDatabase/QGIS) phục vụ quản lý, truy vấn và trích xuất báo cáo.")
        if include_exposure
        else ("Thứ tư", ", vận hành mô phỏng đợt lũ tháng 11/2021 tại Phú Yên qua 35 mốc thời gian cho cả hai phương án DEM gốc (BASE) và DEM đã đào lòng dẫn (CENTRAL); phân tích trường dòng chảy, thành lập bản đồ phân cấp độ sâu ngập lụt, kiểm chứng với ảnh Sentinel-1 cùng các số liệu thực địa công bố [8], [9], đồng thời tích hợp toàn bộ dữ liệu vào Cơ sở dữ liệu địa lý chuẩn hóa (GeoDatabase/QGIS) phục vụ quản lý, truy vấn và trích xuất báo cáo.")
    )
    yn2 = (
        "Về mặt thực tiễn, đồ án tổ chức bộ Cơ sở dữ liệu địa lý trên QGIS (OGC GeoPackage liên kết 19 lớp raster 30 m) cùng bộ bản đồ diễn biến truyền lũ, trường vận tốc, 6 cấp độ sâu ngập lụt, thống kê ảnh hưởng dân cư và cây trồng và phân vùng 4 cấp cảnh báo tại hạ lưu sông Ba và đồng bằng Tuy Hòa, làm tài liệu tham khảo phục vụ tra cứu kịch bản ngập lụt tại địa phương."
        if include_exposure
        else "Về mặt thực tiễn, đồ án tổ chức bộ Cơ sở dữ liệu địa lý trên QGIS (OGC GeoPackage liên kết 19 lớp raster 30 m) cùng bộ bản đồ diễn biến truyền lũ, trường vận tốc dòng chảy và 6 cấp độ sâu ngập lụt cho khu vực hạ lưu sông Ba và đồng bằng Tuy Hòa, thuận tiện cho quản lý tập trung, truy vấn không gian và đối chiếu với ảnh vệ tinh radar cùng số liệu thực địa năm 2021."
    )
    ct_ch3 = (
        "Chương 3: Kết quả thực nghiệm và thảo luận. Chương này giới thiệu gọn đặc điểm khu vực nghiên cứu Phú Yên, mô tả chi tiết bộ dữ liệu GIS đã biên tập, trình bày cấu hình mô hình BG_Flood cùng bốn hộp nguồn xả lũ tại Phú Yên, phân tích kết quả đào DEM lòng sông, diễn biến sóng lũ, trường vận tốc và lưu lượng đơn vị, bản đồ 6 cấp độ sâu ngập, ảnh hưởng dân cư và cây trồng cùng phân vùng 4 cấp cảnh báo, đối sánh cả hai phương án BASE và CENTRAL với ảnh Sentinel-1 cùng số liệu thực địa sưu tầm, và báo cáo kết quả xây dựng Cơ sở dữ liệu địa lý tích hợp trong QGIS phục vụ truy vấn phân tích."
        if include_exposure
        else "Chương 3: Kết quả thực nghiệm và thảo luận. Chương này giới thiệu đặc điểm khu vực nghiên cứu Phú Yên, mô tả bộ dữ liệu GIS đã biên tập, trình bày cấu hình mô hình BG_Flood cùng bốn hộp nguồn xả lũ, phân tích kết quả đào DEM lòng sông, diễn biến lan truyền lũ, trường vận tốc, lưu lượng đơn vị và bản đồ 6 cấp độ sâu ngập lụt, đối chiếu hai phương án BASE và CENTRAL với ảnh Sentinel-1 và số liệu thực địa năm 2021, đồng thời trình bày kết quả xây dựng Cơ sở dữ liệu địa lý trong QGIS."
    )
    mt_chung = (
        "Mục tiêu chung của đồ án là ứng dụng mô hình thủy động lực hai chiều BG_Flood chạy trên GPU kết hợp quy trình đào hạ thấp lòng sông trên dữ liệu DEM và tích hợp dữ liệu GIS độ phân giải 30 m nhằm mô phỏng diễn biến ngập lụt, thành lập bản đồ độ sâu ngập, đánh giá ảnh hưởng dân cư và cây trồng, phân vùng bốn cấp cảnh báo, phân tích tác động của địa hình lòng dẫn tại hạ lưu sông Ba, tỉnh Phú Yên và đóng gói toàn bộ dữ liệu vào Cơ sở dữ liệu địa lý chuẩn hóa trong QGIS."
        if include_exposure
        else "Mục tiêu chung của đồ án là ứng dụng mô hình thủy động lực hai chiều BG_Flood chạy trên GPU kết hợp quy trình đào hạ thấp lòng sông trên dữ liệu DEM và tích hợp dữ liệu GIS độ phân giải 30 m nhằm mô phỏng diễn biến ngập lụt, thành lập bản đồ độ sâu ngập, đánh giá tác động thủy lực của địa hình lòng dẫn tại hạ lưu sông Ba, tỉnh Phú Yên và đóng gói toàn bộ dữ liệu vào Cơ sở dữ liệu địa lý trong QGIS."
    )
    dt_nc = (
        "Đối tượng nghiên cứu của đồ án là quá trình mô phỏng dòng chảy ngập lụt hai chiều bằng mô hình BG_Flood (chiều sâu nước h, cao độ mặt nước η, vận tốc u, v, lưu lượng đơn vị q), phương pháp biên tập dữ liệu GIS, đào hạ thấp lòng dẫn trên DEM, kiểm chứng bản đồ độ sâu ngập lụt, đánh giá mức độ ảnh hưởng dân cư và cây trồng cùng phân vùng bốn cấp cảnh báo, và cấu trúc Cơ sở dữ liệu địa lý (OGC GeoPackage trong QGIS)."
        if include_exposure
        else "Đối tượng nghiên cứu của đồ án là quá trình mô phỏng dòng chảy ngập lụt hai chiều bằng mô hình BG_Flood (chiều sâu nước h, cao độ mặt nước η, vận tốc u, v, lưu lượng đơn vị q), phương pháp biên tập dữ liệu GIS, đào hạ thấp lòng dẫn trên DEM, kiểm chứng bản đồ độ sâu ngập lụt và cấu trúc Cơ sở dữ liệu địa lý (OGC GeoPackage trong QGIS)."
    )
    pp_nc4 = (
        "Đồ án kết hợp bốn nhóm phương pháp: (1) kế thừa dữ liệu mở toàn cầu và số liệu thực địa công bố [8], [9]; (2) xử lý dữ liệu GIS và viễn thám trên QGIS/Python để đồng bộ lưới 30 m, tách mặt nước từ ảnh Sentinel-1 bằng RTC, Otsu và HAND, gán nhám Manning, tham số thấm IL, CL và đào hạ lòng sông trên DEM; (3) kiểm chuẩn trên kênh mẫu và mô phỏng thủy động lực 2D trên GPU bằng BG_Flood; (4) kiểm chứng đa nguồn, đánh giá ảnh hưởng dân cư và cây trồng, phân vùng bốn cấp cảnh báo rồi đóng gói vào GeoPackage (R-tree, ISO 19115) để truy vấn SQL."
        if include_exposure
        else "Đồ án kết hợp bốn nhóm phương pháp: (1) kế thừa dữ liệu mở toàn cầu và số liệu thực địa đã công bố [8], [9]; (2) xử lý dữ liệu GIS và viễn thám bằng QGIS/Python để đồng bộ lưới 30 m, tách mặt nước từ ảnh Sentinel-1 bằng hiệu chỉnh RTC, ngưỡng Otsu và chỉ số HAND, gán nhám Manning, tham số thấm IL, CL và đào hạ lòng sông trên DEM; (3) kiểm chuẩn trên kênh mẫu và mô phỏng thủy động lực 2D trên GPU bằng BG_Flood; (4) kiểm chứng đa nguồn và đóng gói vào GeoPackage (chỉ mục R-tree, chuẩn ISO 19115) phục vụ truy vấn SQL trích xuất báo cáo."
    )

    return [
        ("1. Đặt vấn đề", [
            "Các đồng bằng hẹp ven biển Nam Trung Bộ thường xảy ra lũ lên nhanh từ dãy Trường Sơn khi mưa lớn trùng với thời điểm xả lũ hồ chứa thượng nguồn [8], [9]. Đợt mưa lũ ngày 26–30/11/2021 tại tỉnh Phú Yên (mưa trạm đạt 671,8–683 mm, đỉnh lũ vượt báo động 3 là 0,9 m) làm ngập khoảng 17.845 ngôi nhà và hơn 1.800 ha lúa, hoa màu tại đồng bằng Tuy Hòa [9], [20].",
            "Ảnh vệ tinh radar Sentinel-1 SAR có khả năng quan trắc mặt nước xuyên mây [1], [11], nhưng bị giới hạn bởi chu kỳ chụp lặp lại và không đo trực tiếp chiều sâu hay vận tốc dòng chảy. Do đó, việc mô phỏng diễn biến ngập lụt liên tục theo thời gian cần đến mô hình toán thủy động lực hai chiều [3], [8].",
            "Khi thiết lập mô hình 2D ở độ phân giải 30 m từ nguồn dữ liệu mở, có hai vấn đề kỹ thuật cần giải quyết: đồng bộ các lớp địa hình, mạng sông [5], lớp phủ, nhám Manning và biên thủy văn về cùng lưới tính GIS; đồng thời bổ sung phần lòng dẫn dưới mặt nước còn thiếu trên DEM vệ tinh [7] mà không làm sai lệch cao độ đập dâng hay vùng cửa biển. Đồ án thực hiện đề tài: “Nghiên cứu ứng dụng mô hình thủy động lực kết hợp hiệu chỉnh DEM trong thành lập bản đồ độ sâu ngập lụt”, áp dụng cho đợt lũ tháng 11/2021 tại hạ lưu sông Ba – tỉnh Phú Yên.",
        ]),
        ("2. Mục tiêu và nội dung nghiên cứu", [
            mt_chung,
            "Bốn nội dung thực hiện của đồ án gồm:",
            ("BOLD_PREFIX", "Thứ nhất", ", hệ thống hóa cơ sở lý thuyết về ngập lụt, viễn thám radar Sentinel-1, GIS và GeoPackage, hạn chế lòng dẫn trên DEM, hệ phương trình nước nông hai chiều, kiến trúc khối GPU của BG_Flood, ước lượng độ sâu lòng sông và các chỉ số đánh giá."),
            ("BOLD_PREFIX", "Thứ hai", ", biên tập đồng bộ bộ dữ liệu GIS 30 m (hệ WGS 84 / UTM múi 49 Bắc – EPSG:32649) cho Phú Yên gồm Copernicus DEM, độ dốc, chỉ số HAND, mạng sông HydroRIVERS, đập Đồng Cam, ESA WorldCover, nhám Manning, thấm GIS (IL, CL), tỷ lệ nước WF, mưa ERA5, lưu lượng 4 cửa sông và dữ liệu kiểm chứng."),
            ("BOLD_PREFIX", "Thứ ba", ", xây dựng thuật toán đào mặt cắt cosin cho 41 đoạn sông lớn (W ≥ 60 m) kết hợp mở thông 66 ô cầu cống kèm ba điều kiện an toàn, kiểm chứng kênh mẫu, đánh giá độ nhạy LOW, CENTRAL, HIGH và thiết lập BG_Flood trên Python/CuPy."),
            ("BOLD_PREFIX", nv4[0], nv4[1]),
        ]),
        ("3. Đối tượng và phạm vi nghiên cứu", [
            dt_nc,
            "Phạm vi không gian là khung lưới đều 2.100 × 2.100 ô độ phân giải 30 m (63 × 63 km = 3.969 km², hệ WGS 84 / UTM múi 49 Bắc – EPSG:32649) phủ hạ lưu sông Ba, Bàn Thạch, Kỳ Lộ và đồng bằng Tuy Hòa. Phạm vi thời gian mô phỏng trận lũ 26–30/11/2021 qua 35 mốc (3–105 giờ, bước xuất 3 giờ), lấy mốc 102 giờ (06:00 ngày 30/11) đối chiếu ảnh Sentinel-1A chụp lúc 05:36 cùng ngày.",
        ]),
        ("4. Quan điểm và phương pháp nghiên cứu", [
            "Đồ án tiếp cận theo hướng thực nghiệm đối chứng: giữ nguyên biên mưa, lưu lượng, hệ số nhám và cấu hình bộ giải giữa hai kịch bản DEM gốc (BASE) và DEM đào lòng sông (CENTRAL) nhằm đánh giá riêng tác động của địa hình lòng dẫn.",
            pp_nc4,
        ]),
        ("5. Ý nghĩa khoa học và thực tiễn của đề tài", [
            "Về học thuật, đồ án xây dựng và thử nghiệm quy trình tích hợp dữ liệu mở 30 m cho mô hình 2D trên GPU và định lượng tác động thủy lực khi đào lòng dẫn trên DEM vệ tinh.",
            yn2,
        ]),
        ("6. Cấu trúc của đồ án", [
            "Ngoài Mở đầu, Kết luận, Tài liệu tham khảo và Phụ lục, đồ án gồm 3 chương:",
            "Chương 1: Tổng quan tài liệu và cơ sở lý thuyết về ngập lụt, SAR, GIS – GeoDatabase, DEM, mô hình BG_Flood, ước lượng độ sâu lòng sông và chỉ số đánh giá.",
            "Chương 2: Phương pháp nghiên cứu, quy trình biên tập GIS – GeoDatabase, đào lòng dẫn trên DEM kèm đối chứng kênh mẫu và thiết lập, kiểm chứng mô hình thủy động lực trên GPU.",
            ct_ch3,
        ]),
    ]


# ==================== CHƯƠNG 1 ====================
CHUONG_1_BEFORE_FIG1_1 = [
    ("1.1. Tổng quan về ngập lụt và tình hình nghiên cứu", None),
    ("1.1.1. Khái niệm lũ lụt và đặc điểm ngập lụt ven biển miền Trung", [
        "Lũ là hiện tượng lưu lượng và mực nước sông dâng nhanh do mưa lớn hoặc xả điều tiết hồ chứa thượng nguồn; khi vượt khả năng tải của lòng dẫn kết hợp mưa tại chỗ và triều cao, nước tràn bờ gây ngập lụt vùng trũng hạ du.",
        "Mức độ nguy hiểm phụ thuộc vào độ sâu h, vận tốc |U|, lưu lượng đơn vị q và thời gian duy trì ngập [8], [9]. Tại đồng bằng Tuy Hòa – Phú Yên, địa hình dốc gấp từ Trường Sơn xuống dải trũng ven biển bị chắn bởi cồn cát và nền Quốc lộ 1A – đường sắt, ép dòng lũ thoát qua hai cửa hẹp nên mô hình hai chiều phải mô tả đồng thời dòng chảy lòng sông lẫn tràn bãi [8], [9].",
    ]),
    ("1.1.2. Tình hình nghiên cứu ngoài nước", [
        "Trong nghiên cứu ngập lụt hiện nay, hai hướng tiếp cận thường được kết hợp là giám sát phạm vi mặt nước bằng ảnh radar Sentinel-1 SAR xuyên mây [1], [14] (chu kỳ chụp lặp 6–12 ngày, chưa đo trực tiếp độ sâu và vận tốc) và tính toán dòng chảy bằng mô hình thủy động lực hai chiều. Trước hạn chế về chi phí bản quyền hoặc thời gian chạy CPU của MIKE FLOOD, HEC-RAS 2D và LISFLOOD-FP trên miền hàng triệu ô lưới 30 m [6], [8], [10], Bosserelle và cộng sự (2022) phát triển mô hình mã nguồn mở BG_Flood giải hệ phương trình nước nông 2D bằng lược đồ thể tích hữu hạn bậc hai trên lưới chia khối 16 × 16 ô chạy song song trên GPU [4].",
        "Về dữ liệu địa hình, Nguyen và cộng sự (2026) chỉ ra rằng DEM vệ tinh thiếu phần địa hình đáy sông dưới mặt nước nên gây tràn bờ sớm nếu không ước lượng bổ sung độ sâu lòng dẫn [7]; Hawker và cộng sự (2024) khi đánh giá Copernicus DEM và Sentinel-1 tại Việt Nam cũng nhấn mạnh cần kiểm chứng đồng thời cao độ mặt nước, độ sâu và sai số tán xạ radar dưới thảm thực vật [6].",
    ]),
    ("1.1.3. Tình hình nghiên cứu trong nước và hướng tiếp cận của đồ án", [
        "Ở trong nước, ảnh Sentinel-1 kết hợp GIS và DEM đã được ứng dụng tại Bình Định [11], Đồng bằng sông Cửu Long [13] và kết hợp số liệu vết lũ tại Quảng Nam [12]. Riêng tại đồng bằng Tuy Hòa – Phú Yên trong đợt lũ 26–30/11/2021, Lê Đức Hạnh và cộng sự (2022) phối hợp Sentinel-1, 109 điểm đo GPS/RTK và bản đồ 1:10.000 lập bản đồ diện tích ngập các địa phương [9]; Nguyễn Thị Minh Tâm và cộng sự (2023) xây dựng bản đồ nhám Manning từ lớp phủ cho mô hình thủy lực [10]; còn Lương Hữu Dũng và cộng sự (2024) dùng 59 mặt cắt đo đạc thực địa chạy HEC-RAS 1D/2D và khảo sát 20 vết lũ dọc sông Ba [8].",
        "Khi không có bình đồ đo sâu toàn vùng, đồ án sử dụng mô hình nước nông hai chiều đầy đủ BG_Flood trên GPU ở độ phân giải 30 m kết hợp đào hạ thấp lòng sông có ràng buộc bảo vệ công trình trên nền Copernicus DEM, sau đó đối chiếu đa nguồn với ảnh Sentinel-1 và hai bộ số liệu thực địa công bố trên [8], [9].",
    ]),
    ("1.2. Cơ sở lý thuyết về viễn thám, GIS và dữ liệu địa hình DEM", None),
    ("1.2.1. Viễn thám radar (SAR) và ảnh vệ tinh Sentinel-1", [
        "Trong điều kiện mây bão kéo dài, cảm biến radar chủ động Sentinel-1 băng tần C (tần số 5,405 GHz, chế độ IW, độ phân giải mặt đất ~10 m) cho phép quan trắc mặt nước bất kể ngày đêm [1], [11], [14].",
        "Khả năng tách mặt nước dựa trên tán xạ ngược σ⁰ (dB) (Hình 1.1) [1]: đất khô, đồng ruộng tạo tán xạ khuếch tán sáng; mặt nước phẳng gây phản xạ gương cho σ⁰ rất tối (−15 đến −25 dB); còn nhà cửa, cây cao trên nước gây phản xạ góc đôi rất sáng khiến SAR dễ bỏ sót ngập trong đô thị [1], [9].",
    ]),
]

CHUONG_1_AFTER_FIG1_1_TO_EQ1 = [
    ("AFTER_FIG1_1", [
        "Sau bước hiệu chỉnh quỹ đạo, lọc nhiễu đốm và hiệu chỉnh bức xạ địa hình (RTC), ảnh σ⁰ được tách nhị phân bằng ngưỡng Otsu [11]. Để loại trừ các vùng tối do bóng địa hình trên sườn núi dốc, quy trình kết hợp thêm chỉ số Độ cao so với dòng chảy gần nhất (Height Above the Nearest Drainage – HAND) [21] đo chênh cao thẳng đứng Δz_HAND (m) tới ô dòng chảy gần nhất theo hướng dốc: vùng bãi bồi có giá trị HAND thấp được giữ lại, còn sườn núi cao (HAND > 15 m) bị loại bỏ [21].",
    ]),
    ("1.2.2. Hệ thống thông tin địa lý, tham số hóa bề mặt và cơ sở dữ liệu", [
        "GIS đồng bộ hai mô hình dữ liệu về cùng hệ quy chiếu tọa độ (như hệ phẳng WGS 84 / UTM múi 49 Bắc – EPSG:32649 cho các bộ dữ liệu vệ tinh mở) và tâm lưới [2]: vector (điểm, đường, vùng gắn bảng thuộc tính cho sông suối, công trình, vết lũ, ranh giới) và raster (ma trận 30 × 30 m cho DEM, độ dốc, lớp phủ, nhám và độ sâu ngập).",
        "Từ lớp phủ ESA WorldCover [15], bước tham số hóa gán hệ số nhám Manning n (s/m¹/³) kèm hiệu chỉnh bù vi địa hình trên đồng bằng [10], biên tập lớp thấm tham chiếu gồm tổn thất ban đầu IL (mm) và tốc độ thấm liên tục CL (mm/h) để quy đổi sang cường độ thấm I (m/s) trong phương trình (2) theo hệ số 1 mm/h = 1/(3,6 × 10⁶) m/s [4], đồng thời tạo mặt nạ mặt nước thường xuyên WF để tách sông hồ sẵn có khỏi vùng đất ngập lũ.",
        "Để quản lý tập trung toàn bộ dữ liệu sau mô phỏng thay cho tệp rời rạc, kho dữ liệu được đóng gói theo chuẩn OGC GeoPackage (.gpkg) trên nền SQLite [2]: tích hợp vector gắn chỉ mục không gian R-tree (tăng tốc ST_Within, ST_Intersects), bảng thuộc tính khóa chính nguyên (INTEGER PRIMARY KEY), khung nhìn SQL Views và siêu dữ liệu ISO 19115, liên kết theo đường dẫn tương đối với các tệp ảnh GeoTIFF 30 m nén DEFLATE [2].",
    ]),
    ("1.2.3. Mô hình số độ cao (DEM) và hạn chế thiếu lòng dẫn dưới mặt nước", [
        "Trong mô hình 2D, DEM quyết định trực tiếp hướng chảy, tiết diện thoát lũ và độ sâu ngập [6]. Cần phân biệt Mô hình số bề mặt (DSM, bao gồm cả tán cây, mái công trình và mặt nước) với Mô hình số địa hình mặt đất (DTM); dữ liệu Copernicus DEM GLO-30 thu nhận từ radar băng tần X thực chất thuộc loại DSM [6], [16].",
        "Do sóng radar băng tần X không xuyên qua mặt nước và vùng sông hồ trong DEM vệ tinh được gán phẳng theo cao độ mặt nước lúc chụp, dữ liệu gặp ba hạn chế khi đưa vào mô phỏng thủy lực [6], [7]: sai số dương tại khu vực rừng cây và đô thị, gờ cao giả tại các cầu cống nhỏ (≤ 4 ô) chắn ngang suối, và thiếu phần lòng dẫn nằm dưới mặt nước trên các sông lớn (Hình 1.2) gây tràn bờ sớm.",
    ]),
    ("1.3. Cơ sở lý thuyết mô hình thủy động lực hai chiều BG_Flood", None),
    ("1.3.1. Hệ phương trình nước nông hai chiều (SWE)", [
        "Tại mỗi ô lưới (x, y) ở thời điểm t, gọi z (m) là cao độ đáy và h ≥ 0 (m) là chiều sâu nước; cao độ mặt nước η = z + h thỏa mãn đồng nhất thức biến thiên [3], [4]:",
    ]),
]

CHUONG_1_PART2 = [
    ("AFTER_EQ1", [
        "Theo (1), đào hạ đáy hợp lý (Δz < 0) làm tăng chiều sâu dẫn dòng (Δh > 0) và hạ mặt nước (Δη < 0) dọc đoạn khơi sâu, hạn chế tràn bờ sớm. Độ lớn vận tốc là |U| = √(u² + v²) (m/s) và lưu lượng đơn vị cục bộ q = h · |U| (m²/s), phân biệt với tổng lưu lượng mặt cắt Q (m³/s).",
        "Hệ phương trình nước nông Saint-Venant (2D SWE) dựa trên bảo toàn khối lượng và động lượng gồm phương trình liên tục (2) [3], [4]:",
    ]),
    ("AFTER_EQ2", [
        "Trong đó h là chiều sâu, (u, v) là vận tốc trung bình theo chiều sâu, R (m/s) là cường độ mưa, I (m/s) là tổn thất thấm và q_r (m/s) là nguồn xả sông thẳng đứng [4]. Hai phương trình động lượng theo phương x, y là:",
    ]),
    ("AFTER_EQ34", [
        "Với g = 9,81 m/s², −gh ∂z/∂x, −gh ∂z/∂y là thành phần trọng lực theo dốc đáy và Sfx = n²u√(u² + v²)/h⁴/³, Sfy = n²v√(u² + v²)/h⁴/³ là độ dốc ma sát đáy Manning [3], [4].",
    ]),
    ("1.3.2. Lưới thể tích hữu hạn, điều kiện ổn định CFL và khối GPU của BG_Flood", [
        "Mô hình BG_Flood giải hệ (2)–(4) bằng lược đồ thể tích hữu hạn bậc hai Kurganov–Petrova bảo toàn trạng thái tĩnh, ngưỡng khô – ướt ε = 0,0001 m (tính vận tốc khi h > 0,001 m), tái tạo Minmod (θ = 1,3) tại tâm ô Δx = Δy = 30 m (Hình 1.3a) và tích phân Predictor–Corrector [4]. Bước thời gian Δt co giãn theo điều kiện ổn định CFL [4]:",
    ]),
    ("AFTER_EQ5_AND_BLOCKS", [
        "Với C = 0,5 và vận tốc sóng √(gh), trên lưới 30 m tại Phú Yên Δt đạt trung bình ~0,41 giây/bước. Trên GPU (Hình 1.3b), miền tính chia thành các khối 16 × 16 = 256 ô bọc viền halo 1 ô (mảng 18 × 18), tự động loại khối khô dưới mặt nạ lọc đáy [4]. Bản triển khai GPU Python/CuPy nhánh R2 bổ sung tham số minmask và hoán đổi quy ước mã biên loại 1 (mực nước cho trước) với loại 2 (thoát tự do) so với tài liệu C++ gốc [4].",
    ]),
    ("1.4. Cơ sở ước lượng độ sâu lòng sông và chỉ số đánh giá", None),
    ("1.4.1. Quan hệ hình học thủy lực ước tính độ sâu lòng dẫn", [
        "Khi thiếu bình đồ đo sâu, độ sâu tim sông đại diện d (m) được ước lượng từ quan hệ thủy lực [3], [7]. Các đoạn phi thủy triều dốc dương (d ≥ 0,10 m, nhám n = 0,035 s/m¹/³, độ dốc thủy lực S > 0) giải theo phương trình Manning [3], [7]:",
    ]),
    ("AFTER_EQ6", [
        "Với A = W · d và bán kính thủy lực Rh. Các đoạn thủy triều hoặc mặt nước phẳng áp dụng biến thể hàm lũy thừa [7] hiệu chỉnh từ HydroMT [18]:",
    ]),
    ("AFTER_EQ7", [
        "Thay cho công thức gốc (c = 0,27, f = 0,30 theo Q_bf kèm sàn 1,0 m [18]), đồ án dùng lưu lượng trung bình nhiều năm Q_mean [5] và bỏ sàn 1,0 m để giữ ước lượng cận dưới an toàn, tránh đào quá sâu ở các nhánh nhỏ.",
    ]),
    ("1.4.2. Các chỉ số định lượng đánh giá kết quả mô phỏng", [
        "Trên chuỗi cao độ vết lũ thực địa η_thực đo,k so với mô phỏng η_mô phỏng,k (N điểm), đồ án đánh giá đồng thời sai số cao độ và tương quan xu thế qua bốn chỉ số gồm Bias = Σ(η_mô phỏng,k − η_thực đo,k)/N, MAE = Σ|η_mô phỏng,k − η_thực đo,k|/N, RMSE = √(Σ(η_mô phỏng,k − η_thực đo,k)²/N) và hệ số tương quan Pearson R. Với ảnh Sentinel-1 SAR (ngưỡng h > 0,3 m), bốn nhóm TP, FP, FN, TN xác định CSI, F1, Precision và Recall [6], [11]:",
    ]),
    ("AFTER_EQ8_9", [
        "Các chỉ số (8)–(9) nhận giá trị từ 0 đến 1 (0%–100%), kết hợp cùng Bias, MAE, RMSE và R để đánh giá kết quả mô phỏng của hai kịch bản BASE và CENTRAL.",
    ]),
]
