# BÁO CÁO CHUẨN HÓA HÌNH ẢNH BẢN ĐỒ & BIỂU ĐỒ KHOA HỌC THEO CHUẨN TẠP CHÍ VJES

**Mục đích:** Tài liệu hướng dẫn thực hành dành cho nhóm vẽ bản đồ/biểu đồ đồ án (QGIS, ArcGIS, Matplotlib, Excel) nhằm loại bỏ phong cách "infographic/AI/slide" và đạt chuẩn xuất bản quốc tế của *Vietnam Journal of Earth Sciences* (VJES).

---

## 1. Căn cứ khảo sát thực tế trên `vjs.ac.vn/jse`

Bên cạnh bộ quy định tác giả chính thức (`https://vjs.ac.vn/jse/about/submissions`) và tệp mẫu `Example-for-VJES.zip`, báo cáo này đối chiếu trực tiếp quy cách trình bày hình ảnh của **6 bài báo cùng chủ đề lũ lụt – mô hình thủy động lực – viễn thám khu vực Miền Trung** đã được công bố chính thức trên VJES:

| STT | Bài báo trên VJES (`vjs.ac.vn/jse`) | Khu vực & Mô hình | Đặc trưng trình bày hình ảnh chuẩn VJES |
|---|---|---|---|
| 1 | Vu et al. (2026) [25581] | Thừa Thiên Huế (lũ 1999, 2020, 2025) | DEM phủ kín lưu vực + ảnh hiện trường, hộp chú giải góc vuông mảnh, thống kê R²/RMSE/MAE viết text trơn không khung hộp, đồ thị lưới mảnh/tắt lưới. |
| 2 | Nguyen et al. (2023) [18644] | Quảng Trị (MIKE FLOOD 1D–2D + ML) | Hình 1 tô DEM toàn tỉnh + sông/trạm nhãn trơn; Hình 3 miền tính 2D tối giản chỉ có lưới tọa độ và inset lưới tam giác, không ghi thông số biên đè lên hình. |
| 3 | Tran & Doan (2019) [13866] | Trà Khúc – Sông Vệ (MIKE SHE/11) | Bản đồ lưu vực sạch, trạm đo chỉ dùng ký hiệu + tên trơn; đồ thị thủy văn đặt thông số NSE/RMSE/PBIAS bằng chữ trơn trong vùng trắng. |
| 4 | Pham et al. (2020) [15453] | Hạ lưu sông Côn (Sentinel-1A) | Bản đồ định vị Việt Nam góc vuông gọn (không bắn mũi tên cắt ngang chữ), dải màu DEM/ngập rõ, chú thích thống nhất cho chuỗi 15 khung thời gian. |
| 5 | Hoang & Truong (2019) [13546] | Hạ lưu Vu Gia – Thu Bồn (MIKE) | Nhấn mạnh phân tách rạch ròi giữa bản đồ nền địa hình/sử dụng đất và bảng số liệu tham số; khung bản đồ 4 cạnh có lưới tọa độ chuẩn. |
| 6 | Dao (2020) [15005] | Cửa Đại – Thu Bồn (MIKE 11 + Delft3D) | Hình miền tính chỉ thể hiện mạng sông 1D, lưới cong 2D và vị trí trạm/ranh giới bằng ký hiệu + tên ngắn, không hộp callout. |

---

## 2. Năm lỗi "AI / infographic / slide hóa" cần loại bỏ khi vẽ hình đồ án & bài báo

| Nhóm lỗi | Biểu hiện trên hình cần tránh | Chuẩn thực tế trên các bài VJES | Cách xử lý dứt điểm |
|---|---|---|---|
| 1. Hộp callout bo tròn nhiều dòng chữ đè lên bản đồ | Bản đồ miền tính/khu vực đặt các hộp chữ nhật bo góc, viền đỏ dày, chứa 4 dòng tọa độ, số ô lưới, cao độ đáy và lưu lượng lặp lại y nguyên nội dung Bảng 4. | Không bao giờ đóng hộp nhiều dòng đè lên DEM/lưới tính (Nguyen et al., 2023 Fig. 3; Dao, 2020 Fig. 2). Bản đồ chỉ đánh số (1)–(4) hoặc tên ngắn không khung; mọi thông số chi tiết chuyển về Bảng & Caption. | Xóa 100% hộp callout & đường dẫn trên Fig. 1 và Fig. 4a; chỉ giữ ô hộp biên và nhãn Arial đậm mảnh có halo trắng. |
| 2. Nhãn biên kiểu 'pill' bo tròn & mũi tên cam dày kiểu slide | Gắn 4 thanh pill xanh/đỏ bo tròn dọc 4 cạnh bản đồ ghi điều kiện biên, kèm mũi tên cam cong dày chỉ hướng dòng chảy. | Điều kiện biên thể hiện bằng ký hiệu nét đường (nét liền/nét đứt phân màu) giải thích gọn trong Legend góc vuông; tránh mũi tên minh họa kiểu PowerPoint. | Xóa 4 thanh pill và mũi tên cam trên Fig. 4a; đưa ký hiệu West Type 0 / N-E-S Type 2 vào Legend góc vuông. |
| 3. Cắt DEM hẹp hơn điểm biên, nền tile dính watermark & bắn mũi tên từ inset | Chỉ tô DEM cho 5 huyện hạ lưu khiến điểm thượng lưu trơ trên nền xám; vẽ mũi tên nét đứt cắt chữ; hoặc bật lớp nền web XYZ (Carto/OSM) dính chữ watermark 'API KEY REQUIRED' hay chữ nền rối. | Tô DEM phủ kín ranh giới hành chính tỉnh/lưu vực (Vu et al., 2026 Fig. 1; Nguyen et al., 2023 Fig. 1); dùng nền đa giác vector sạch cho biển và tỉnh lân cận. Inset đặt gọn góc vuông với Overview, không bắn mũi tên cắt chữ. | Ghép Copernicus 30 m + MERIT 90 m phủ kín toàn tỉnh Phú Yên trên Fig. 1; dùng lớp nền vector đồng nhất (không dùng tile XYZ); inset dùng màu trung tính + khung Overview. |
| 4. Hộp thống kê dashboard & legend bo tròn trên biểu đồ | Đặt khối text thống kê trong hộp bo tròn nền xanh xám (boxstyle='round') và legend bo góc bán trong suốt. | Dùng legend góc vuông viền đen mảnh (fancybox=False) và đặt chỉ số R, RMSE, MAE, Bias bằng text trơn trực tiếp trên nền trắng (Vu et al., 2026 Fig. 5; Nguyen et al., 2023 Fig. 9). | Cấu hình rcParams legend góc vuông sắc nét, bỏ nền xám/bo tròn các hộp thống kê ở Fig. 5b và Fig. 9b. |
| 5. Lỗi kỹ thuật xuất bản (đơn vị phi SI, viết tắt, mũi tên đè số) | Dùng 'Mm³' (trong SI là 10¹⁸ m³), viết tắt 'u/s', 'SW', biến toán học không in nghiêng, mũi tên chú thích đè nhãn số (Fig. 3d, 6f), hoặc font/dpi sai chuẩn. | Tuân thủ chặt VJES Guide for Authors: Arial/Times/Courier/Symbol, ≥500 dpi cho ảnh kết hợp nét/bản đồ, khổ in vừa trang A4, đơn vị SI (× 10⁶ m³), biến in nghiêng, ít chữ tối đa. | Chuẩn hóa 100% đơn vị × 10⁶ m³, bỏ viết tắt tùy tiện, kiểm tra mắt toàn bộ mũi tên/nhãn ở 500 dpi (≤18,0 × 23,5 cm). |

---

## 3. Bộ quy chuẩn thiết kế thực hành cho nhóm vẽ đồ án

### 3.1. Đối với Bản đồ GIS (QGIS / ArcGIS)
- **Nguyên tắc phân vai Hình – Bảng – Caption:** Thực hiện nghiêm yêu cầu của VJES (*"Keep text in the illustrations themselves to a minimum"*). Trên bản đồ chỉ để tên địa danh ngắn, ký hiệu công trình, số hiệu điểm/hộp `(1)–(4)` và khung Legend ngắn gọn. Toàn bộ thông số chi tiết (tọa độ UTM, số ô lưới GPU, diện tích, cao độ đáy, lưu lượng đỉnh) đưa vào **Bảng thông số** và giải thích trong **Chú thích hình (Caption)**.
- **Nhất quán phạm vi địa hình nền:** Mọi điểm/đối tượng nghiên cứu xuất hiện trong bản đồ (như 4 vị trí hộp cấp lưu lượng thượng lưu) phải nằm trên lớp DEM/hillshade đầy đủ; không cắt DEM chỉ ở hạ lưu rồi để phần thượng lưu làm nền xám trơn gây hiểu nhầm điểm nằm ngoài vùng nghiên cứu.
- **Nhãn chữ trực tiếp thay cho hộp callout:** Dùng chữ **Arial** (cỡ 6,5–7,5 pt ở khổ in), không đóng khung hộp, chỉ dùng viền halo trắng mảnh (`0,45–0,55 mm`) để nổi trên nền địa hình. Tránh đặt chữ chồng lên đường bờ biển, ranh giới huyện hoặc ký hiệu trạm.
- **Khung bản đồ & Legend:** Khung Legend dùng góc vuông sắc nét, nền trắng `#FFFFFF`, viền đen mảnh `0,35–0,40 mm`; bản đồ có lưới tọa độ 4 cạnh, mũi tên chỉ hướng Bắc và thanh tỷ lệ `km` rõ ràng. Bản đồ định vị Việt Nam phải có đầy đủ **Quần đảo Hoàng Sa và Trường Sa**, đặt gọn ở một góc, không vẽ mũi tên nét đứt phóng to cắt ngang chữ.

### 3.2. Đối với Biểu đồ khoa học (Matplotlib / Excel / Origin)
- **Tối giản kiểu học thuật:** Tắt toàn bộ khung bo tròn, nền tô bóng hay màu xám dashboard (`fancybox=False`, `edgecolor="#333333"`, `framealpha=1.0`). Các chỉ số thống kê (`R`, `RMSE`, `MAE`, `Bias`) viết bằng text trơn trực tiếp ở khoảng trắng trong khung đồ thị.
- **Đơn vị SI & Ký hiệu toán học:** Dùng thống nhất hệ SI (`× 10⁶ m³`, tuyệt đối không viết `Mm³` vì dễ nhầm `10¹⁸ m³`); in nghiêng ký hiệu biến (*h*, *q*, *n*, *W*, *d*, *R*, *η*, Δ*z*); viết tắt phải đồng bộ với danh mục chú giải.
- **Kiểm soát chồng lấn:** Mũi tên chú thích không được đâm xuyên qua nhãn giá trị trên cột/điểm; khoảng cách giữa các nhãn số trên biểu đồ cột ghép phải thoáng.

### 3.3. Thông số kỹ thuật file xuất nộp
- Định dạng ảnh rời: **JPEG** hoặc **TIFF** hệ màu **RGB**, độ phân giải tối thiểu **500 dpi** (với bản đồ/đồ thị kết hợp nét mảnh và nền raster).
- Kích thước bản in thực tế: xuất gần đúng khổ trang A4 tạp chí (**rộng ≤ 18,0 cm, cao ≤ 23,5 cm** ở đúng 500 dpi) để tránh chữ bị co quá nhỏ khi lên trang.

---

## 4. Quy trình làm bản đồ thật trên QGIS 3.44 Print Layout (6 bước chuẩn bài báo VJES)

Để đạt chất lượng **giống 100% các bài báo đã xuất bản trên VJES** và chỉnh sửa được trực tiếp về sau, toàn bộ các bản đồ (`Figure 1, 2, 4a, 5a, 5cd, 6abcd, 7, 8` — gồm `8 tệp .qgz` trong `qgis_projects/`) đều được dựng native trên QGIS 3.44 LTR theo đúng 6 bước:

1. **Nền vector sạch + biển đồng nhất (tránh tile XYZ):** Dùng polygon ranh giới tỉnh/biển tô màu phẳng đồng nhất (`#F2F2EE` cho đất liền lân cận, `#D2E7F5` cho Biển Đông và cả lớp lót dưới vịnh Xuân Đài – đầm Cù Mông). Tuyệt đối không bật lớp tile web (như Carto/OSM) dễ dính chữ watermark *"API KEY REQUIRED"* hoặc chữ nền nhiễu.
2. **Ghép DEM kín ranh giới + Hillshade Multiply + Min/Max thanh màu:** Trên Fig. 1, ghép Copernicus 30 m với MERIT 90 m phủ kín toàn bộ tỉnh Phú Yên (`phuyen_adm1_utm.shp`), phối `Hillshade` chế độ hòa trộn `Multiply` (opacity ~40%). Khi tạo dải màu liên tục (`QgsSingleBandPseudoColorRenderer`), phải thiết lập đầy đủ `classificationMin/Max` và `setSourceColorRamp` để thang màu hiển thị trọn dải nâu–vàng–xanh khớp đúng nhãn giá trị (`0` đến `1,700 m` / `1,449 m`).
3. **Phân cấp độ dày nét & ký hiệu hình học tối giản:** Cấp bậc đường nét rõ ràng: ranh giới huyện `0,15 mm` (nét đứt/chấm), ranh giới tỉnh `0,35 mm`, khung vùng trọng tâm 5 huyện hạ lưu `0,42–0,45 mm`; điểm đập/trạm/hộp biên dùng ký hiệu hình học cơ bản cỡ `2,2–2,5 mm` (tam giác cam Đập Đồng Cam, chấm/ô đỏ hộp biên). Loại bỏ hoàn toàn mọi file SVG giả chú giải, hộp callout, nhãn pill bo tròn hay mũi tên cam kiểu slide.
4. **Dàn trang Print Layout native QGIS:** Sử dụng 100% đối tượng native: `QgsLayoutItemLegend` nền trắng góc vuông viền `0,28–0,35 mm`, `QgsColorRampLegendNodeSettings` cho thanh màu liên tục, `NorthArrow_04.svg`, `QgsLayoutItemScaleBar` đơn vị `km`, và lưới tọa độ 4 cạnh kiểu `Frame and Annotations Only` (vạch chia ngoài + nhãn `LongitudeOnly` trên/dưới, `LatitudeOnly` trái/phải, tắt dấu thập `+` bên trong cho thoáng sạch giống `Pham et al., 2020`). Với hình nhiều khung con (`Figure 2, 5, 6, 7, 8`), **mỗi khung bản đồ con đều phải giữ đủ tọa độ kinh/vĩ tuyến ở cả 4 cạnh (kể cả khe giao giữa các hình), có mũi tên Bắc và thước tỷ lệ riêng**.
5. **Inset định vị Việt Nam màu trung tính + Map Overview:** Khung inset đặt gọn ở vùng biển trống góc trên phải, dùng màu đất liền trung tính (tránh màu tím/sặc sỡ), thể hiện đầy đủ Hoàng Sa và Trường Sa, dùng `QgsLayoutItemMapOverview` liên kết tự động tới khung chính thay vì vẽ mũi tên nét đứt cắt ngang bản đồ.
6. **Nhãn PAL có halo mảnh, xuất 500 dpi & lưu `.qgz`:** Bật nhãn vector với `halo` trắng mảnh (`0,45–0,55 mm` cho địa danh chính; `0,28–0,35 mm` cho nhãn phụ), kiểm tra vị trí nhãn biển `EAST SEA` không nằm sau hộp Legend, xuất JPEG/TIFF `500 dpi` hệ màu `RGB` đúng khổ in `≤ 18,0 × 23,5 cm` và lưu kèm tệp `.qgz` để tái biên tập.

---

## 5. Kết quả chuẩn hóa mẫu trên bộ hình hiện tại (Figure 1 & Figure 4)

1. **`Figure 1.jpg`:** Phủ DEM ghép liên tục Copernicus 30 m + MERIT 90 m kín toàn tỉnh Phú Yên (có viền đen đậm phân định 5 huyện hạ lưu và đường đứt xanh dương khung `63 × 63 km`), dựng 100% native QGIS Print Layout (nền vector sạch không watermark, Legend góc vuông trắng với thanh màu liên tục đúng chiều, inset Việt Nam màu trung tính gắn Overview), lưu kèm `VJES_Fig1_StudyArea.qgz`.
2. **`Figure 4.jpg`:** Bản đồ miền tính `(a)` dựng native hoàn toàn trên QGIS (`VJES_Fig4a_ModelDomain.qgz`), xóa sạch 4 hộp callout, 4 thanh pill và mũi tên cam; đưa ký hiệu điều kiện biên vào Legend góc vuông; nhãn `EAST SEA` đặt ở vùng biển thoáng phía dưới Legend; phần biểu đồ `(b)–(c)` dùng legend góc vuông và đơn vị SI `× 10⁶ m³`.
3. **Các bản đồ & biểu đồ còn lại (Figures 2, 3, 5, 6, 7, 8, 9):** Toàn bộ bản đồ đều dựng native trên QGIS 3.44 (`8 tệp .qgz` trong `qgis_projects/`), sạch nền vector và lưới tọa độ `LongitudeOnly`/`LatitudeOnly`; các biểu đồ Matplotlib dùng `fancybox=False`, bỏ hộp dashboard trên Fig. 5(b) và Fig. 9(b), đồng bộ biến in nghiêng và đơn vị SI.

---

## 6. Bảng kiểm duyệt nhanh 10 tiêu chí trước khi bàn giao hình (QA Checklist)

| STT | Tiêu chí kiểm tra | Yêu cầu đạt chuẩn |
|---|---|---|
| 1 | Khổ in & độ phân giải | Ảnh rời JPEG/TIFF ≥ 500 dpi (RGB), kích thước in thực vừa trang A4 (rộng ≤ 18,0 cm, cao ≤ 23,5 cm), không nộp ảnh chụp màn hình 72–96 dpi. |
| 2 | Font chữ thống nhất | Chỉ dùng 1 họ font chuẩn (khuyến nghị Arial cho cả QGIS và Matplotlib/Excel); cỡ chữ sau khi thu về khổ in A4 tối thiểu ~6,5–8 pt, đọc rõ không vỡ hạt. |
| 3 | Đồng bộ vùng nền bản đồ | Nếu bản đồ hiển thị điểm đo/hộp biên thượng lưu, lớp nền DEM/hillshade phải phủ kín tới hết phạm vi chứa các điểm đó, tránh để nền xám trống gây hiểu lầm. |
| 4 | Không hộp callout & dựng native trên QGIS | Tuyệt đối không vẽ thêm SVG callout/pill/legend giả đè lên bản đồ; sử dụng hoàn toàn hệ thống ký hiệu, nhãn PAL + halo mảnh (0,30–0,55 mm) và Legend native của QGIS Print Layout, lưu kèm tệp `.qgz`. |
| 5 | Khung Legend & lưới tọa độ | Legend góc vuông (`Legend`), nền trắng đặc, viền đen mảnh (0,28–0,35 mm); bản đồ có `ScaleBar` (km), `NorthArrow_04.svg`, lưới 4 cạnh `LongitudeOnly`/`LatitudeOnly` không đè góc. |
| 6 | Chủ quyền & màu sắc bản đồ Việt Nam | Bản đồ định vị Việt Nam dùng màu trung tính (không dùng nền tím lòe), có đủ quần đảo Hoàng Sa và Trường Sa kèm nhãn rõ, gắn `Map Overview`, không bắn mũi tên cắt chữ. |
| 7 | Biểu đồ khoa học tối giản | Legend góc vuông không bo góc; chỉ số thống kê (R, RMSE, MAE, Bias) ghi text trơn trên nền trắng; lưới nền mảnh hoặc tắt; không dùng hiệu ứng 3D/đổ bóng. |
| 8 | Đơn vị SI & ký hiệu toán học | Dùng chuẩn SI (× 10⁶ m³ thay cho Mm³, m³/s, m²/s); mọi ký hiệu biến số (h, q, n, W, d, R, η, Δz) phải in nghiêng đồng nhất giữa chữ bài – bảng – hình. |
| 9 | Không chồng lấn nhãn & mũi tên | Kiểm tra zoom 100% file xuất cuối: nhãn tên sông/huyện không đè đường bờ biển/biên giới; mũi tên chú thích không xuyên qua nhãn giá trị trên cột/đường cong. |
| 10 | Phân vai Hình – Bảng – Caption | Giữ chữ trên hình ở mức tối thiểu; thông số chi tiết (tọa độ UTM, số ô, cao độ ngưỡng, công thức) đưa vào Bảng và giải thích đủ ký hiệu trong Figure Caption. |
