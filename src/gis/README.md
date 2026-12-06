# Mô-đun GIS & Trực quan hóa Động (`src/gis/`)

- [`build_geodatabase_qgis.py`](build_geodatabase_qgis.py): Dựng `gis/PhuYen_Flood_BGFlood_2021.gpkg` (8 lớp vector, 4 bảng, 4 SQL Views, ISO 19115, R-tree) và đồng bộ 19 lớp raster GeoTIFF 30 m (`EPSG:32649`).
- [`generate_flood_animations.py`](generate_flood_animations.py): Xuất chuỗi 35 khung hình (`3–105 h`) lan truyền độ sâu ngập và trường vận tốc/lưu lượng đơn vị dạng `.mp4`, `.gif` và trình chiếu `.html` tương tác.

Cấu hình dữ liệu bằng biến môi trường `PHUYEN_DATA_DIR` và đường dẫn FFmpeg qua `FFMPEG_PATH` (hoặc cài `ffmpeg` trên `PATH`). Xem hướng dẫn tại [`guides/06_GEODATABASE_QGIS_VA_VIDEO.md`](../../guides/06_GEODATABASE_QGIS_VA_VIDEO.md).
