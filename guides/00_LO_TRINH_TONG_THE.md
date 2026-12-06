# 00. Lộ trình tổng thể: Từ máy trắng đến mô phỏng thủy động lực, GeoDatabase & quyển Đồ án hoàn chỉnh

Tài liệu này là **bản đồ đường đi** dành cho bất kỳ ai (cán bộ phản biện, giảng viên hướng dẫn, sinh viên khóa sau) muốn hiểu, kiểm tra hoặc tái tạo toàn bộ đồ án tốt nghiệp tại hạ lưu sông Ba – tỉnh Phú Yên.

```text
[Bước 1: Cài môi trường] ──► [Bước 2: Chuẩn hóa dữ liệu mở 30m EPSG:32649]
                                      │
                                      ▼
                       [Bước 3: Đào lòng sông DEM (Method 1, 41 đoạn B1)]
                                      │
                                      ▼
   ┌────────── [Bước 4: Chạy BG_Flood (BASE vs CENTRAL) & Benchmark R1→R2→R3] ──────────┐
   │                                                                                     │
   ▼                                                                                     ▼
[Bước 5: Kiểm chứng Sentinel-1A SAR + HAND ≤ 15m + 20 vết lũ]        [Bước 6: Đóng gói GeoPackage/QGIS + Video 35 khung]
   │                                                                                     │
   └──────────────────────────────────────────┬──────────────────────────────────────────┘
                                              ▼
                       [Bước 7: Viết đồ án chuẩn khoa học, xuất Word/PDF & Bảo vệ]
```

---

## Bảng dẫn đường 8 bài hướng dẫn cầm tay chỉ việc

| Chặng | Tệp hướng dẫn | Bạn sẽ làm được gì sau khi đọc? | Thời gian ước tính |
| :---: | :--- | :--- | :---: |
| **01** | [`01_CAI_DAT_MOI_TRUONG.md`](01_CAI_DAT_MOI_TRUONG.md) | Cài Python `>= 3.10`, tạo môi trường ảo, cài thư viện GIS/khoa học (`rasterio`, `geopandas`, `netCDF4`), chọn chế độ **CPU** hay **CUDA GPU**, cài QGIS 3.44 LTR & FFmpeg, xử lý các lỗi thường gặp trên Windows. | 15–20 phút |
| **02** | [`02_TAI_VA_CHUAN_HOA_DU_LIEU_MO.md`](02_TAI_VA_CHUAN_HOA_DU_LIEU_MO.md) | Tải 100% dữ liệu mở (Copernicus DEM GLO-30, ESA WorldCover 10 m, ERA5, HydroRIVERS, Sentinel-1A SAR, HAND 30 m), quy chiếu về cùng khung `2.100 × 2.100` ô (`30 m`, `EPSG:32649`). | 30–60 phút |
| **03** | [`03_DAO_LONG_SONG_DEM_METHOD1.md`](03_DAO_LONG_SONG_DEM_METHOD1.md) | Hiểu bản chất vì sao DEM vệ tinh thiếu đáy sông, chạy thuật toán đào mặt cắt $\cos^2$ kết hợp 3 ràng buộc an toàn (`-3,50 m` floor, bảo vệ Đập Đồng Cam, loại trừ kênh tưới). | 10–15 phút |
| **04** | [`04_CHAY_BG_FLOOD_VA_BENCHMARK.md`](04_CHAY_BG_FLOOD_VA_BENCHMARK.md) | Hiểu lưới khối `16 × 16` + viền đệm `halo` `18 × 18`, lý do chọn 4 hộp nguồn xả lũ, chạy lại kịch bản `BASE` vs `CENTRAL` và tự chạy **bộ kiểm chứng R1 → R2 → R3** trên CPU/GPU. | 5 phút (CPU) / 1 giờ (full GPU) |
| **05** | [`05_KIEM_CHUNG_SAR_HAND_HWM.md`](05_KIEM_CHUNG_SAR_HAND_HWM.md) | Tính ma trận sai số `TP/FP/FN/CSI`, lọc bóng núi bằng `HAND ≤ 15 m`, đối chiếu 20 vết lũ thực địa và cách diễn giải kết quả trung thực (kể cả khi `CENTRAL` và `BASE` sát nhau). | 15 phút |
| **06** | [`06_GEODATABASE_QGIS_VA_VIDEO.md`](06_GEODATABASE_QGIS_VA_VIDEO.md) | Mở tệp OGC GeoPackage (`31/31` lớp trong QGIS 3.44), chạy 4 câu SQL Views, áp dụng quy chuẩn xuất bản đồ `500 dpi` và tạo video mô phỏng động 35 khung hình (`3–105 h`). | 20 phút |
| **07** | [`07_HUONG_DAN_VIET_VA_BIEN_SOAN_DO_AN.md`](07_HUONG_DAN_VIET_VA_BIEN_SOAN_DO_AN.md) | **Cầm tay chỉ việc viết đồ án:** thiết kế dàn ý 3 chương, quy chuẩn thuật ngữ – văn phong khách quan, quản lý 24 nguồn mở IEEE, đọc toàn văn `.md`, dựng `.docx` tự động bằng Python và chuẩn bị bảo vệ. | 1–2 giờ đọc & thực hành |

---

## Hai lối đi nhanh tùy theo vai trò của bạn

1. **Nếu bạn là Cán bộ phản biện / Hội đồng (cần kiểm tra chương trình trong 5 phút, không cần GPU hay tải raster lớn):**
   - Đọc [`01_CAI_DAT_MOI_TRUONG.md`](01_CAI_DAT_MOI_TRUONG.md) (Mục 1–2) → chạy ngay bộ kiểm thử tự động trên CPU:
     ```bash
     python -X utf8 -m pytest -v
     python -X utf8 -m pytest -v src/bg_flood_runtime/r2_boundary_fix/tests/test_runtime_fixes.py
     python -X utf8 -m pytest -v src/bg_flood_runtime/r3_gradient_fix/tests/test_gradient_boundaries.py
     python -X utf8 -m pytest -v benchmarks/small_r1_r2/test_small_benchmarks.py
     python -X utf8 -m pytest -v benchmarks/small_r3/test_small_benchmarks.py
     python -X utf8 benchmarks/small_r3/operator_checks.py --runtime src/bg_flood_runtime/r3_gradient_fix --device cpu --out operator_check_result.json
     ```
   - Mở [`../gis/PhuYen_Flood_BGFlood_2021.gpkg`](../gis/PhuYen_Flood_BGFlood_2021.gpkg) bằng QGIS để xem 8 lớp vector, 4 bảng thuộc tính và 4 SQL Views.
   - Đọc trực tiếp toàn văn đồ án bản chốt ngay trên GitHub tại [`../thesis/markdown/README.md`](../thesis/markdown/README.md).

2. **Nếu bạn là Sinh viên / Nhà nghiên cứu muốn tái tạo từ đầu hoặc viết đồ án theo mô hình *Docs-as-Code*:**
   - Làm tuần tự từ [`01`](01_CAI_DAT_MOI_TRUONG.md) → [`07`](07_HUONG_DAN_VIET_VA_BIEN_SOAN_DO_AN.md), kết hợp bộ quy chuẩn viết trong [`../thesis/writing_standards/`](../thesis/writing_standards/).
