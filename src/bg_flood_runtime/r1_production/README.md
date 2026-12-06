# Runtime R1 (`r1_production`) — Bản đóng băng chạy cặp mô phỏng toàn tỉnh Phú Yên

Phiên bản đóng băng dùng để chạy cặp thực nghiệm đối chứng toàn miền Phú Yên (`2.100 × 2.100` ô, `30 m`, `120 h`, kịch bản `BASE` vs `CENTRAL`) với các bản vá chuẩn hóa đơn vị mưa và lưới DEM/NetCDF.

- Cấu hình đầu vào toàn miền xem tại [`../../../configs/BG_param_PhuYen_30m_BASE.txt`](../../../configs/BG_param_PhuYen_30m_BASE.txt) và [`../../../configs/BG_param_PhuYen_30m_CENTRAL.txt`](../../../configs/BG_param_PhuYen_30m_CENTRAL.txt).
- Đối chiếu tiến hóa và giới hạn kỹ thuật giữa R1, R2 và R3 xem tại [`../CHANGELOG_R1_R2_R3.md`](../CHANGELOG_R1_R2_R3.md).
- Lưu ý: Mã nguồn trong `python/` được giữ nguyên từng byte để bảo toàn tính tái lập; không chạy sửa biên/halo trực tiếp lên R1 (các bản vá biên cô lập nằm ở `r2_boundary_fix/` và `r3_gradient_fix/`).
