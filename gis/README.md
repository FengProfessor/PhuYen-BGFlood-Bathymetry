# Gói GeoDatabase & Dự án QGIS (`PhuYen_Flood_BGFlood_2021`)

Thư mục này chứa phiên bản vector & dự án QGIS nhẹ (< 500 KB) đã kiểm định toàn vẹn cấu trúc (`EPSG:32649`, đường dẫn tương đối `relative_paths = true`):

- [`PhuYen_Flood_BGFlood_2021.gpkg`](PhuYen_Flood_BGFlood_2021.gpkg): Chuẩn **OGC GeoPackage**, gồm:
  - **8 lớp vector** (ranh giới tỉnh/huyện, khung `63 × 63 km`, mạng sông 41 đoạn `B1`, 4 hộp nguồn xả lũ, 20 điểm vết lũ thực địa, đập Đồng Cam & thủy điện).
  - **4 bảng thuộc tính phi không gian** có khóa chính số nguyên (`PRIMARY KEY`).
  - **4 khung nhìn SQL (`SQL Views`)** đã đăng ký trong `gpkg_contents` (`v_sql_q1_district_deep_flood`, `v_sql_q2_top_b1_reaches_hydraulics`, `v_sql_q3_hwm_plain_validation`, `v_sql_q4_peak_forcing_vs_flood`).
  - **8 chỉ mục không gian R-tree** và **1 hồ sơ siêu dữ liệu ISO 19115**.
- [`PhuYen_Flood_BGFlood_2021.qgz`](PhuYen_Flood_BGFlood_2021.qgz): Dự án **QGIS 3.44+** phân 4 nhóm lớp theo cấu trúc chuẩn hóa.
- [`geodatabase_qc_and_queries.json`](geodatabase_qc_and_queries.json): Báo cáo kiểm định QC & kết quả thực thi 4 câu truy vấn SQL + 2 truy vấn không gian.

## Mở trực tiếp trong QGIS
1. Mở `PhuYen_Flood_BGFlood_2021.gpkg` để kiểm tra ngay 8 lớp vector, 4 bảng thuộc tính và 4 SQL Views mà không cần tải raster.
2. Để hiển thị đầy đủ cả **19 lớp raster GeoTIFF 30 m** trong `PhuYen_Flood_BGFlood_2021.qgz` (`31/31` lớp), đặt 19 tệp `.tif` từ bộ dữ liệu tái lập vào thư mục `gis/rasters/` (tạo lại bằng [`src/gis/build_geodatabase_qgis.py`](../src/gis/build_geodatabase_qgis.py)).

Kiểm tra tự động bằng Python (`sqlite3`):
```bash
python -m pytest tests/test_geodatabase_integrity.py -v
```
Hướng dẫn thực hành chi tiết xem tại [`guides/06_GEODATABASE_QGIS_VA_VIDEO.md`](../guides/06_GEODATABASE_QGIS_VA_VIDEO.md).
