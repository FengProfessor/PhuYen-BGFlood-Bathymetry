# Lịch sử tiến hóa Runtime `BG_Flood` Python/CuPy (R1 → R2 → R3)

Kho lưu trữ giữ nguyên 3 phiên bản đóng băng (bảo toàn từng byte mã nguồn `python/` để khớp mã băm SHA-256 trong các báo cáo đối chứng):

| Phiên bản | Thư mục | Mục đích & Phạm vi | Lỗi đã phát hiện & cách sửa | Chứng cứ định lượng |
| :--- | :--- | :--- | :--- | :--- |
| **R1** *(Production)* | [`r1_production/`](r1_production/) | Bản chạy cặp đối chứng toàn miền Phú Yên (`BASE` vs `CENTRAL`, 120 h, `2100×2100`, 30 m) | Bản đóng băng 04/10/2026 dùng cho mô phỏng tỉnh. Khi chạy bộ thử nhỏ `smoke`, ca hồ tĩnh `lake` bộc lộ lỗi tràn halo thông lượng ở cạnh biên ngoài (`−2.758,77 m³`). | `4/5` ca `smoke` PASS; `lake` FAIL (giữ nguyên làm đối chứng gốc, không sửa đè dữ liệu tỉnh). |
| **R2** *(Boundary Fix)* | [`r2_boundary_fix/`](r2_boundary_fix/) | Sửa xử lý biên tường kín & trao đổi halo thông lượng | (1) `block_index.py`, `halo.py`, `flow_gpu.py`: chỉ trao đổi `flux_halo_*` giữa block nội bộ; (2) `flow_gpu.py`: gọi `update_bnd` sau `fill_halo_all` ở Predictor; (3) `boundary.py`: đảo dấu vận tốc pháp tuyến `un_new = -un_in` ở tường `type=0`. | `15/15` ca `Small_Benchmarks` PASS trên CUDA RTX A4000; hồ tĩnh `lake` đạt sai lệch mực nước `0,0 m`, vận tốc dư `4,18×10⁻¹⁵ m/s`. |
| **R3** *(Gradient Fix)* | [`r3_gradient_fix/`](r3_gradient_fix/) | Cô lập cho bộ thử nhỏ lưới đều (`wall=0`, `outflow=2`), sửa gradient halo tại tường | Sửa duy nhất `flow_gpu.py` (`fill_gradient_halo_vec`): điền gradient `h, zs, u, v` giữa các block nội bộ và áp parity chẵn/lẻ đúng tại tường ở cả Predictor và Corrector, giữ thành phần động lượng áp suất. | `20/20` ca `Small_Benchmarks_R3` PASS trên CUDA RTX A4000; ca nước chuyển động kín `closed_one` & `closed_multi` trôi thể tích `≤ 5,04×10⁻¹⁶`. |

## Lưu ý khoa học quan trọng
- **R3 là runtime cô lập cho bài thử nhỏ** (từ chối biên `type=1` và lưới không đều), **không** tự động thay thế runtime R1 của toàn tỉnh Phú Yên nếu chưa chạy lại cặp mô phỏng tỉnh có đối chứng.
- Mọi kết quả toàn tỉnh Phú Yên (`BASE` và `CENTRAL`) trình bày trong đồ án được ghi rõ thực hiện trên **R1**, còn các bài đối chứng DEM kênh mẫu & ablation được thực hiện trên **R2/R3**.
- Xem hướng dẫn chạy lại trên CPU hoặc GPU tại [`guides/04_CHAY_BG_FLOOD_VA_BENCHMARK.md`](../../guides/04_CHAY_BG_FLOOD_VA_BENCHMARK.md).
