# 02. Tải và chuẩn hóa 100% bộ dữ liệu mở về lưới 30 m (`EPSG:32649`)

Đồ án sử dụng **hoàn toàn dữ liệu mở công khai** để bất kỳ nhà nghiên cứu nào cũng có thể kiểm chứng và tái lập độc lập. Toàn bộ dữ liệu đầu vào phải được quy về **một hệ quy chiếu và một khung lưới duy nhất**.

---

## 1. Quy chuẩn khung lưới bắt buộc (Grid Contract)

Mọi tệp GeoTIFF (`.tif`) và ASCII Grid (`.asc`) đầu vào của mô hình Phú Yên phải khớp chính xác thông số sau:

| Tham số | Giá trị chuẩn | Ghi chú |
| :--- | :--- | :--- |
| **Hệ tọa độ phẳng (CRS)** | `EPSG:32649` (WGS 84 / UTM Zone 49N) | Khớp toàn bộ miền hạ lưu sông Ba – Phú Yên |
| **Giới hạn tọa độ (Bounds)** | `X: 270.000 → 333.000 m`; `Y: 1.415.000 → 1.478.000 m` | Hình vuông `63 km × 63 km = 3.969 km²` |
| **Kích thước ô lưới (`dx, dy`)** | `30,0 m × 30,0 m` (`900 m²/ô`) | `ncols = 2.100`, `nrows = 2.100` (`4.410.000` ô) |
| **Tâm ô trên cùng bên trái** | `(270.015,0 ; 1.477.985,0)` | Đồng bộ chuẩn pixel-center giữa `rasterio` và `BG_Flood` |
| **Chính sách NoData / Mặt nạ** | `mask = 9999.0`, `minmask = -4.0` | Không cắt hẹp hay xóa các ô đất âm hợp lệ tới `-3,0 m` |

---

## 2. Nguồn tải từng nhóm dữ liệu mở

| STT | Lớp dữ liệu | Nguồn gốc chính thức | Độ phân giải gốc | Vai trò trong đồ án |
| :---: | :--- | :--- | :---: | :--- |
| **1** | **Địa hình nền DEM** | [Copernicus DEM GLO-30](https://copernicus-dem-30m.s3.amazonaws.com/readme.html) (AWS Open Data / ESA) | `~30 m` (1 arcsec) | Địa hình nền `BASE` (`PhuYen_DEM_30m_V48_BASE_COPERNICUS.tif`) |
| **2** | **Mạng lưới sông & Lưu lượng** | [HydroRIVERS](https://www.hydrosheds.org/products/hydrorivers) (`DIS_AV_CMS`, `UPLAND_SKM`) | Vector | Chọn 41 đoạn sông phạm vi `B1` (`W ≥ 60 m`) và ước lượng độ sâu `Q_mean` |
| **3** | **Lớp phủ bề mặt** | [ESA WorldCover 2021 v200](https://zenodo.org/records/7254221) | `10 m` | Chuyển đổi sang hệ số nhám Manning `n`, thấm `IL/CL` và mặt nước thường trực `WF` |
| **4** | **Chỉ số địa hình bãi bồi** | [Global 30m HAND](https://gee-community-catalog.org/projects/hand/) (Donchyts et al., 2016) | `30 m` | Lọc bóng núi SAR tại vùng `HAND ≤ 15 m` và phân tích địa hình |
| **5** | **Mưa giờ tái phân tích** | [ECMWF ERA5 Hourly](https://developers.google.com/earth-engine/datasets/catalog/ECMWF_ERA5_HOURLY) | `~0,25°` (`16` nút lưới) | Chuỗi mưa giờ `26–30/11/2021` hiệu chỉnh hệ số `×2,0` (đã có sẵn tại [`../configs/rainfall/rain_v34_era5_x2.txt`](../configs/rainfall/rain_v34_era5_x2.txt)) |
| **6** | **Lưu lượng 4 hộp nguồn sông** | Tổng hợp báo cáo đợt lũ 26–30/11/2021 (BCĐQG PCTT, 2022; QĐ 878/QĐ-TTg; Nguyễn Bách Tùng và cs, 2021) | Theo giờ | Đã chuẩn hóa sẵn 4 tệp `.txt` tại [`../configs/hydrographs/`](../configs/hydrographs/) |
| **7** | **Ảnh kiểm chứng ngập** | [Copernicus Sentinel-1A SAR IW](https://sentiwiki.copernicus.eu/web/s1-mission) (`05:36 ICT 30/11/2021`, tương ứng `t ≈ 101,61 h`) | `10 m` | Tiền xử lý RTC + lọc speckle Lee + phân ngưỡng Otsu thành bản đồ ngập tham chiếu |

---

## 3. Quy trình 5 bước chuẩn hóa về lưới chuẩn `2.100 × 2.100`

### Bước 3.1: Ghép mảnh và tái chiếu DEM về `EPSG:32649`
Dùng `rasterio` hoặc `gdalwarp` để ghép 2 mảnh Copernicus GLO-30 phủ vùng Phú Yên, chiếu về `EPSG:32649` bằng nội suy song tuyến tính (`bilinear`) và cắt chính xác khung `2.100 × 2.100`:

```bash
gdalwarp -t_srs EPSG:32649 -te 270000 1415000 333000 1478000 -tr 30 30 -r bilinear -dstnodata -9999 -co COMPRESS=DEFLATE copernicus_merged.tif data/gis/PhuYen_DEM_30m_V48_BASE_COPERNICUS.tif
```

> **Kiểm tra nhanh bằng Python:**
> ```python
> import rasterio
> with rasterio.open("data/gis/PhuYen_DEM_30m_V48_BASE_COPERNICUS.tif") as src:
>     assert src.shape == (2100, 2100)
>     assert str(src.crs) == "EPSG:32649"
>     assert tuple(src.bounds) == (270000.0, 1415000.0, 333000.0, 1478000.0)
> ```

### Bước 3.2: Quy đổi lớp phủ ESA WorldCover 10 m sang nhám Manning `n` và thấm `IL/CL`
- Tổng hợp đa số (`mode`) và tỷ lệ thành phần (`water_fraction`, `built_fraction`, `crop_fraction`) từ lưới `10 m` lên `30 m`.
- Áp bảng quy đổi lớp phủ → Manning `n` (có hệ số hiệu chỉnh vùng đồng bằng theo Nguyễn Thị Minh Tâm và cs, 2023) và tham số thấm (`IL` từ `0–20 mm`, `CL` từ `0–4,5 mm/h`):
  - Mặt nước (`80`): `n = 0,033` (lòng kênh) – `0,035`; `IL = 0`, `CL = 0`.
  - Đất trồng trọt (`40`): `IL = 10 mm`, `CL = 2,0 mm/h`.
  - Cây bụi / rừng (`20`, `10`): `IL = 20 mm`, `CL = 4,5 mm/h`.
  - Đô thị / xây dựng (`50`): `IL = 2 mm`, `CL = 0,5 mm/h`.

### Bước 3.3: Xuất định dạng ASCII Grid (`.asc`) cho `BG_Flood`
`BG_Flood` đọc các lớp địa hình, nhám và thấm dưới dạng ESRI ASCII Grid (`.asc`) chuẩn header:
```text
ncols         2100
nrows         2100
xllcorner     270000.000000
yllcorner     1415000.000000
cellsize      30.000000
NODATA_value  -9999
```
Lưu ý: khi chuyển GeoTIFF sang `.asc`, kiểm tra hướng hàng (`row 0` ở phía Bắc `Y = 1.478.000`) và tránh làm tròn mất giá trị âm dưới `0 m` ở cửa biển Đà Diễn – Đà Nông.

### Bước 3.4: Sắp xếp dữ liệu vào thư mục `data/`
Xem sơ đồ thư mục chuẩn tại [`../configs/DATA_INVENTORY.md`](../configs/DATA_INVENTORY.md). Nếu bạn lưu dữ liệu ở ổ đĩa khác, chỉ cần khai báo biến môi trường:
```powershell
$env:PHUYEN_DATA_DIR = "D:\DuLieuPhuYen"
```

---

## 4. Điểm hay sai cần tránh khi chuẩn hóa dữ liệu
1. **Nhầm mốc thời gian `t = 0 h` của mưa/lưu lượng với giờ chụp ảnh SAR:** Ảnh Sentinel-1A chụp lúc `05:36 ICT` (`22:36 UTC` trước đó / `05:36 UTC+7`) ngày `30/11/2021`, tương ứng mốc `~101,61 h` (khung `102 h`, chỉ số frame `33` trong chuỗi `3–105 h` bước `3 h`).
2. **Cắt nhầm DEM chỉ còn 5 huyện hạ lưu:** Tuyệt đối giữ đủ khung `63 × 63 km` để 4 hộp xả lũ thượng nguồn (`Sơn Hòa`, `Sông Hinh`, `Đồng Xuân`) nằm trọn trên địa hình thực.
3. **Nén `.tif` bằng LZW/DEFLATE thay cho `.asc` khi lưu trữ lâu dài:** Tệp nhám `.asc` nặng `~98 MB`, trong khi GeoTIFF nén `DEFLATE` chỉ `~1,5 MB` nhưng chứa cùng dữ liệu.
