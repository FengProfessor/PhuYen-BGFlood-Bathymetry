# 05. Kiểm chứng kết quả mô phỏng với Sentinel-1A SAR, HAND ≤ 15 m và số liệu thực địa

Hướng dẫn này trình bày quy trình đối sánh đa nguồn sau khi chạy xong NetCDF toàn tỉnh, cách chạy các script kiểm chứng trong [`../src/validation/`](../src/validation/) và nguyên tắc diễn giải kết quả trung thực về mặt khoa học.

---

## 1. Kiến trúc kiểm chứng 2 luồng độc lập

![Kiểm chứng Sentinel-1A SAR và lọc HAND](../docs/figures/fig07_sar_hand_validation.jpg)

### Luồng 1: Đối chiếu không gian với ảnh vệ tinh Sentinel-1A SAR (`t ≈ 102 h`)
- **Thời điểm vệ tinh bay qua:** `05:36 ICT` ngày `30/11/2021` (tương ứng `t = 101,61 h`, đối chiếu với khung xuất `102 h` của mô phỏng).
- **Ngưỡng phân loại ngập mô phỏng:** $h > 0{,}30\text{ m}$ (loại bỏ lớp nước thường trực theo mặt nạ `water_density_30m.tif`).
- **Tách ảnh SAR:** Hiệu chỉnh địa hình RTC + lọc đốm Lee + phân ngưỡng tự động Otsu.
- **Hai cấp độ vùng đánh giá:**
  1. **Toàn dải quét gốc (`2.563,43 km²`):** tính trực tiếp 4 chỉ số $\mathrm{TP}, \mathrm{FP}, \mathrm{FN}, \mathrm{TN} \rightarrow \mathrm{CSI}, F_1, \mathrm{Precision}, \mathrm{Recall}$.
  2. **Lọc bóng sườn núi bằng chỉ số bãi bồi `HAND ≤ 15 m`:** loại trừ `105,54 km²` nhiễu radar tối màu trên sườn núi dốc có cao độ chênh lớn hơn dòng chảy gần nhất trên `15 m`, giúp đánh giá thực chất hơn trong đới bãi bồi nguy cơ ngập.

### Luồng 2: Đối chiếu với số liệu thực địa sưu tầm năm 2021
1. **Diện tích ngập theo 4 địa phương đồng bằng Tuy Hòa** (Lê Đức Hạnh và cs, 2022): so sánh tổng diện tích ngập tại `TP. Tuy Hòa`, `TX. Đông Hòa`, `Huyện Phú Hòa`, `Huyện Tây Hòa` (`tổng quan trắc = 310,22 km²`).
2. **Cao độ mực nước tại 20 bản ghi vết lũ** (`17` tọa độ duy nhất dọc bờ Nam sông Ba, Lương Hữu Dũng và cs, 2024): đánh giá `Bias`, `MAE`, `RMSE` và tương quan xu thế `Pearson R` (lưu ý tách riêng 19 điểm đồng bằng khỏi 1 điểm cồn cát ven biển để minh bạch sai số cục bộ).

---

## 2. Cách chạy các script kiểm chứng

Sau khi đặt dữ liệu theo [`../configs/DATA_INVENTORY.md`](../configs/DATA_INVENTORY.md):

```powershell
$env:PHUYEN_DATA_DIR = "D:\DuLieuPhuYen"

# 1. Đánh giá ma trận sai số SAR tại t = 102h (xuất PNG + JSON)
python -X utf8 src/validation/evaluate_sar_t102h.py

# 2. Trích xuất chỉ số đối chiếu 4 huyện & 20 vết lũ thực địa
python -X utf8 src/validation/extract_ground_truth_metrics.py

# 3. Kiểm toán thể tích 4 hộp xả lũ & diện tích ngập lúc 15h
python -X utf8 src/validation/audit_forcing_and_sources.py
```

---

## 3. Tóm tắt số liệu chuẩn chốt ngày 06/12/2026 & Cách diễn giải trung thực

| Chỉ tiêu tại `t = 102 h` | Kịch bản `BASE` | Kịch bản `CENTRAL` | Tham chiếu / Ý nghĩa |
| :--- | :---: | :---: | :--- |
| **Diện ngập đất liền ($h > 0{,}3\text{ m}$)** | `537,44 km²` | `532,45 km²` | `CENTRAL` giảm tràn bãi `4,99 km²` nhờ tăng tải lòng dẫn |
| **Lưu lượng đơn vị TB lòng sông** | `6,175 m²/s` | `6,735 m²/s` | Tăng `+9,07%`, hạ mực nước sông trung bình `0,106 m` |
| **CSI SAR (Otsu gốc toàn dải quét)** | `38,55%` | `38,27%` | Sát nhau (chênh `-0,28 đpt`), không thổi phồng thành "vượt trội" |
| **CSI SAR (Toàn dải sau lọc `HAND ≤ 15 m`)** | `42,93%` | `42,63%` | Tăng `+4,38 đpt` nhờ loại `105,54 km²` bóng sườn núi giả |
| **CSI SAR (Trong đới `HAND ≤ 15 m`)** | `47,79%` | `47,48%` | Precision đạt `62,85%` (`BASE`) và `62,91%` (`CENTRAL`) |
| **Tổng ngập 4 huyện (so `310,22 km²`)** | `275,58 km²` | `270,93 km²` | Giữ đúng thứ tự ngập giữa 4 địa phương trên nhánh lũ lên |
| **19 vết lũ đồng bằng (`R` / `RMSE`)** | `R = 0,984` (`2,62 m`) | `R = 0,984` (`2,63 m`) | Phản ánh xu thế dốc mặt nước trước thời điểm đỉnh xả `9.400 m³/s` |

### Quy tắc trung thực khi viết báo cáo từ bảng này
1. **Không biến kết quả sát nhau thành lời quảng bá:** Trên thực địa Phú Yên tại `102 h` (lũ đang lên, chưa hiệu chỉnh tham số nhám/thấm theo thực đo), `BASE` và `CENTRAL` có chỉ số `CSI` gần tương đương (`38,55%` vs `38,27%`), còn `CENTRAL` giảm được `2,13 km²` báo ngập giả (`FP`) ở vùng bãi và tăng `Precision` lên `62,91%`.
2. **Tách rõ miền giả lập và thực địa:** Kết quả giảm `54,33%` RMSE độ sâu của mặt cắt $\cos^2$ thuộc thực nghiệm kiểm soát trên **kênh mẫu** (`Small_Benchmarks_R3`), không gán con số này thành "tăng 54% độ chính xác thực địa Phú Yên".
3. **Nêu thẳng 4 nguồn bất định:** (i) chưa có bình đồ đo sâu thực địa; (ii) mốc `102 h` nằm trước đỉnh xả chiều `30/11/2021` (gây Bias `-2,52 m` so với vết lũ đỉnh); (iii) C-band SAR bị ảnh hưởng tán xạ góc đôi trong đô thị/cây trồng; (iv) chưa mô hình hóa triều biến thiên và hệ thống cống qua QL1A.
