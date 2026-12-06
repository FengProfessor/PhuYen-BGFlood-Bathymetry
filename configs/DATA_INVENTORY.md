# Danh mục cấu hình & dữ liệu đầu vào toàn miền Phú Yên (30 m)

Toàn bộ thí nghiệm toàn tỉnh Phú Yên sử dụng lưới đều thống nhất trên hệ tọa độ **WGS 84 / UTM Zone 49N (`EPSG:32649`)**:
- **Phạm vi:** `X = 270.000 – 333.000 m`, `Y = 1.415.000 – 1.478.000 m` (`63 × 63 km = 3.969 km²`).
- **Kích thước lưới:** `2.100 × 2.100` ô (`dx = dy = 30 m`, tổng `4.410.000` ô, chia thành `132 × 132 = 17.424` khối `16 × 16`).
- **Cửa sổ mô phỏng:** `120 h` (`432.000 s`), xuất mỗi `3 h` (`10.800 s`, đối chứng chính tại `t = 102 h` trùng thời điểm Sentinel-1A SAR quét qua lúc `05:36 UTC` ngày `30/11/2021`).

## 1. Các tệp cấu hình nhẹ có sẵn trong kho Git (`configs/`)

| Đường dẫn | Nội dung |
|---|---|
| [`BG_param_PhuYen_30m_BASE.txt`](BG_param_PhuYen_30m_BASE.txt) | Cấu hình `BG_Flood` kịch bản đối chứng nền địa hình gốc (`BASE`) |
| [`BG_param_PhuYen_30m_CENTRAL.txt`](BG_param_PhuYen_30m_CENTRAL.txt) | Cấu hình `BG_Flood` kịch bản đã đào 41 đoạn sông Method 1 (`CENTRAL`) |
| [`hydrographs/`](hydrographs/) | 4 đường quá trình lưu lượng xả lũ (`Sông Ba Hạ`, `Hồ Sông Hinh`, `Kỳ Lộ`, `Tuy An`) |
| [`rainfall/rain_v34_era5_x2.txt`](rainfall/rain_v34_era5_x2.txt) | Chuỗi mưa ERA5 hiệu chỉnh đợt lũ `26–30/11/2021` (`m/s`) |
| [`V49_Method1_Reach_Table.csv`](V49_Method1_Reach_Table.csv) | Bảng thông số hình học & độ sâu đào 41 đoạn sông Phạm vi `B1` (`W ≥ 60 m`) |

## 2. Cấu trúc thư mục dữ liệu nặng bên ngoài Git (`PHUYEN_DATA_DIR`)

Mặc định các script trong `src/` tìm dữ liệu tại `<repo-root>/data/` (hoặc biến môi trường `PHUYEN_DATA_DIR`):

```text
data/
├── gis/
│   ├── PhuYen_DEM_30m_V48_BASE_COPERNICUS.tif
│   ├── PhuYen_DEM_30m_V48_66Cuts_Plus_V49_Method1_ScopeB1_41Reaches_CENTRAL.tif
│   ├── PhuYen_manning_30m_V43.asc
│   ├── il_30m_V36.asc
│   ├── cl_30m_V36.asc
│   ├── PhuYen_HAND_30m.tif
│   ├── DakLak_PhuYen_FloodExtent_Otsu_S1RTC_20211130_05h36_V48.tif
│   └── water_density_30m.tif
├── admin/
│   └── gadm41_VNM_2.json
└── netcdf/
    ├── V48_FORMAL_BASE_R1.nc
    └── V49_Method1_ScopeB1_CENTRAL.nc
```

Xem hướng dẫn tải và chuẩn hóa từng lớp dữ liệu từ nguồn mở tại [`guides/02_TAI_VA_CHUAN_HOA_DU_LIEU_MO.md`](../guides/02_TAI_VA_CHUAN_HOA_DU_LIEU_MO.md).
