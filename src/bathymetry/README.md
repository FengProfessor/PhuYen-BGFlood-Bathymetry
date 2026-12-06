# Phương pháp 1 (Method 1): Hiệu chỉnh địa hình đáy sông trên DEM vệ tinh

Tệp chính: [`v49_method1_dhg_clamped.py`](v49_method1_dhg_clamped.py)

## Tóm tắt thuật toán

1. **Ước lượng độ sâu lòng dẫn từ dữ liệu mở (DHG – Downstream Hydraulic Geometry + Manning nghịch đảo):**
   - Với các đoạn sông thượng nguồn có độ dốc mặt nước ổn định ($S > 0$), kết hợp nghịch đảo công thức Manning chữ nhật ($n = 0{,}035$) và hai quy luật lũy thừa tự hiệu chuẩn từ `Scope A` (21 đoạn): $h = a W^b$ và $h = \alpha A_{\text{drain}}^\beta$.
   - Với các đoạn hạ du chịu ảnh hưởng thủy triều ($S \approx 0$), chuyển mượt sang quy luật lũy thừa theo lưu lượng trung bình ($Q_{\text{mean}}$).
2. **Đào mặt cắt lòng máng dạng $\cos^2$ trên lưới 30 m:**
   - Độ hạ cao độ tại khoảng cách ngang $d$ so với tim sông (nửa bề rộng $W/2$): $\delta z(d) = d_{\max} \cos^2\!\left(\frac{\pi d}{W}\right)$ khi $|d| \le W/2$.
   - Tại vùng giao/hợp lưu nhiều đoạn sông: lấy **giá trị hạ lớn nhất (`max blend`)**, không cộng dồn tuyến tính.
3. **Ba ràng buộc an toàn bắt buộc:**
   - **Không nâng địa hình:** Chỉ hạ hoặc giữ nguyên ($z_{\text{new}} \le z_{\text{DEM}}$).
   - **Bảo vệ công trình thủy lợi:** Khóa cứng $\delta z = 0$ tại `187` ô khu vực Đập Đồng Cam và loại trừ 2 tuyến kênh tưới nhân tạo (`55,21 km`).
   - **Khóa sàn đáy cứng (`z_floor = -3,50 m`):** $z_{\text{new}} = \max(z_{\text{DEM}} - \delta z, -3{,}50\text{ m})$, giữ khoảng đệm an toàn `0,50 m` phía trên ngưỡng `minmask = -4,00 m` của `BG_Flood`.

## Kiểm thử nhanh trên CPU (không cần dữ liệu tỉnh nặng)
```bash
python -m pytest tests/test_method1_bathymetry.py -v
```
Hướng dẫn chạy chi tiết trên dữ liệu Phú Yên xem tại [`guides/03_DAO_LONG_SONG_DEM_METHOD1.md`](../../guides/03_DAO_LONG_SONG_DEM_METHOD1.md).
