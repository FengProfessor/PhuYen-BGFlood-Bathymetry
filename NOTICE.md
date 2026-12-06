# Thông báo ghi công nguồn mở & dữ liệu (Attribution & Notice)

Kho lưu trữ này được phát hành theo giấy phép **GNU General Public License v3.0 (GPL-3.0)** (xem tệp [`LICENSE`](LICENSE)) để tương thích hoàn toàn với phần mềm nền tảng **BG_Flood**.

## 1. Phần mềm & mô-đun mã nguồn mở nền tảng

1. **BG_Flood (Block-Adaptive GPU Hydrodynamic Flood Model)**
   - **Tác giả gốc:** Cyprien Bosserelle, Emily M. Lane, Alice Harang (NIWA – National Institute of Water and Atmospheric Research, New Zealand).
   - **Kho nguồn gốc:** https://github.com/CyprienBosserelle/BG_Flood
   - **Giấy phép gốc:** GNU General Public License v3.0 (GPL-3.0).
   - **Phần trong kho này:** Các bản triển khai chuyển thể Python/CuPy (`src/bg_flood_runtime/r1_production/`, `r2_boundary_fix/`, `r3_gradient_fix/`) kế thừa cấu trúc lưới khối `16 × 16`, bộ giải Kurganov–Petrova và cơ chế đọc tệp tham số của BG_Flood, kèm các bản vá xử lý biên/halo dùng trong kiểm chứng đồ án.

2. **HydroMT – River Bathymetry Module (`hydromt/model/processes/rivers.py`)**
   - **Tác giả gốc:** Deltares Open-Source Software Team.
   - **Kho nguồn gốc:** https://github.com/Deltares/hydromt
   - **Vai trò trong đồ án:** Nguồn tham khảo phương pháp luận ước lượng hình học thủy lực hạ lưu (DHG) và công thức Manning kết hợp trong quy trình hiệu chỉnh lòng dẫn DEM (`src/bathymetry/v49_method1_dhg_clamped.py`).

## 2. Bộ dữ liệu địa không gian & khí tượng thủy văn mở

Đồ án sử dụng hoàn toàn dữ liệu mở công khai (không tải lên lại nguyên bản dữ liệu nặng của bên thứ ba; người dùng tự tải từ nguồn chính thức theo hướng dẫn tại [`guides/02_TAI_VA_CHUAN_HOA_DU_LIEU_MO.md`](guides/02_TAI_VA_CHUAN_HOA_DU_LIEU_MO.md)):

- **Copernicus DEM GLO-30 (30 m):** European Space Agency (ESA) / Sinergise Open Data Registry.
- **ESA WorldCover 10 m (2021 v200):** Zanaga et al. (2022), DOI: `10.5281/zenodo.7254221`.
- **Sentinel-1A SAR (GRD / RTC):** Copernicus / European Space Agency.
- **ECMWF ERA5 Reanalysis:** Copernicus Climate Change Service (C3S).
- **HydroRIVERS & Global 30m HAND:** Lehner & Grill (HydroSHEDS) và Donchyts et al. (2016).
- **JRC Global Surface Water (GSW):** Pekel et al. (2016), *Nature* 540.
