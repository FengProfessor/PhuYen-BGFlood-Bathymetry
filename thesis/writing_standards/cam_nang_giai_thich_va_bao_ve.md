# TÀI LIỆU HƯỚNG DẪN GIẢI THÍCH CƠ CHẾ LƯỚI KHỐI GPU, VIỀN ĐỆM (HALO) VÀ VỊ TRÍ ĐẶT 4 HỘP NGUỒN XẢ LŨ TRONG MÔ HÌNH BG_FLOOD

*(Dùng cho sinh viên Võ Tá Phong ôn tập và trình bày khi bảo vệ Đồ án tốt nghiệp — cập nhật đồng bộ Mục 2.4.1 & Chương 3)*

---

## 1. Kịch bản trả lời 60 giây về Cơ chế lưới & Viền đệm `halo` (Hình 1.3, Mục 2.4.1 & Mục 3.3.1)

> **Khi thầy cô hỏi: *"Em giải thích cơ chế chia lưới và lớp viền halo của mô hình BG_Flood hoạt động như thế nào trên miền tính Phú Yên?"*, trình bày gọn theo 4 ý:**
>
> 1. **Cấp độ 1 ô lưới (30 × 30 m):** Miền tính Phú Yên (`63 × 63 km`, từ tuyến hai đập thủy điện bậc thang cuối Sông Ba Hạ – Sông Hinh ra Biển Đông) được chia thành ma trận **2.100 × 2.100 = 4.410.000 ô vuông** đều nhau (`900 m²`/ô). Các đại lượng trạng thái $(h, \eta, z, u, v)$ lưu tại **tâm ô**; thông lượng khối lượng và động lượng trao đổi qua **4 vách cạnh Đông, Tây, Nam, Bắc** bằng bộ giải Kurganov–Petrova.
> 2. **Cấp độ khối trên GPU (Block 16 × 16 ô):** Để chạy nhanh trên GPU (tiêu thụ đỉnh `~14,89 / 16 GB VRAM` trên card NVIDIA RTX A4000), `BG_Flood` gom các ô thành từng **khối vuông 16 × 16 = 256 ô thực** (`480 × 480 m`/khối), tạo thành $\lceil 2.100 / 16 \rceil \times \lceil 2.100 / 16 \rceil = 132 \times 132 =$ **17.424 khối hoạt động** ($z_{\min} = -3,0\text{ m} > \text{minmask} = -4,0\text{ m}$ nên giữ đủ 100% khối).
> 3. **Cơ chế lớp viền đệm `halo` (Mảng 18 × 18 = 324 phần tử/khối):** Mỗi khối 16 × 16 được bọc sẵn vòng đệm dày 1 ô ở cả 4 phía gọi là `halo`, tạo mảng nhớ **18 × 18 = 324 phần tử** (256 ô thực + 68 ô đệm) để các ô sát mép khối đọc trực tiếp trạng thái ô kế bên mà không nghẽn bộ nhớ GPU.
> 4. **Đồng bộ `halo` và 4 biên mỗi bước $\Delta t$:** Trước mỗi nửa bước $\Delta t$, hàm `fill_halo` chép dữ liệu 2 chiều giữa các khối kề nhau; riêng 4 cạnh ngoài khung `63 × 63 km` gán điều kiện biên vật lý: **Biên Tây Loại 0 (tường kín phản xạ)** và **Biên Đông, Bắc, Nam Loại 2 (thoát tự do ra biển)**.

---

## 2. Kịch bản trả lời 60 giây về Cơ chế `river` & Lý do đặt 4 điểm/hộp xả lũ (Hình 3.6a & Mục 3.3.1)

> **Khi thầy cô hỏi: *"Trong mô hình em đặt các điểm xả lũ ở đâu, theo cơ chế nào và vì sao lại chọn các vị trí đó?"*, trả lời mạch lạc theo 5 ý sau:**
>
> 1. **Cơ chế toán học tham số `river` trong `BG_Flood` (`Manual`, dòng 204–209):** Mô hình đưa lưu lượng sông vào theo dạng **hộp diện tích bơm thẳng đứng** `river = Fluxfile, xstart, xend, ystart, yend;`: lưu lượng tức thời $Q(t)$ được chia đều cho tổng diện tích $A_{\text{hộp}} = N_{\text{hộp}} \cdot \Delta x \Delta y$ (`1,07–1,35 km²`, gồm `1.190–1.496` ô GPU) để cộng tốc độ dâng $(\partial h/\partial t)_{\text{river}} = Q(t)/A_{\text{hộp}}$ vào phương trình liên tục với $u_{\text{inj}} = v_{\text{inj}} = 0$. Độ dốc mặt nước thủy tĩnh $-gh\nabla\eta$ tự động đẩy lũ chảy xuôi theo thung lũng sông mà không gây cột nước vọt giả hay sập bước thời gian CFL như khi bơm vào 1 ô đơn lẻ.
> 2. **Hộp (1) – Nguồn Sông Ba Hạ (`E: 270.030–270.630; N: 1.441.000–1.443.000 m`, H. Sơn Hòa, `1.496` ô = `1,35 km²`):** Đặt trên nhánh lòng hồ thượng lưu đập Thủy điện Sông Ba Hạ `~2,3–3,1 km`, nơi mặt nước DEM bắt đầu từ `102,00 m` – nằm đúng giữa `MNC = 101,0 m` và `MNDBT = 105,0 m` theo **Quyết định 878/QĐ-TTg (2018)** `[22]`. Hộp đặt cách biên Tây tường kín (`left = 0`) đúng `30 m` để 100% lưu lượng xả từ bậc thang cuối dòng chính sông Ba (`5.000 m³/s` ở `102h`, `6.857,14 m³/s` ở `105h`, hướng tới đỉnh xả thực tế `9.400 m³/s` chiều `30/11/2021` theo **BCĐQG PCTT, 2022** `[23]`) chảy xuôi qua Củng Sơn – đập Đồng Cam ra cửa Đà Diễn.
> 3. **Hộp (2) – Cụm Tây Nam tại lòng hồ Sông Hinh (`E: 276.000–277.000; N: 1.424.500–1.425.500 m`, H. Sông Hinh, `1.225` ô = `1,10 km²`):** Đặt trên mặt phẳng lòng hồ Thủy điện Sông Hinh (`82,4%` ô có $z = 208,00\text{ m}$, sát `MNDBT = 209,0 m` theo **QĐ 878/QĐ-TTg** `[22]`) để đệm êm đỉnh lũ sớm `4.007,14 m³/s` lúc `15h`. Trên DEM 30 m tự nhiên (không có đường hầm ngầm nhà máy điện), nước từ hồ Sông Hinh tràn qua ngưỡng Bắc theo sông Hinh – sông Con nhập hữu ngạn sông Ba trước đập Đồng Cam, còn lũ trên hạ lưu sông Bánh Lái – Bàn Thạch hình thành từ mưa lớn ERA5 (`×2,0`) và dòng tràn liên thông Nam sông Ba.
> 4. **Hộp (3) – Nguồn sông Kỳ Lộ (`E: 289.000–290.000; N: 1.476.500–1.477.500 m`, H. Đồng Xuân, `1.190` ô = `1,07 km²`, $z_{\min} = 9,0\text{ m}$):** Đặt cách biên Bắc `500 m` ngay trên trục chính sông Kỳ Lộ tại cửa ngõ Phú Giang – La Hai để thu dòng lũ thượng nguồn phía Bắc chảy qua Hà Bằng, đập Tam Giang ra cửa Tiên Châu (**Nguyễn Bách Tùng và cs, 2021** `[24]`; đạt `1.192,31 m³/s` ở `105h`).
> 5. **Hộp (4) – Nhánh Tuy An – hạ lưu Kỳ Lộ (`E: 301.000–302.000; N: 1.473.500–1.474.500 m`, giáp Đồng Xuân – Tuy An, `1.190` ô = `1,07 km²`, $z_{\min} = 4,1\text{ m}$):** Đặt trên bờ hữu hạ lưu Kỳ Lộ trước nút phân lưu Ngân Sơn `~4,5 km` để bổ sung dòng nhập lưu khu giữa trước khi tách hai nhánh: qua đập Tam Giang ra cửa Tiên Châu và qua sông Cái (Ngân Sơn) đổ vào Đầm Ô Loan (`875,00 m³/s` ở `105h`) `[24]`.

---

## 3. Bảng tra cứu nhanh thông số Lưới GPU & 4 Hộp nguồn xả lũ tại Phú Yên

| Hạng mục / Hộp nguồn | Ký hiệu / Tệp đầu vào | Giá trị thực tế trong Đồ án | Ý nghĩa kỹ thuật & Đối chứng nguồn mở |
| :--- | :---: | :---: | :--- |
| Khung lưới & Khối GPU | `2.100×2.100`; `nblk=17.424` | `63 × 63 km` (`30 m`); `18×18`/khối | Vừa khít `~14,89 / 16 GB VRAM` (NVIDIA RTX A4000) `[10]` |
| Điều kiện 4 biên | `left=0` / `right,top,bot=2` | Tây tường kín / Đ, B, N mở | Giữ 100% nước Sông Ba Hạ chảy về Đông; thoát tự do ra biển `[10]` |
| **(1) Sông Ba Hạ** | `xa_lu_BaHa_..._sync.txt` | `270,03–270,63 E; 1.441–1.443 N` | `1.496` ô; lòng hồ $z \ge 102\text{ m}$ (`MNC 101–MNDBT 105 m`) `[22]`, `[23]` |
| **(2) Hồ Sông Hinh** | `xa_lu_BanThach_V43.txt` | `276,0–277,0 E; 1.424,5–1.425,5 N` | `1.225` ô; mặt hồ $z = 208\text{ m}$ (`MNDBT 209 m`); đỉnh `4.007,14 m³/s` `[22]` |
| **(3) Sông Kỳ Lộ** | `xa_lu_KyLo_V40_sync.txt` | `289,0–290,0 E; 1.476,5–1.477,5 N` | `1.190` ô; cửa ngõ Phú Giang ($z_{\min}=9,0\text{ m}$); `1.192,31 m³/s` ở `105h` `[24]` |
| **(4) Nhánh Tuy An** | `xa_lu_TuyAn_V40_sync.txt` | `301,0–302,0 E; 1.473,5–1.474,5 N` | `1.190` ô; trước phân lưu Ngân Sơn – Đầm Ô Loan; `875,00 m³/s` ở `105h` `[24]` |

---

## 4. Sáu câu hỏi phản biện Hội đồng dễ hỏi nhất và cách trả lời gọn, chắc

1. **Câu 1:** *"Tên BG_Flood có chữ Quadtree (lưới cây tứ phân), đồ án chạy lưới đa phân giải hay lưới đều?"*
   - **Trả lời:** Dạ đơn vị cơ sở của `BG_Flood` luôn là khối `16 × 16` ô. Đồ án đặt `initlevel = minlevel = maxlevel = 0` để toàn bộ **17.424 khối** chạy đồng nhất ở độ phân giải `30 m`, khớp 1–1 với Copernicus DEM 30 m, chỉ số HAND 30 m (độ cao so với dòng chảy gần nhất) và nhám Manning 30 m mà không sinh sai số nội suy chuyển cấp.
2. **Câu 2:** *"Nếu không có lớp viền `halo` 1 ô thì chuyện gì xảy ra?"*
   - **Trả lời:** Dạ các ô mép khối (`ix = 0` hoặc `15`) sẽ không đọc được mực nước và vận tốc của khối liền kề để tính đạo hàm mặt nước và thông lượng qua vách khối, làm sóng lũ bị chặn đứt quãng theo từng ô `480 × 480 m`.
3. **Câu 3:** *"Vì sao phải khóa sàn đào DEM ở `−3,50 m` gắn với `minmask = −4,00 m`?"*
   - **Trả lời:** Dạ `BG_Flood` xóa mọi ô có $z_b \le \text{minmask} = -4,00\text{ m}$. Đáy cửa Đà Diễn – Đà Nông trên DEM gốc đã âm tới `−3,00 m`; chặn sàn ở `−3,50 m` giữ đệm an toàn `0,50 m` giúp 0 ô cửa biển bị thủng.
4. **Câu 4:** *"Vì sao cả 4 hộp nguồn xả lũ không thấy nằm trong viền đen 5 huyện ở các bản đồ kết quả Chương 3?"*
   - **Trả lời:** Dạ như thể hiện rõ trên **Hình 3.1** và **Hình 3.6a**, cả 4 hộp nguồn `(1)–(4)` đều nằm trong khung tính `63 × 63 km` nhưng đặt ở các huyện miền núi/trung du thượng nguồn (`Sơn Hòa`, `Sông Hinh`, `Đồng Xuân`) phía ngoài ranh giới 5 địa phương hạ lưu. Đặt nguồn lùi về thượng nguồn giúp sóng lũ có hành lang truyền dẫn tự nhiên dài `5–30 km` trước khi đổ vào đồng bằng Tuy Hòa và Tuy An.
5. **Câu 5:** *"Tại sao lúc 15 giờ Bảng 3.10 ghi ngập 52,29 km² nhưng trên Hình 3.10a vùng 5 huyện hạ lưu mới chớm ngập ít?"*
   - **Trả lời:** Dạ lúc `15h`, Hộp nguồn `(2)` tại lòng hồ Sông Hinh vừa đạt đỉnh `4.007,14 m³/s` nên trong `52,29 km²` đất ngập toàn khung `63 × 63 km` có tới `43,91 km²` nằm ở thung lũng thượng nguồn ngoài viền 5 huyện (riêng quanh hồ Sông Hinh – sông Hinh là `26,28 km²` và thượng lưu Kỳ Lộ – Đồng Xuân là `12,35 km²`), còn trong viền 5 huyện hạ lưu trên Hình 3.10a mới bắt đầu ngập `8,38 km²`.
6. **Câu 6:** *"Tại sao tệp nguồn số (2) mang tên `xa_lu_BanThach_V43.txt` nhưng lại đặt ở lòng hồ Sông Hinh?"*
   - **Trả lời:** Dạ ngoài thực tế nhà máy Thủy điện Sông Hinh có tuyến đường hầm dẫn nước xuyên lưu vực xả sang sông Bàn Thạch, còn đập tràn xả lũ của hồ đổ ra sông Hinh về sông Ba. Trên địa hình tự nhiên Copernicus DEM 30 m (không có đường hầm ngầm), đặt hộp nguồn trên mặt hồ Sông Hinh (`208 m`) giúp đệm ổn định lưu lượng cụm Tây Nam để truyền tự nhiên qua sông Hinh – sông Con nhập vào sông Ba trước đập Đồng Cam, trong khi lũ trên hạ lưu Bánh Lái – Bàn Thạch được sinh ra từ mưa lớn diện rộng ERA5 (`×2,0`) trên lưu vực Bàn Thạch và dòng tràn liên thông Nam sông Ba.
