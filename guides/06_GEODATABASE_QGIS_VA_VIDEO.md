# 06. Đóng gói GeoDatabase (OGC GeoPackage), chuẩn bản đồ QGIS 500 dpi & xuất Video 35 khung hình

Tài liệu này hướng dẫn cách mở và kiểm tra tệp GeoDatabase tích hợp có sẵn trong [`../gis/`](../gis/), cách tự tạo lại toàn bộ cơ sở dữ liệu + `19` lớp raster, quy chuẩn dàn trang bản đồ khoa học trên QGIS 3.44 LTR và cách xuất video mô phỏng động.

---

## 1. Mở nhanh GeoDatabase & Dự án QGIS có sẵn (`gis/`)

![Kết quả tích hợp GeoDatabase trong QGIS 3.44](../docs/figures/fig08_geodatabase_qgis.jpg)

Trong kho Git đã đính kèm sẵn gói nhẹ (`< 450 KB`):
- [`../gis/PhuYen_Flood_BGFlood_2021.gpkg`](../gis/PhuYen_Flood_BGFlood_2021.gpkg): Gồm **8 lớp vector** (`EPSG:32649`), **4 bảng thuộc tính**, **4 SQL Views** (`v_sql_q1_district_deep_flood`, `v_sql_q2_top_b1_reaches_hydraulics`, `v_sql_q3_hwm_plain_validation`, `v_sql_q4_peak_forcing_vs_flood`), **8 chỉ mục không gian R-tree** và **1 hồ sơ ISO 19115**.
- [`../gis/PhuYen_Flood_BGFlood_2021.qgz`](../gis/PhuYen_Flood_BGFlood_2021.qgz): Dự án **QGIS 3.44** đã cấu hình `relative_paths = true` (0 đường dẫn cứng).

### Cách kiểm tra ngay trong QGIS
1. Mở QGIS 3.44 → kéo thả [`../gis/PhuYen_Flood_BGFlood_2021.gpkg`](../gis/PhuYen_Flood_BGFlood_2021.gpkg) vào cửa sổ **Layers** → chọn toàn bộ các lớp vector, bảng và 4 SQL Views để xem ngay thuộc tính và truy vấn.
2. Nếu bạn đã tải/tạo đủ **19 lớp raster GeoTIFF 30 m** đặt trong thư mục `gis/rasters/`, hãy mở trực tiếp [`../gis/PhuYen_Flood_BGFlood_2021.qgz`](../gis/PhuYen_Flood_BGFlood_2021.qgz) để nạp toàn bộ **31/31 lớp** phân thành 4 nhóm hoàn chỉnh.
3. Kiểm tra toàn vẹn tự động bằng Python (`sqlite3`):
   ```bash
   python -X utf8 -m pytest tests/test_geodatabase_integrity.py -v
   ```

### Tự dựng lại toàn bộ GeoDatabase + 19 lớp Raster từ NetCDF
```powershell
$env:PHUYEN_DATA_DIR = "D:\DuLieuPhuYen"
python -X utf8 src/gis/build_geodatabase_qgis.py
```

---

## 2. Quy trình 6 bước vẽ bản đồ chuẩn khoa học trên QGIS Print Layout

Để bản đồ trong đồ án đạt chuẩn tạp chí khoa học và **không mắc lỗi "AI / slide hóa"**, luôn tuân thủ quy trình đầy đủ tại [`../thesis/writing_standards/quy_chuan_ban_do_va_bieu_do.md`](../thesis/writing_standards/quy_chuan_ban_do_va_bieu_do.md):

1. **Nền vector sạch, tuyệt đối tránh tile XYZ có watermark:** Dùng lớp polygon ranh giới tỉnh/biển tô phẳng đồng nhất (`#F2F2EE` đất liền lân cận, `#D2E7F5` Biển Đông); không dùng web tile dễ dính chữ `"API KEY REQUIRED"`.
2. **Phủ kín DEM nền & Hillshade:** Lớp DEM + Hillshade (`Multiply`, ~40% opacity) phải phủ kín mọi điểm biên/vết lũ hiển thị trên bản đồ.
3. **Không đặt hộp callout bo tròn / nhãn pill kiểu slide:** Trên bản đồ chỉ đặt số hiệu `(1)–(4)` hoặc nhãn địa danh Arial mảnh có `halo` trắng `0,45–0,55 mm`; mọi thông số tọa độ, số ô GPU, lưu lượng đưa ra **Bảng** và **Chú thích hình (Caption)**.
4. **Khung lưới tọa độ & Legend góc vuông:** Chú giải dùng `QgsLayoutItemLegend` nền trắng góc vuông, viền đen mảnh `0,35 mm`; lưới tọa độ 4 cạnh kiểu `Frame and Annotations Only` (tắt dấu thập `+` rối mắt bên trong).
5. **Inset định vị Việt Nam:** Đặt gọn ở vùng biển trống, tô màu trung tính, thể hiện đầy đủ **Quần đảo Hoàng Sa và Trường Sa**, nối bằng `Map Overview` thay vì mũi tên nét đứt cắt ngang chữ.
6. **Xuất ảnh `500 dpi` hệ màu RGB:** Khổ in vừa trang A4, font Arial đọc rõ khi in.

---

## 3. Xuất Video mô phỏng động 35 khung hình (`3–105 h`)

Script [`../src/gis/generate_flood_animations.py`](../src/gis/generate_flood_animations.py) đọc trực tiếp hai tệp NetCDF (`BASE` và `CENTRAL`), chuỗi mưa và 4 đường lưu lượng từ `configs/` để xuất đồng thời:
- Video độ sâu lan truyền toàn miền Phú Yên (`.mp4` & `.gif`).
- Video trường vận tốc $|U|$ kèm vector hướng dòng và lưu lượng đơn vị $q$ tại đồng bằng Tuy Hòa (`.mp4` & `.gif`).
- Trang trình chiếu tương tác `.html` tự chứa (xem được trên mọi trình duyệt khi bảo vệ, không phụ thuộc Internet).

### Lệnh chạy
```powershell
$env:PHUYEN_DATA_DIR = "D:\DuLieuPhuYen"
# Đảm bảo ffmpeg có trong PATH (hoặc đặt $env:FFMPEG_PATH = "C:\path\to\ffmpeg.exe")
python -X utf8 src/gis/generate_flood_animations.py
```
Kết quả được xuất vào thư mục `outputs/animations/`.
