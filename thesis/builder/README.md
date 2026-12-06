# Hệ thống Biên soạn Đồ án Tự động (*Docs-as-Code*)

Thư mục `thesis/builder/` cho phép bạn **viết nội dung bằng mã nguồn Python + Word XML**, kiểm soát phiên bản bằng Git, tái tạo quyển đồ án Word (`.docx`) và kiểm định tự động toàn bộ cấu trúc, công thức và trích dẫn IEEE.

## 1. Cấu trúc mô-đun

| Tệp | Vai trò |
|---|---|
| [`templates/uet_thesis_template.docx`](templates/uet_thesis_template.docx) | Mẫu bìa, style, lề chuẩn VNU-UET (gọn `~150 KB`, chỉ giữ logo UET). |
| [`chap1.py`](chap1.py), [`chap2.py`](chap2.py), [`chap3.py`](chap3.py) | Nội dung 3 chương, bảng số liệu, chú thích hình, phần Mở đầu & Kết luận. |
| [`sources_open_access.py`](sources_open_access.py), [`sources_open_access_sv.py`](sources_open_access_sv.py) | Danh mục 24 nguồn mở kèm DOI/URL đã kiểm chứng để nhúng IEEE XML (`w:citation`). |
| [`build_do_an.py`](build_do_an.py) | Hợp nhất template + nội dung + hình ảnh + công thức OMML → xuất `.docx`. |
| [`build_tom_tat.py`](build_tom_tat.py) | Dựng quyển Tóm tắt ĐATN (15–20 trang) và tùy chọn xuất `.pdf` qua Word COM (`--export-pdf`). |
| [`finalize_bib.py`](finalize_bib.py) | Chuẩn hóa bảng Tài liệu tham khảo `10 pt Justify` và bọc hyperlink bấm trực tiếp sau khi Word cập nhật trường. |
| [`verify_thesis.py`](verify_thesis.py) | Kiểm định cấu trúc OOXML (`pPr/tblPr/tcPr`), 24 nguồn IEEE, 10 phương trình OMML, không còn vết chỉnh sửa. |
| [`export_docx_to_markdown.py`](export_docx_to_markdown.py) | Trích xuất quyển `.docx` hoàn chỉnh sang bộ Markdown đọc trực tiếp trên GitHub (`thesis/markdown/`). |

## 2. Cách dựng lại quyển `.docx`

1. Chuẩn bị thư mục chứa đủ bộ hình ảnh (PNG/JPG) vào `thesis/builder/figures/` (hoặc truyền `--figures-dir <đường dẫn>`).
2. Chạy lệnh dựng quyển đồ án:
   ```bash
   python thesis/builder/build_do_an.py --mode phuc --figures-dir <duong-dan-hinh> --output-dir thesis/builder/output
   ```
3. Kiểm định cấu trúc OOXML:
   ```bash
   python thesis/builder/verify_thesis.py --docx thesis/builder/output/stage_phuc_build.docx
   ```
4. Mở tệp trong Microsoft Word trên Windows, nhấn **Ctrl+A → F9** (hoặc chạy cập nhật trường qua COM) để cập nhật số trang Mục lục / Danh mục hình-bảng / Tài liệu tham khảo IEEE, sau đó chạy `finalize_bib.py` và xuất PDF nộp hệ thống.

Xem hướng dẫn chi tiết cách viết từng chương tại [`guides/07_HUONG_DAN_VIET_VA_BIEN_SOAN_DO_AN.md`](../../guides/07_HUONG_DAN_VIET_VA_BIEN_SOAN_DO_AN.md).
