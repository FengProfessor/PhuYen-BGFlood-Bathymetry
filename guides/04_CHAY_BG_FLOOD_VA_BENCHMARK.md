# 04. Chạy mô hình BG_Flood (BASE vs CENTRAL) & Bộ kiểm chứng R1 → R2 → R3

Tài liệu này hướng dẫn chi tiết:
1. Cơ chế lưới khối `16 × 16` + viền đệm `halo` `18 × 18` và thiết lập **4 hộp nguồn xả lũ**.
2. Cách chạy **bộ kiểm tra 5 phút trên CPU** dành cho Cán bộ phản biện (không cần GPU hay dữ liệu tỉnh nặng).
3. Cách chạy **bộ kiểm chứng 15 ca (R1/R2)** và **20 ca cô lập (R3)** trên CPU hoặc CUDA GPU.
4. Cách chạy lại cặp mô phỏng đối chứng toàn tỉnh Phú Yên (`BASE` vs `CENTRAL`, `120 h`).

---

## Phần A: Kiến trúc `BG_Flood` trên miền Phú Yên (`2.100 × 2.100`)

![Cấu trúc ô lưới và khối GPU BG_Flood](../docs/figures/fig03_gpu_halo_grid.png)

1. **Khối GPU `16 × 16` và viền đệm `halo` `18 × 18`:**
   - Khung tính `63 × 63 km` (`30 m`) chia thành `2.100 × 2.100 = 4.410.000` ô.
   - Đặt `initlevel = minlevel = maxlevel = 0` để giữ lưới đều `30 m`, gom thành `132 × 132 = 17.424` khối `16 × 16` (`256` ô thực/khối).
   - Mỗi khối được bọc thêm viền đệm `1` ô ở 4 phía thành mảng `18 × 18 = 324` phần tử để trao đổi thông lượng giữa các khối liền kề trước mỗi nửa bước thời gian Predictor/Corrector.
   - Ngưỡng lọc đáy `minmask = -4,00 m` giữ lại toàn bộ `100%` khối (`z_min` của cửa biển là `-3,00 m`, DEM đào chặn sàn ở `-3,50 m`).
2. **Điều kiện 4 biên miền tính:**
   - **Biên Tây (`left = 0`):** Tường kín phản xạ, giữ 100% nước xả từ thượng nguồn sông Ba chảy xuôi về phía Đông.
   - **Biên Đông, Bắc, Nam (`right = top = bottom = 2`):** Thoát tự do ra biển Đông (chỉ lưu lượng dư tràn qua rìa mở mới thoát ra ngoài).
3. **Bốn hộp nguồn xả lũ (`river = Fluxfile, xstart, xend, ystart, yend;`):**
   - Trong `BG_Flood`, lưu lượng $Q(t)$ được rải đều lên hộp diện tích $A_{\text{hộp}}$ để cộng tốc độ dâng $(\partial h/\partial t)_{\text{river}} = Q(t)/A_{\text{hộp}}$ với vận tốc bơm bằng `0`, tránh gây vọt cột nước cục bộ:

| STT | Nguồn sông | Tệp đường quá trình (`configs/hydrographs/`) | Tọa độ hộp EPSG:32649 (m) | Số ô GPU |
| :---: | :--- | :--- | :--- | :---: |
| **(1)** | **Sông Ba Hạ** | [`xa_lu_BaHa_Nov2021_V40_sync.txt`](../configs/hydrographs/xa_lu_BaHa_Nov2021_V40_sync.txt) | `270.030–270.630 E; 1.441.000–1.443.000 N` | `1.496` |
| **(2)** | **Hồ Sông Hinh** | [`xa_lu_BanThach_V43.txt`](../configs/hydrographs/xa_lu_BanThach_V43.txt) | `276.000–277.000 E; 1.424.500–1.425.500 N` | `1.225` |
| **(3)** | **Sông Kỳ Lộ** | [`xa_lu_KyLo_V40_sync.txt`](../configs/hydrographs/xa_lu_KyLo_V40_sync.txt) | `289.000–290.000 E; 1.476.500–1.477.500 N` | `1.190` |
| **(4)** | **Nhánh Tuy An** | [`xa_lu_TuyAn_V40_sync.txt`](../configs/hydrographs/xa_lu_TuyAn_V40_sync.txt) | `301.000–302.000 E; 1.473.500–1.474.500 N` | `1.190` |

---

## Phần B: Bài kiểm tra 5 phút trên CPU *(Dành cho Cán bộ phản biện)*

Không cần GPU, không cần tải dữ liệu tỉnh nặng. Chạy 4 lệnh sau tại thư mục gốc repository:

```powershell
# 1. Kiểm tra cú pháp tĩnh (Ruff E9/F)
python -X utf8 -m ruff check src benchmarks tests thesis/builder --select E9,F

# 2. Chạy toàn bộ unit test: thuật toán đào sông Method 1, GeoDatabase, vệ sinh repo, hồi quy R2 & R3
python -X utf8 -m pytest -v
python -X utf8 -m pytest -v src/bg_flood_runtime/r2_boundary_fix/tests/test_runtime_fixes.py
python -X utf8 -m pytest -v src/bg_flood_runtime/r3_gradient_fix/tests/test_gradient_boundaries.py

# 3. Chạy kiểm thử bộ benchmark R1/R2 và R3 (trên dữ liệu tổng hợp)
python -X utf8 -m pytest -v benchmarks/small_r1_r2/test_small_benchmarks.py
python -X utf8 -m pytest -v benchmarks/small_r3/test_small_benchmarks.py

# 4. Chạy kiểm tra 12 cấu hình toán tử thông lượng thực của R3 trên CPU
python -X utf8 benchmarks/small_r3/operator_checks.py --runtime src/bg_flood_runtime/r3_gradient_fix --device cpu --out operator_cpu_check.json
```

**Kỳ vọng đạt:** mọi lệnh đều trả `PASS` (mã thoát `0`). Lưu ý khi so sánh với bản R2 bằng `test_real_runtime_operator_regression`, kiểm thử cố ý xác nhận R2 trả `FAIL` ở bài vận tốc biến thiên sát tường và **R3 đạt `12/12 PASS`**.

---

## Phần C: Chạy đầy đủ bộ thử nhỏ R1 → R2 → R3 (CPU hoặc CUDA GPU)

Chi tiết tiến hóa 3 bản runtime xem tại [`../src/bg_flood_runtime/CHANGELOG_R1_R2_R3.md`](../src/bg_flood_runtime/CHANGELOG_R1_R2_R3.md).

### Chạy 20 ca bộ thử cô lập R3 (`smoke`, `closed`, `channel`, `sill`, `depth`, `ablation`)

**Trên CPU (NumPy, chạy mọi máy trong ~7 phút):**
```powershell
.\benchmarks\small_r3\Run-Small-R3.ps1 -Python python -Device cpu -Suite all
```

**Trên GPU (CuPy + CUDA):**
```powershell
.\benchmarks\small_r3\Run-Small-R3.ps1 -Python python -Device cuda -Suite all
```

> **Nếu PowerShell chặn chạy `.ps1`**, gọi trực tiếp bằng Python:
> ```powershell
> python -X utf8 benchmarks/small_r3/run_benchmarks.py prepare --out benchmarks/small_r3/results/manual_run
> python -X utf8 benchmarks/small_r3/run_benchmarks.py doctor --runtime src/bg_flood_runtime/r3_gradient_fix
> python -X utf8 benchmarks/small_r3/run_benchmarks.py run --out benchmarks/small_r3/results/manual_run --runtime src/bg_flood_runtime/r3_gradient_fix --suite smoke --device cpu
> ```

Kết quả đối chứng chuẩn chạy trên NVIDIA RTX A4000 (`20/20 PASS`, độ trôi thể tích `closed` $\le 5{,}04 \times 10^{-16}$) được lưu tại [`../benchmarks/small_r3/CUDA_EXECUTION_REPORT_20261119.md`](../benchmarks/small_r3/CUDA_EXECUTION_REPORT_20261119.md).

---

## Phần D: Chạy cặp mô phỏng đối chứng toàn tỉnh Phú Yên (`BASE` vs `CENTRAL`)

1. Chuẩn bị đầy đủ DEM, Manning, thấm `IL/CL` theo [`02_TAI_VA_CHUAN_HOA_DU_LIEU_MO.md`](02_TAI_VA_CHUAN_HOA_DU_LIEU_MO.md) và [`../configs/DATA_INVENTORY.md`](../configs/DATA_INVENTORY.md).
2. Kiểm tra cấu hình [`../configs/BG_param_PhuYen_30m_BASE.txt`](../configs/BG_param_PhuYen_30m_BASE.txt) và [`../configs/BG_param_PhuYen_30m_CENTRAL.txt`](../configs/BG_param_PhuYen_30m_CENTRAL.txt) (giữ cố định **100%** biên mưa, 4 đường lưu lượng, nhám, thấm và tham số bộ giải; chỉ thay duy nhất tệp `bathy`).
3. Chạy trên GPU (`≥ 16 GB VRAM`) bằng runtime R1:
   ```powershell
   python -X utf8 src/bg_flood_runtime/r1_production/python/run_bgflood.py configs/BG_param_PhuYen_30m_BASE.txt
   python -X utf8 src/bg_flood_runtime/r1_production/python/run_bgflood.py configs/BG_param_PhuYen_30m_CENTRAL.txt
   ```
4. Đầu ra gồm 2 tệp NetCDF `120 h` (`41` khung thời gian mỗi `3 h`; phân tích chính 35 khung `3–105 h`).
