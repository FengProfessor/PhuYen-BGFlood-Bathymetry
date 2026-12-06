# Mô-đun Kiểm chứng (`src/validation/`)

- [`evaluate_sar_t102h.py`](evaluate_sar_t102h.py): Đối sánh diện ngập mô phỏng `BASE` và `CENTRAL` tại `t = 102 h` với ảnh Sentinel-1A SAR (phân ngưỡng Otsu, lọc nước thường trực và giới hạn vùng bãi bồi `HAND ≤ 15 m`), xuất `TP / FP / FN / TN / CSI / Precision / Recall / F1`.
- [`extract_ground_truth_metrics.py`](extract_ground_truth_metrics.py): Trích xuất các chỉ số đối chứng theo huyện (Lê Đức Hạnh, 2022) và 20 điểm vết lũ thực địa (Lương Hữu Dũng, 2024).
- [`audit_forcing_and_sources.py`](audit_forcing_and_sources.py): Kiểm tra tổng thể tích nước từ 4 hộp xả lũ, diện tích ngập lúc `15 h` và tính khả dụng của các nguồn tài liệu mở.

Cấu hình thư mục dữ liệu bằng biến môi trường `PHUYEN_DATA_DIR` (mặc định `<repo-root>/data/`). Xem hướng dẫn tại [`guides/05_KIEM_CHUNG_SAR_HAND_HWM.md`](../../guides/05_KIEM_CHUNG_SAR_HAND_HWM.md).
