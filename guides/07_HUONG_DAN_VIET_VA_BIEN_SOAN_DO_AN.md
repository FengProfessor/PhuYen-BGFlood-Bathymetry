# 07. Cẩm nang Cầm tay chỉ việc: Viết, Trích dẫn, Dựng Word/PDF & Bảo vệ Đồ án

Đây là tài liệu hướng dẫn toàn diện cách **tổ chức cấu trúc, viết nội dung khoa học, chuẩn hóa thuật ngữ – hình ảnh, nhúng trích dẫn IEEE, tự động biên soạn file Word (`.docx`) và chuẩn bị bảo vệ** từ bộ công cụ và tệp `.md` có sẵn trong kho [`../thesis/`](../thesis/).

---

## Bước 1: Đọc toàn văn đồ án chuẩn trực tiếp trên Markdown (`thesis/markdown/`)

Toàn bộ bản đồ án tốt nghiệp hoàn chỉnh (cập nhật ngày `06/12/2026`) đã được xuất thành bộ tệp `.md` sạch sẽ tại [`../thesis/markdown/README.md`](../thesis/markdown/README.md) để bạn học cách triển khai từng chương:

| Phần | Tệp `.md` | Vai trò & Mẹo viết tốt |
| :--- | :--- | :--- |
| **Mở đầu & Tóm tắt** | [`00_Mo_dau_va_Tom_tat.md`](../thesis/markdown/00_Mo_dau_va_Tom_tat.md) | Nêu rõ bài toán thực tế, giới hạn của SAR vs mô hình 2D, 4 nhiệm vụ cụ thể và cấu trúc 3 chương. Không viết chung chung. |
| **Chương 1: Cơ sở lý thuyết** | [`01_Chuong1_Tong_quan_Co_so_ly_thuyet.md`](../thesis/markdown/01_Chuong1_Tong_quan_Co_so_ly_thuyet.md) | Chỉ đưa lý thuyết **dùng thật** trong Chương 2–3 (SAR Otsu + HAND, DEM vs DSM, SWE 2D + CFL + khối GPU `16×16`, DHG + Manning, chỉ số CSI/RMSE/R). |
| **Chương 2: Phương pháp** | [`02_Chuong2_Du_lieu_va_Phuong_phap.md`](../thesis/markdown/02_Chuong2_Du_lieu_va_Phuong_phap.md) | Sơ đồ tổng thể → chuẩn hóa GIS `EPSG:32649` → thuật toán đào mặt cắt $\cos^2$ kèm 3 chốt chặn an toàn → kiểm chứng trên kênh mẫu → cấu hình `BG_Flood`. |
| **Chương 3: Kết quả & Thảo luận** | [`03_Chuong3_Ket_qua_va_Thao_luan.md`](../thesis/markdown/03_Chuong3_Ket_qua_va_Thao_luan.md) | Đi từ dữ liệu đầu vào (`3.2`) → thiết lập & đào DEM (`3.3`) → truyền lũ 35 mốc & bản đồ 6 cấp (`3.4`) → kiểm chứng SAR/HAND/HWM & nguồn bất định (`3.5`) → GeoDatabase (`3.6`). |
| **Kết luận & TLTK** | [`04_Ket_luan_va_Tai_lieu_tham_khao.md`](../thesis/markdown/04_Ket_luan_va_Tai_lieu_tham_khao.md) | 5 kết luận gắn chặt với số liệu đo được + 4 kiến nghị cụ thể + 24 tài liệu tham khảo mở (có DOI/URL kiểm chứng). |
| **Phụ lục & Tóm tắt** | [`05_Phu_luc_A_B_C.md`](../thesis/markdown/05_Phu_luc_A_B_C.md), [`Tom_tat_DATN.md`](../thesis/markdown/Tom_tat_DATN.md) | Đưa bảng dài (41 đoạn sông, 35 mốc thời gian, thông số video) ra Phụ lục để thân bài Chương 3 gọn mạch lạc. |

---

## Bước 2: Nắm vững bộ quy chuẩn văn phong & thuật ngữ khoa học (`thesis/writing_standards/`)

Trước khi đặt bút viết bất kỳ đoạn văn nào, hãy đọc kỹ 2 tài liệu cốt lõi:
1. **[`quy_uoc_thuat_ngu_va_van_phong.md`](../thesis/writing_standards/quy_uoc_thuat_ngu_va_van_phong.md):**
   - **Phân biệt dứt khoát 5 ký hiệu hay nhầm:** $z$ (cao độ đáy/đất), $\eta$ (mực nước), $h = \eta - z$ (độ sâu nước), $\Delta z$ (âm khi hạ địa hình), $\delta z$ (mức hạ không âm).
   - **8 quy tắc viết câu chuẩn:**
     1. *Nêu đối tượng cụ thể:* "Giảm sai số 54,33%" phải ghi rõ thuộc **kênh mẫu giả lập** và so với phương án nào.
     2. *Giải thích bằng lời trước, công thức sau*, sau công thức phải giải thích mọi ký hiệu và đơn vị.
     3. *Một câu không gánh quá nhiều thao tác:* tách chuỗi nạp–cắt–chiếu–nội suy thành các bước hoặc sơ đồ.
     4. *Dùng thì khẳng định cho việc đã làm*, không viết kiểu chỉ dẫn ("cần giữ...") trong phần kết quả.
     5. *Tách kết quả khỏi suy đoán nguyên nhân.*
     6. *Không gọi mọi thay đổi là "cải thiện":* bản đồ khác đi là thay đổi; sai số giảm trên đối chứng xác định mới là cải thiện theo chỉ tiêu đó.
     7. *Không biến thiếu sót thành lời quảng bá:* thiếu đo sâu là điều kiện bài toán, không phải thành tựu tự thân.
     8. *Loại bỏ 100% tính từ cảm tính/AI cliché* ("ngoạn mục", "đanh thép", "bức tường thành", "tuyệt đối"...).
2. **[`mau_viet_lai_khoa_hoc.md`](../thesis/writing_standards/mau_viet_lai_khoa_hoc.md):**
   - Cung cấp các cặp ví dụ **Trước → Sau** cụ thể để bạn tự sửa văn phong từ kiểu "báo cáo tiến độ/quảng cáo" sang văn phong kỹ thuật khách quan, súc tích.

---

## Bước 3: Quản lý 24 tài liệu tham khảo nguồn mở & nhúng IEEE thật trong Word

Quy tắc vàng về trích dẫn trong đồ án: **chỉ trích dẫn nguồn bạn thực sự đọc được toàn văn/tài liệu chính thức và đối chiếu đúng vị trí trang/dòng.**

1. Xem bảng đối chứng đầy đủ tại [`../thesis/writing_standards/bang_doi_chung_24_nguon_mo.md`](../thesis/writing_standards/bang_doi_chung_24_nguon_mo.md) (ghi rõ từng nguồn `[1]..[24]`, DOI/URL và trích xuất đúng trang/mục sử dụng).
2. Khi viết bằng Python trong [`../thesis/builder/`](../thesis/builder/), dữ liệu nguồn nằm tại [`../thesis/builder/sources_open_access.py`](../thesis/builder/sources_open_access.py) và [`sources_open_access_sv.py`](../thesis/builder/sources_open_access_sv.py).
3. Pipeline tự động sinh XML `customXml/item1.xml` + các trường `<w:citation>` trong văn bản, giúp Word tự đánh số `[1]..[24]` và dựng bảng `Tài liệu tham khảo` không bao giờ bị lệch số khi thêm/bớt tài liệu!

---

## Bước 4: Chuẩn hóa Hình ảnh & Biểu đồ khoa học

Mọi bản đồ QGIS và biểu đồ Matplotlib phải vượt qua **bảng kiểm duyệt 10 tiêu chí** trong [`../thesis/writing_standards/quy_chuan_ban_do_va_bieu_do.md`](../thesis/writing_standards/quy_chuan_ban_do_va_bieu_do.md):
- Độ phân giải `≥ 500 dpi` cho bản đồ in/xuất nộp; chỉ dùng 1 họ font thống nhất (`Arial` hoặc `Times New Roman`).
- Chú giải góc vuông viền đen mảnh (`fancybox=False`), đơn vị SI chuẩn (`× 10⁶ m³`, tuyệt đối không viết `Mm³`), biến toán học in nghiêng (*h*, *q*, *n*, *W*, Δ*z*).
- Không đóng hộp callout bo tròn hay dán mũi tên cam kiểu PowerPoint lên bản đồ.

---

## Bước 5: Quy trình biên soạn *Docs-as-Code* — Sửa code Python → Xuất Word `.docx` → Kiểm định tự động

Thay vì chỉnh sửa thủ công dễ làm lệch số thứ tự Hình/Bảng/Công thức trên file Word 80 trang, đồ án dùng quy trình **Docs-as-Code** tại [`../thesis/builder/`](../thesis/builder/):

```text
[chap1.py, chap2.py, chap3.py, sources_open_access.py]
                         │
                         ▼  (python build_do_an.py --mode phuc)
[stage_phuc_build.docx + build_manifest_phuc.json]
                         │
                         ▼  (python verify_thesis.py --docx ...)
       [Kiểm định XML, 24 nguồn, 10 OMML, 24 Hình, 20 Bảng]
                         │
                         ▼  (Mở Word → Ctrl+A, F9 → finalize_bib.py → Xuất PDF)
               [Quyển Đồ án & Tóm tắt sẵn sàng nộp]
```

### Các lệnh thực hành từng bước

1. **Chỉnh sửa nội dung:** sửa văn bản, bảng hoặc chú thích trong [`chap1.py`](../thesis/builder/chap1.py), [`chap2.py`](../thesis/builder/chap2.py), [`chap3.py`](../thesis/builder/chap3.py).
2. **Dựng tệp Word stage:** (đặt bộ hình đầy đủ vào `thesis/builder/figures/` hoặc truyền `--figures-dir`):
   ```powershell
   python -X utf8 thesis/builder/build_do_an.py --mode phuc --figures-dir <duong-dan-hinh> --output-dir thesis/builder/output
   ```
3. **Chạy kiểm định tự động cấu trúc OOXML:**
   ```powershell
   python -X utf8 thesis/builder/verify_thesis.py --docx thesis/builder/output/stage_phuc_build.docx
   ```
4. **Dựng bản Tóm tắt ĐATN (15–20 trang):**
   ```powershell
   python -X utf8 thesis/builder/build_tom_tat.py --mode phuc --figures-dir <duong-dan-hinh> --output-dir thesis/builder/output
   ```
   *(Trên Windows có cài Microsoft Word, thêm cờ `--export-pdf` để tự cập nhật số trang và xuất PDF).*
5. **Xuất ngược sang Markdown để đọc/review trên GitHub:**
   ```powershell
   python -X utf8 thesis/builder/export_docx_to_markdown.py --thesis-docx <file.docx> --summary-docx <tomtat.docx> --out-dir thesis/markdown
   ```

---

## Bước 6: Chuẩn bị kiểm tra sản phẩm & Bảo vệ trước Hội đồng

1. **Đọc kỹ cẩm nang trả lời 60 giây & 6 câu hỏi Hội đồng dễ hỏi nhất** tại [`../thesis/writing_standards/cam_nang_giai_thich_va_bao_ve.md`](../thesis/writing_standards/cam_nang_giai_thich_va_bao_ve.md), đặc biệt:
   - Phân biệt lưới đều `initlevel = minlevel = maxlevel = 0` (`30 m`, `17.424` khối `16×16`) với chế độ Quadtree đa phân giải.
   - Cơ chế viền đệm `halo` `18×18` và lý do khóa sàn `-3,50 m` trên `minmask = -4,00 m`.
   - Lý do đặt 4 hộp nguồn xả lũ ở thượng nguồn (ngoài viền 5 huyện hạ lưu) và vai trò hồ Sông Hinh trên DEM tự nhiên.
   - Cách diễn giải trung thực chỉ số `CSI` (`38,55%` → `42,93%` → `47,79%` trong đới `HAND ≤ 15 m`) khi chưa có mặt cắt đo sâu thực địa.
2. **Mở sẵn 3 công cụ demo khi bảo vệ:**
   - Terminal chạy bộ test CPU `pytest` + `operator_checks.py` trong 5 phút.
   - QGIS mở [`../gis/PhuYen_Flood_BGFlood_2021.gpkg`](../gis/PhuYen_Flood_BGFlood_2021.gpkg) minh họa truy vấn SQL theo huyện & vết lũ.
   - Trình chiếu video/HTML 35 khung hình mô phỏng lan truyền lũ `3–105 h`.
