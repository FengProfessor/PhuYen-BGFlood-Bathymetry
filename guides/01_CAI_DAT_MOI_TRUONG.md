# 01. Cài đặt môi trường từ máy trắng (Windows & Linux)

Hướng dẫn này giúp bạn chuẩn bị đầy đủ môi trường Python (CPU hoặc CUDA GPU), công cụ GIS và bộ công cụ biên soạn đồ án.

---

## Bước 1: Kiểm tra cấu hình phần cứng phù hợp với nhu cầu

| Mục tiêu sử dụng | CPU | RAM | GPU | Dung lượng ổ cứng |
| :--- | :--- | :--- | :--- | :--- |
| **Chạy kiểm thử phần mềm, benchmark nhỏ R1/R2/R3 (CPU), kiểm tra GeoDatabase & biên soạn đồ án** | Bất kỳ CPU 4+ nhân | 8 GB | Không bắt buộc | ~500 MB |
| **Chạy mô phỏng toàn miền Phú Yên (`2.100 × 2.100 = 4,41 triệu ô`, `120 h`)** | 8+ nhân | 16–32 GB | NVIDIA CUDA **≥ 16 GB VRAM** *(thực tế đồ án dùng NVIDIA RTX A4000 16 GB, đỉnh VRAM ~14,89 GB)* | ~10 GB trống cho raster & NetCDF |

---

## Bước 2: Clone kho mã nguồn

```powershell
git clone https://github.com/FengProfessor/PhuYen-BGFlood-Bathymetry.git
cd PhuYen-BGFlood-Bathymetry
```

---

## Bước 3: Tạo môi trường ảo Python (`>= 3.10`) và cài thư viện

### Cách A — Dùng `venv` chuẩn của Python (khuyên dùng cho kiểm thử nhanh trên CPU)

**Trên Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

**Trên Linux / macOS:**
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Cách B — Dùng Conda / Miniconda (khuyên dùng khi chạy CUDA GPU trên Windows)

> **Mẹo thực tế trên máy Lab ổ C nhỏ:** Nếu ổ `C:` còn ít dung lượng, hãy cài Miniconda vào ổ `D:\Miniconda3` và đặt thư mục cache gói về ổ `D:` trước khi tạo môi trường.

```powershell
conda create -n bgflood-phuyen python=3.11 -y
conda activate bgflood-phuyen
pip install -r requirements.txt
```

### Cài đặt bổ sung cho NVIDIA CUDA GPU *(chỉ làm nếu máy có GPU NVIDIA)*

1. Kiểm tra phiên bản driver & CUDA bằng lệnh `nvidia-smi`.
2. Cài gói `cupy` khớp đúng phiên bản CUDA (ví dụ CUDA 12.x):
   ```powershell
   pip install cupy-cuda12x
   ```
3. Kiểm tra `cupy` nhận GPU thành công:
   ```powershell
   python -c "import cupy as cp; print('GPU count:', cp.cuda.runtime.getDeviceCount()); print(cp.cuda.runtime.getDeviceProperties(0)['name'])"
   ```

---

## Bước 4: Kiểm tra môi trường chạy thông suốt ngay lập tức

Chạy lệnh sau tại thư mục gốc repository:

```powershell
python -X utf8 -m ruff check src benchmarks tests thesis/builder --select E9,F
python -X utf8 -m pytest -v
```

Nếu tất cả đều hiện **`PASS`** (mã thoát `0`), môi trường Python của bạn đã sẵn sàng 100%!

---

## Bước 5: Cài phần mềm hỗ trợ bổ sung *(tùy chọn theo từng chặng)*

1. **QGIS 3.44 LTR** *(cho Bước 6 — mở dự án bản đồ & GeoDatabase)*:
   - Tải tại https://qgis.org/download/ (chọn bản Long Term Release 3.44+).
2. **FFmpeg** *(cho Bước 6 — xuất video `.mp4` mô phỏng lan truyền lũ)*:
   - Trên Windows: `winget install Gyan.FFmpeg` (hoặc tải bản static và thêm `bin/` vào `PATH`, hoặc đặt biến môi trường `FFMPEG_PATH`).
   - Trên Ubuntu/Debian: `sudo apt-get install ffmpeg`.
3. **Microsoft Word** *(cho Bước 7 — chỉ cần nếu muốn tự động cập nhật số trang Mục lục / trường IEEE và xuất PDF qua Word COM trên Windows)*.

---

## Xử lý nhanh 4 lỗi hay gặp trên Windows

1. **Lỗi font tiếng Việt `UnicodeEncodeError: 'charmap' codec can't encode...`:**
   - Luôn thêm cờ `-X utf8` khi chạy Python trên Windows (`python -X utf8 ...`), hoặc bật `set PYTHONUTF8=1`.
2. **PowerShell báo lỗi không cho chạy `.ps1` (`ExecutionPolicy`):**
   - Dùng `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` trong phiên hiện tại, hoặc gọi trực tiếp `python -X utf8 benchmarks/small_r3/run_benchmarks.py ...` mà không cần sửa chính sách máy.
3. **Lỗi `rasterio` / `pyproj` không tìm thấy `proj.db`:**
   - Khi chạy trong `venv`/`conda`, đảm bảo chỉ có **1** bản `pyproj`/`rasterio` được cài trong chính môi trường đang kích hoạt; tránh trộn `OSGeo4W` của QGIS vào `PATH` của `venv`.
4. **Lỗi thiếu bộ nhớ VRAM khi chạy toàn miền Phú Yên (`4,41 triệu ô`):**
   - Đóng trình duyệt / ứng dụng nặng đồ họa trước khi chạy CUDA GPU (đỉnh tiêu thụ của miền `2.100 × 2.100` là `~14,89 GB` trên card `16 GB`).
