# Nghiên cứu Ứng dụng Mô hình Thủy động lực `BG_Flood` (GPU) kết hợp Hiệu chỉnh DEM trong Thành lập Bản đồ Độ sâu Ngập lụt

[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-brightgreen.svg)](https://www.python.org/)
[![CI Verification](https://github.com/FengProfessor/PhuYen-BGFlood-Bathymetry/actions/workflows/ci.yml/badge.svg)](.github/workflows/ci.yml)
[![OGC GeoPackage](https://img.shields.io/badge/GIS-OGC%20GeoPackage%20%2B%20QGIS%203.44-success.svg)](gis/README.md)

> **Đồ án tốt nghiệp đại học** · **Trường Đại học Công nghệ – Đại học Quốc gia Hà Nội (VNU-UET)**  
> **Sinh viên thực hiện:** Võ Tá Phong · **Ngành:** Công nghệ Hàng không Vũ trụ  
> **Cán bộ hướng dẫn:** TS. Hà Minh Cường (chính) · ThS. Hoàng Tích Phúc (phụ)  
> **Khu vực nghiên cứu:** Hạ lưu sông Ba – tỉnh Phú Yên (đợt lũ 26–30/11/2021)

---

## 📌 Tổng quan (Overview)

Kho mã nguồn này cung cấp **trọn bộ quy trình mã nguồn mở có khả năng tái lập và hướng dẫn cầm tay chỉ việc từ A → Z** cho bài toán mô phỏng ngập lụt hai chiều độ phân giải `30 m` sử dụng mô hình thủy động lực [`BG_Flood`](https://github.com/CyprienBosserelle/BG_Flood) (chuyển thể Python/CuPy), kết hợp thuật toán đào hạ thấp lòng sông có ràng buộc an toàn trên dữ liệu Copernicus DEM GLO-30 (**Method 1 – Phạm vi B1**), kiểm chứng đa nguồn với ảnh vệ tinh **Sentinel-1A SAR + HAND ≤ 15 m + vết lũ thực địa**, đóng gói **OGC GeoPackage / QGIS 3.44**, và bộ công cụ **Docs-as-Code** để viết và tự động dựng quyển đồ án tốt nghiệp.

### English Summary
This repository provides a reproducible open-source workflow for 2D hydrodynamic flood depth mapping (`30 m` uniform grid, `2,100 × 2,100` cells, `EPSG:32649`) over the Lower Ba River Basin (Phu Yen, Vietnam, November 2021 flood) using a Python/CuPy implementation of `BG_Flood` coupled with constrained cosine-profile river bathymetry carving (**Method 1**, 41 major reaches, `z_floor = -3.50 m`, irrigation-weir protection), isolated synthetic verification suites (`R1 → R2 → R3`, 20/20 CUDA & CPU checks), dual-track Sentinel-1A SAR / HAND / HWM validation, an OGC GeoPackage (`PhuYen_Flood_BGFlood_2021.gpkg`), and a complete Docs-as-Code thesis authoring pipeline.

---

## 🧭 Kiểm tra nhanh trong 5 phút trên CPU *(Dành cho Cán bộ phản biện & Hội đồng)*

Không cần GPU NVIDIA và không cần tải dữ liệu raster lớn. Từ thư mục gốc repository:

```powershell
# 1. Cài phụ thuộc chuẩn
pip install -r requirements.txt

# 2. Kiểm tra lỗi cú pháp/biến (Ruff E9,F)
python -X utf8 -m ruff check src benchmarks tests thesis/builder paper_vjes/scripts --select E9,F

# 3. Chạy bộ unit test: Method 1 đào lòng sông, GeoDatabase OGC, vệ sinh kho & hồi quy R2/R3
python -X utf8 -m pytest -v
python -X utf8 -m pytest -v src/bg_flood_runtime/r2_boundary_fix/tests/test_runtime_fixes.py
python -X utf8 -m pytest -v src/bg_flood_runtime/r3_gradient_fix/tests/test_gradient_boundaries.py

# 4. Chạy kiểm thử bộ benchmark R1/R2 và R3 (dữ liệu tổng hợp)
python -X utf8 -m pytest -v benchmarks/small_r1_r2/test_small_benchmarks.py
python -X utf8 -m pytest -v benchmarks/small_r3/test_small_benchmarks.py

# 5. Chạy 12 bài kiểm tra toán tử thông lượng thực của R3 trên CPU
python -X utf8 benchmarks/small_r3/operator_checks.py --runtime src/bg_flood_runtime/r3_gradient_fix --device cpu --out operator_cpu_check.json
```

---

## 📚 Cẩm nang Cầm tay chỉ việc (Step-by-Step Guides)

Đọc tuần tự 8 tệp `.md` trong [`guides/`](guides/) để thực hành từ máy trắng tới khi hoàn thiện sản phẩm và viết xong quyển đồ án:

| Bước | Tài liệu hướng dẫn | Nội dung chính |
| :---: | :--- | :--- |
| **00** | [`guides/00_LO_TRINH_TONG_THE.md`](guides/00_LO_TRINH_TONG_THE.md) | Sơ đồ tổng thể 7 chặng & 2 lối đi nhanh (Phản biện vs Sinh viên tái tạo) |
| **01** | [`guides/01_CAI_DAT_MOI_TRUONG.md`](guides/01_CAI_DAT_MOI_TRUONG.md) | Cài Python/Conda, CPU vs CuPy+CUDA, QGIS 3.44, FFmpeg, xử lý lỗi Windows |
| **02** | [`guides/02_TAI_VA_CHUAN_HOA_DU_LIEU_MO.md`](guides/02_TAI_VA_CHUAN_HOA_DU_LIEU_MO.md) | Tải & đồng bộ 100% dữ liệu mở về lưới `2.100 × 2.100` (`30 m`, `EPSG:32649`) |
| **03** | [`guides/03_DAO_LONG_SONG_DEM_METHOD1.md`](guides/03_DAO_LONG_SONG_DEM_METHOD1.md) | Thuật toán đào mặt cắt $\cos^2$ + DHG/Manning + 3 chốt chặn an toàn |
| **04** | [`guides/04_CHAY_BG_FLOOD_VA_BENCHMARK.md`](guides/04_CHAY_BG_FLOOD_VA_BENCHMARK.md) | Cơ chế khối `16×16` / `halo` `18×18`, 4 hộp xả lũ, chạy `BASE` vs `CENTRAL` & benchmark `R1→R2→R3` |
| **05** | [`guides/05_KIEM_CHUNG_SAR_HAND_HWM.md`](guides/05_KIEM_CHUNG_SAR_HAND_HWM.md) | Kiểm chứng Sentinel-1A SAR (`HAND ≤ 15 m`), 20 vết lũ thực địa & diễn giải trung thực |
| **06** | [`guides/06_GEODATABASE_QGIS_VA_VIDEO.md`](guides/06_GEODATABASE_QGIS_VA_VIDEO.md) | Mở GeoPackage/QGIS 31 lớp, 4 SQL Views, chuẩn bản đồ `500 dpi`, xuất video `3–105 h` |
| **07** | [`guides/07_HUONG_DAN_VIET_VA_BIEN_SOAN_DO_AN.md`](guides/07_HUONG_DAN_VIET_VA_BIEN_SOAN_DO_AN.md) | **Cách viết đồ án:** dàn ý 3 chương, quy chuẩn từ ngữ/văn phong, 24 trích dẫn IEEE, tự động dựng `.docx`/`.pdf` & trả lời Hội đồng |

---

## 📖 Đọc Toàn văn Đồ án & Học cách Viết Đồ án (`thesis/`)

| Thành phần | Thư mục / Tệp | Mô tả |
| :--- | :--- | :--- |
| **Toàn văn đồ án dạng `.md`** | [`thesis/markdown/README.md`](thesis/markdown/README.md) | Bản hoàn chỉnh ngày 06/12/2026 (`00_Mo_dau` → `05_Phu_luc` & `Tom_tat_DATN.md`), đọc trực tiếp trên GitHub có LaTeX, bảng số liệu & hình |
| **Bộ quy chuẩn viết đồ án** | [`thesis/writing_standards/`](thesis/writing_standards/) | Quy ước thuật ngữ ($z/\eta/h/\Delta z/\delta z$), mẫu viết lại văn phong khách quan, chuẩn bản đồ 500 dpi, bảng đối chứng 24 nguồn mở, cẩm nang bảo vệ |
| **Pipeline *Docs-as-Code*** | [`thesis/builder/README.md`](thesis/builder/README.md) | Mã nguồn Python (`build_do_an.py`, `build_tom_tat.py`, `verify_thesis.py`) tự động dựng Word/PDF và kiểm định schema OOXML |
| **Bài báo tiếng Anh (VJES)** | [`paper_vjes/README.md`](paper_vjes/README.md) | Bản thảo hoàn chỉnh ngày 23/12/2026 chuẩn *Vietnam Journal of Earth Sciences* (`52 trang`, `11 hình 500 dpi`, `9 bảng`, `10 công thức OMML`, `25 tài liệu Harvard`) kèm script dựng tự động |

---

## 🔬 Kết quả Chính & Hình ảnh Tiêu biểu

### 1. Tổng hợp kết quả đối chứng chính (Chốt 06/12/2026)

| Miền thực nghiệm | Hạng mục đối chứng | Kết quả nổi bật | Tài liệu chứng cứ |
| :--- | :--- | :--- | :--- |
| **Bộ thử nhỏ R1 → R2 → R3** *(CUDA RTX A4000)* | Hồi quy biên tường & kênh mẫu `cos²` | Vá lỗi biên R1 (`−2.758,77 m³` hồ tĩnh → `0,0 m` sai số ở R2); R3 đạt **`20/20 PASS`** (trôi thể tích kín $\le 5{,}04\times 10^{-16}$); mặt cắt $\cos^2$ giảm **`54,33%`** RMSE độ sâu đồng thể tích (`IoU = 0,75`) và giữ nguyên `24/24` ô vùng bảo vệ. | [`benchmarks/small_r3/CUDA_EXECUTION_REPORT_20261119.md`](benchmarks/small_r3/CUDA_EXECUTION_REPORT_20261119.md) |
| **Phú Yên toàn miền (`30 m`, R1)** | `BASE` vs `CENTRAL` (`10,20 triệu m³` đào) | Tại `t = 102 h`, `CENTRAL` tăng **`+9,07%`** lưu lượng đơn vị lòng sông (`6,175 → 6,735 m²/s`), hạ mực nước TB `0,106 m`, giảm tràn bãi `4,99 km²` (`537,44 → 532,45 km²`). | [`thesis/markdown/03_Chuong3_Ket_qua_va_Thao_luan.md`](thesis/markdown/03_Chuong3_Ket_qua_va_Thao_luan.md) |
| **Kiểm chứng đa nguồn (`t = 102 h`)** | Sentinel-1A SAR & Thực địa 2021 | CSI SAR gốc `38,55%` (`BASE`) / `38,27%` (`CENTRAL`); sau lọc bóng núi `HAND ≤ 15 m` đạt `42,93%` / `42,63%` toàn dải và **`47,79%` / `47,48%`** trong đới bãi bồi (`Precision 62,91%`). 19 vết lũ đồng bằng đạt `R = 0,984`. | [`guides/05_KIEM_CHUNG_SAR_HAND_HWM.md`](guides/05_KIEM_CHUNG_SAR_HAND_HWM.md) |
| **Đóng gói GIS chuẩn OGC** | GeoPackage + QGIS 3.44 | `PhuYen_Flood_BGFlood_2021.gpkg` (`388 KB`) + 19 GeoTIFF (`102,7 MB`): `31/31` lớp hợp lệ, `8` R-tree, `4` SQL Views, `3` quan hệ liên bảng, ISO 19115. | [`gis/README.md`](gis/README.md) |

### 2. Thư viện Hình ảnh Tóm tắt (`docs/figures/`)

| Quy trình tổng thể | Khu vực nghiên cứu Phú Yên |
| :---: | :---: |
| ![Quy trình nghiên cứu](docs/figures/fig02_workflow.png) | ![Khu vực nghiên cứu Phú Yên](docs/figures/fig01_study_area.jpg) |
| **Phương pháp đào lòng sông Method 1** | **Chênh lệch độ sâu `CENTRAL − BASE` (`102 h`)** |
| ![Đào lòng sông Method 1](docs/figures/fig04_bathymetry_method1.jpg) | ![Chênh lệch độ sâu](docs/figures/fig06_depth_diff_base_central.jpg) |

---

## 📂 Cấu trúc Kho mã nguồn

```text
├── README.md                              # Trang chủ & hướng dẫn nhanh
├── LICENSE                                # Giấy phép GNU GPL v3.0 (tương thích BG_Flood)
├── NOTICE.md                              # Ghi công NIWA (BG_Flood), Deltares (HydroMT) & dữ liệu mở
├── CITATION.cff                           # Thông tin trích dẫn chuẩn học thuật
├── requirements.txt / pyproject.toml      # Môi trường phụ thuộc & cấu hình Ruff/Pytest
├── guides/                                # 8 bài hướng dẫn cầm tay chỉ việc từ 00 → 07 (.md)
├── src/
│   ├── bg_flood_runtime/                  # 3 bản runtime đóng băng R1, R2, R3 + CHANGELOG
│   ├── bathymetry/                        # Thuật toán Method 1 đào mặt cắt cos² + 3 chốt chặn
│   ├── validation/                        # Kiểm chứng Sentinel-1A SAR, HAND & số liệu thực địa
│   └── gis/                               # Tạo OGC GeoPackage/QGIS & xuất video 35 khung hình
├── benchmarks/                            # Bộ thử cô lập R1/R2 (15 ca) & R3 (20 ca) + báo cáo
├── configs/                               # Cấu hình BG_param BASE/CENTRAL, mưa ERA5, 4 hydrograph, bảng 41 đoạn sông
├── gis/                                   # PhuYen_Flood_BGFlood_2021.gpkg & .qgz (đường dẫn tương đối)
├── thesis/
│   ├── markdown/                          # Toàn văn đồ án & tóm tắt bản 06/12/2026 dạng .md
│   ├── writing_standards/                 # Bộ quy chuẩn thuật ngữ, văn phong, bản đồ 500 dpi, 24 nguồn mở
│   └── builder/                           # Bộ mã Python Docs-as-Code tự động dựng & kiểm định Word/PDF
├── paper_vjes/
│   ├── manuscript/                        # Bản thảo VJES (.docx, .pdf xem trước) & Cover Letter (23/12/2026)
│   ├── figures/                           # 11 hình chuẩn xuất bản 500 dpi (Figure 1..11.jpg)
│   └── scripts/                           # Script Python dựng bản thảo, OMML XML & xuất bản đồ/biểu đồ
├── tests/                                 # Bộ kiểm thử đơn vị, GeoDatabase & vệ sinh kho mã
└── docs/figures/                          # 8 hình minh họa tối ưu dung lượng cho GitHub
```

---

## 📜 Giấy phép & Trích dẫn (License & Citation)

- Mã nguồn phát hành theo giấy phép **[GNU General Public License v3.0 (GPL-3.0)](LICENSE)** để tuân thủ giấy phép gốc của mô hình thủy lực [`CyprienBosserelle/BG_Flood`](https://github.com/CyprienBosserelle/BG_Flood). Chi tiết ghi công xem tại [`NOTICE.md`](NOTICE.md).
- Khi sử dụng lại mã nguồn, phương pháp hoặc cấu trúc biên soạn đồ án, vui lòng trích dẫn theo tệp [`CITATION.cff`](CITATION.cff) (nút **"Cite this repository"** trên GitHub).
