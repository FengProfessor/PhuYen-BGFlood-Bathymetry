# 03. Thuật toán đào lòng sông trên DEM (Method 1 – Mặt cắt cos² & 3 ràng buộc)

Hướng dẫn này giải thích từng bước lý thuyết, công thức và cách chạy mã nguồn [`../src/bathymetry/v49_method1_dhg_clamped.py`](../src/bathymetry/v49_method1_dhg_clamped.py) để tạo DEM đã hiệu chỉnh lòng dẫn (`CENTRAL`).

---

## 1. Vì sao phải hiệu chỉnh lòng sông trên Copernicus DEM?

Copernicus DEM GLO-30 là mô hình bề mặt (DSM) thu bằng radar băng tần X: sóng radar **không xuyên qua mặt nước**, nên cao độ lòng sông trên DEM bị làm phẳng ở mực nước lúc vệ tinh bay qua. Kết quả là tiết diện thoát lũ bị nông giả tạo, làm nước tràn bờ sớm ra hai bên bãi ngay cả khi lưu lượng chưa vượt mức đầy bờ.

---

## 2. Quy trình 3 bước của Phương pháp 1 (Method 1)

### Bước 1: Lọc 41 đoạn sông lớn (Phạm vi B1, tổng chiều dài `102,82 km`)
- Từ mạng sông `HydroRIVERS` cắt theo khung `63 × 63 km`, lọc các đoạn sông chính có bề rộng $W \ge 60\text{ m}$ (gồm `32` đoạn sông Ba, `6` đoạn sông Bàn Thạch, `3` đoạn sông Kỳ Lộ – Ngân Sơn; danh sách đầy đủ tại [`../configs/V49_Method1_Reach_Table.csv`](../configs/V49_Method1_Reach_Table.csv)).
- Tách riêng đoạn qua **Đập Đồng Cam** thành thượng lưu (`_U`) và hạ lưu (`_D`) để không làm thủng thân đập.

### Bước 2: Ước lượng độ sâu tim sông $d$ bằng DHG & Manning nghịch đảo
- **Đoạn thượng nguồn phi thủy triều có độ dốc $S > 0$ (và nghiệm hợp lệ $d \ge 0{,}10\text{ m}$):** giải ngược phương trình Manning hình chữ nhật với $n = 0{,}035$:
  $$Q = \frac{1}{n} (Wd) \left(\frac{Wd}{W + 2d}\right)^{2/3} \sqrt{S}$$
- **Đoạn hạ du chịu ảnh hưởng thủy triều ($S \approx 0$) hoặc có nghiệm Manning $< 0{,}10\text{ m}$:** dùng quy luật lũy thừa biến thể HydroMT theo lưu lượng trung bình nhiều năm $Q_{\text{mean}}$ (`DIS_AV_CMS`):
  $$d = 0{,}27 \cdot Q_{\text{mean}}^{0{,}30}$$
  *(Chủ động bỏ sàn tối thiểu `1,0 m` của cấu hình HydroMT mặc định để giữ ước lượng cận dưới an toàn trên các nhánh phụ).*

### Bước 3: Đào mặt cắt lòng máng $\cos^2$ và áp 3 chốt chặn an toàn
Với khoảng cách ngang $s$ tính từ tim sông ($0 \le s \le W/2$), mức hạ độ cao tại ô lưới là:
$$\delta z(s) = d \cdot \cos^2\!\left(\frac{\pi}{2}\min\!\left(\frac{s}{W/2},\, 1\right)\right)$$

Tại những ô thuộc vùng giao/hợp lưu của nhiều đoạn sông, áp dụng phép ghép cực đại **`max blend`** ($\delta z = \max_k \delta z_k$), tuyệt đối **không cộng dồn** độ sâu các đoạn. Sau đó áp **3 điều kiện an toàn**:

1. **Không nâng địa hình:** Chỉ hạ hoặc giữ nguyên ($z_{\text{new}} \le z_{\text{DEM}}$).
2. **Bảo vệ công trình thủy lợi & loại trừ kênh nhân tạo:** Khóa cứng $\delta z = 0$ tại `187` ô quanh **Đập Đồng Cam** (`row 1272..1288`, `col 1212..1222`) và loại trừ `55,21 km` kênh tưới Bắc/Nam.
3. **Khóa sàn đáy cứng (`z_floor = -3,50 m`):**
   $$z_{\text{new}}(i, j) = \max\big(z_{\text{DEM}}(i, j) - \delta z(i, j),\; -3{,}50\text{ m}\big)$$
   Giữ khoảng đệm `0,50 m` phía trên ngưỡng `minmask = -4,00 m` của `BG_Flood` để tránh xóa nhầm ô cửa biển.

---

## 3. Cách chạy kiểm thử và thực thi mã nguồn

### Chạy kiểm thử đơn vị (không cần dữ liệu tỉnh nặng — chạy trong 2 giây)
```bash
python -X utf8 -m pytest tests/test_method1_bathymetry.py -v
```
Bộ test này xác minh trực tiếp trên lưới tổng hợp: tính đối xứng $\cos^2$, giữ nguyên vùng bảo vệ, không nâng DEM, khóa sàn `-3,50 m`, `max blend` tại nút hợp lưu và giới hạn công thức DHG/Manning.

### Chạy tạo DEM đào toàn miền Phú Yên *(khi đã chuẩn bị đủ dữ liệu trong `PHUYEN_DATA_DIR`)*
```powershell
$env:PHUYEN_DATA_DIR = "D:\DuLieuPhuYen"
python -X utf8 src/bathymetry/v49_method1_dhg_clamped.py
```

### Kết quả kiểm toán đã ghi nhận trên miền Phú Yên
- **41 đoạn sông Phạm vi B1 (`102,82 km`):** đào `10,17 triệu m³` (`17.207` ô).
- **Ghép 66 ô cầu cống / nút thắt V48:** thêm `0,031 triệu m³`.
- **Tổng thể tích hạ đáy kịch bản `CENTRAL`:** **`10,20 triệu m³`** (`17.373` ô được hạ, giữ nguyên `187/187` ô Đập Đồng Cam, `0` ô vi phạm `minmask = -4,00 m`).
