# Quy ước từ ngữ cho đồ án mô phỏng ngập và hiệu chỉnh DEM

Mục tiêu là giúp người đọc hiểu đúng phương pháp mà không phải suy đoán ý nghĩa thuật ngữ. Giữ tên chuyên ngành khi cần, giải thích ở lần đầu và dùng nhất quán về sau. Không thay từ một cách tự động trên toàn văn bản.

## 1 Nhóm khái niệm cần phân biệt trước tiên

**Độ cao địa hình** cho biết mặt đất hoặc đáy sông nằm cao hay thấp so với một mốc quy chiếu. Trong chuyên ngành, đại lượng này còn được gọi là cao độ hoặc cao trình. Giá trị âm chỉ cho biết vị trí nằm dưới mốc đã chọn; không tự có nghĩa dữ liệu sai.

**Mực nước** trong đồ án là độ cao mặt nước so với cùng mốc đó. **Độ sâu nước** là khoảng cách thẳng đứng từ mặt đất hoặc đáy sông đến mặt nước tại vị trí có nước. Khi nói về nước trên khu vực đất bị ngập, dùng “độ sâu ngập”; khi nói về nước trong sông, dùng “độ sâu nước trong sông”.

Ví dụ minh họa, không phải kết quả Phú Yên: mặt đất ở mức 5 m, mặt nước ở mức 7 m so với cùng một mốc thì độ sâu ngập là 2 m. Nếu mặt đất được hạ 0,6 m và mặt nước giảm 0,1 m, độ sâu tăng 0,5 m. Vì vậy, nước sâu hơn trong vùng hạ đáy không đồng nghĩa mặt nước dâng cao hơn.

Ký hiệu dùng trong đồ án:

| Ký hiệu | Diễn giải | Đơn vị |
|---|---|---|
| z | Độ cao mặt đất hoặc đáy sông so với mốc quy chiếu | m |
| η | Mực nước, tức độ cao mặt nước so với cùng mốc | m |
| h | Độ sâu nước tại ô có nước, h = η − z | m |
| Δz | Độ cao sau hiệu chỉnh trừ độ cao ban đầu; âm khi hạ địa hình | m |
| δz | Mức hạ địa hình được quy ước là số không âm | m |

Ở ô khô, cách lưu mực nước và giá trị thiếu phải theo quy ước của mô hình, không suy diễn trực tiếp từ công thức dành cho ô có nước. Không gộp Δz và δz thành cùng một ký hiệu vì chúng khác quy ước dấu.

Chỉ viết “so với mực nước biển trung bình” hoặc “theo mốc Hòn Dấu” khi tài liệu dữ liệu xác nhận điều đó. EPSG:32649 xác định hệ tọa độ phẳng, không tự xác định mốc độ cao.

## 2 Bảng thuật ngữ thống nhất

| Từ trong bản hiện tại | Cách viết ưu tiên | Lưu ý để giữ đúng nghĩa |
|---|---|---|
| DEM | Mô hình số độ cao (DEM); sau đó dùng DEM | Với dữ liệu dạng lưới: mỗi ô lưu giá trị độ cao đại diện; không mặc định mọi DEM đều đã loại cây và công trình |
| Cao độ, cao trình | Độ cao địa hình, độ cao đáy hoặc mực nước | Chọn theo đối tượng cụ thể; cần chung mốc khi lấy hiệu |
| Bathymetry | Địa hình đáy sông | Khi chỉ nói một giá trị độ sâu, ghi rõ độ sâu tính từ mặt tham chiếu nào |
| River burning | Hạ địa hình trong phạm vi sông trên DEM | Đây là chỉnh dữ liệu số; không mô tả thành nạo vét đã thực hiện ngoài thực địa |
| Hiệu chỉnh DEM | Điều chỉnh các giá trị độ cao theo quy tắc xác định | Không tự có nghĩa DEM mới chính xác hơn nếu chưa có đối chứng thích hợp |
| Calibration | Hiệu chỉnh tham số mô hình | Phân biệt với sửa trực tiếp dữ liệu DEM; nêu tham số và dữ liệu dùng lựa chọn |
| Validation | Đánh giá bằng dữ liệu quan trắc độc lập | Chỉ gọi “độc lập” khi dữ liệu không được dùng để lựa chọn phương án hoặc tham số đang đánh giá |
| Verification | Kiểm tra tính đúng của phép tính hoặc bản triển khai | Bài toán nước tĩnh, bảo toàn nước và kiểm tra toán tử không thay thế kiểm định thực địa |
| Runtime | Bản triển khai mô hình hoặc môi trường thực thi | Nếu nghĩa là thời lượng, viết “thời gian chạy”; phải dịch theo ngữ cảnh |
| Solver | Bộ giải số | Giải thích: phần chương trình tính sự thay đổi của nước từ hệ phương trình |
| Forcing | Dữ liệu tác động lên mô hình | Nên gọi cụ thể: mưa, lưu lượng vào, mực nước ở biên; không gộp mọi đầu vào vào từ này |
| Điều kiện ban đầu | Trạng thái nước khi bắt đầu mô phỏng | Ví dụ: độ sâu và vận tốc ban đầu |
| Điều kiện biên | Quy định dòng nước tại rìa miền tính | Ví dụ: lưu lượng đi vào hoặc mực nước ở cửa ra |
| Raster | Lớp dữ liệu dạng lưới ô | Sau lần giải thích đầu có thể giữ “raster” trong mô tả kỹ thuật |
| Mask | Vùng được chọn, vùng loại trừ hoặc vùng bảo vệ | Nêu đúng chức năng; “mặt nạ” không sai nhưng khó hiểu nếu chưa định nghĩa |
| Clip | Cắt theo phạm vi hoặc giới hạn giá trị | Hai nghĩa khác nhau; không dịch chung thành “cắt” |
| Proxy | Giá trị đại diện dùng để ước tính | Nêu đại diện cho đại lượng nào và vì sao cần dùng |
| Qmean, Qbf | Lưu lượng trung bình; lưu lượng khi nước đạt mức đầy bờ | Không xem hai đại lượng tương đương nếu chưa có quan hệ được kiểm tra |
| Manning n | Hệ số nhám Manning | Biểu diễn sức cản dòng chảy theo cách tham số hóa của mô hình; không chỉ là độ gồ ghề nhìn thấy được |
| Gradient | Mức biến đổi theo vị trí | Với địa hình có thể giải thích bằng chênh lệch độ cao trên một khoảng cách; không dịch gradient của mọi đại lượng thành “độ dốc đáy” |
| Wet/dry cell | Ô có nước hoặc ô khô | Ngưỡng phân loại ô có nước có thể khác ngưỡng ngập 0,3 m dùng làm bản đồ |
| DEM floor | Giới hạn thấp nhất cho phép khi hạ địa hình | Là ràng buộc của thuật toán; không mặc định là đáy thật được khảo sát |
| Max blend | Chọn mức hạ lớn nhất tại ô chồng lấn | Không cộng các mức hạ của nhiều đoạn; nói rõ max áp dụng lên mức hạ, không phải độ cao cuối |
| Ablation | So sánh khi bật và tắt một thành phần | Ví dụ: bật/tắt vùng bảo vệ, giữ các thiết lập khác như nhau |
| Sensitivity | Độ nhạy của kết quả với thay đổi đầu vào | Nêu đầu vào nào thay đổi, khoảng thay đổi và chỉ tiêu được xét |
| Uncertainty | Mức độ chưa chắc chắn của kết quả | Có thể giữ “bất định” sau khi giải thích; không đồng nhất với sai số đã đo được |
| RMSE | Căn bậc hai của trung bình bình phương sai số | Khi so độ sâu: đơn vị m, các sai lệch lớn có trọng số cao hơn; không phải sai số tuyệt đối trung bình |
| CSI | Chỉ số mức trùng khớp giữa hai phạm vi ngập | CSI = TP/(TP+FP+FN); không tính ô khô đúng vào tử hoặc mẫu; không phải tỷ lệ đúng của mọi ô |
| IoU | Tỷ số diện tích giao trên diện tích hợp | Trong cùng bài toán phân loại ngập nhị phân và cùng miền đánh giá, có công thức tương đương CSI |
| R² | Hệ số xác định | Không diễn giải R² = 0,66 thành “chính xác 66%”; tương quan cao chưa loại trừ sai lệch có hệ thống |
| Confusion matrix | Bảng phân loại đúng và sai | Giải thích các nhóm: ngập đúng, báo ngập sai, bỏ sót ngập và khô đúng |
| Provenance | Nguồn gốc và quá trình xử lý dữ liệu | Trình bày thông tin cần tái lập; không đưa từ tiếng Anh vào đoạn kết quả phổ thông |
| Hash, commit | Mã kiểm tra tệp, mã phiên bản mã nguồn | Giữ trong bảng định danh/phụ lục; không coi khớp mã là chứng minh mô phỏng đúng thực tế |
| Flood exposure | Dân cư, tài sản hoặc diện tích nằm trong vùng ngập | Tùy dữ liệu đang chồng ghép; chưa phải thiệt hại đã xảy ra |
| Flood risk | Rủi ro lũ lụt | Không đổi tên bản đồ độ sâu thành bản đồ rủi ro nếu chưa đánh giá các thành phần cần thiết |

Các phân biệt về quan trắc phạm vi và độ sâu được minh họa rõ trong [Balbi và Lallemant (2023)](https://hess.copernicus.org/articles/27/1089/2023/). Cách nêu giả định của thông số ước tính đáy sông có thể tham khảo [Nguyen và cộng sự (2026)](https://hess.copernicus.org/articles/30/183/2026/).

## 3 Quy tắc cho câu và đoạn

1. **Nêu đối tượng cụ thể.** “Độ sâu tăng” phải cho biết ở đâu, lúc nào và so với phương án nào. “Giảm sai số 54,33%” phải ghi đó là mẫu giả lập và loại đối chứng.
2. **Giải thích trước, ký hiệu sau.** Dùng một câu mô tả bằng lời, rồi mới đưa công thức. Sau công thức giải thích từng ký hiệu và đơn vị.
3. **Một câu không gánh quá nhiều thao tác.** Câu có chuỗi nạp, cắt, chiếu, nội suy, giới hạn, ghép và xuất nên tách thành các bước hoặc sơ đồ.
4. **Trình bày điều đã làm ở thì khẳng định.** “Nên giữ cùng dữ liệu mưa” là hướng dẫn. Nếu hồ sơ xác nhận, viết “Hai phương án sử dụng cùng dữ liệu mưa”. Nếu chỉ là nguyên tắc, đặt trong mục thiết kế và ghi rõ đó là điều kiện cần.
5. **Giới hạn gắn với kết luận liên quan.** Không lặp “chưa chứng minh tối ưu” sau mọi bảng. Nêu giới hạn khi kết luận về khả năng khái quát hoặc so sánh phương pháp.
6. **Tách kết quả và giải thích.** “CSI giảm” là kết quả. Nguyên nhân do DEM, đầu vào, SAR hoặc thời điểm chỉ được khẳng định khi có phép kiểm tra hỗ trợ; nếu chưa có, dùng “có thể” và nêu cách kiểm tra cần thiết.
7. **Không gọi mọi thay đổi là cải thiện.** Bản đồ khác đi là thay đổi; sai số giảm theo một đối chứng đã xác định mới là cải thiện theo chỉ tiêu đó.
8. **Không biến thiếu sót thành lời quảng bá.** Thiếu đo sâu là điều kiện nghiên cứu; không tự tạo ra tính mới. Đóng góp cần nằm ở phương pháp, bộ kiểm tra, sản phẩm hoặc phát hiện cụ thể.

## 4 Các cụm nên sửa theo ngữ cảnh

| Cách viết dễ gây khó hiểu hoặc chủ quan | Cách viết rõ hơn |
|---|---|
| Chuỗi chứng cứ nhiều tầng củng cố đóng góp | Các mẫu giả lập kiểm tra phương pháp; trường hợp Phú Yên đánh giá thay đổi trên dữ liệu sự kiện |
| Hiệu quả tối ưu vượt trội | RMSE giảm từ … xuống … trong đối chứng … |
| Dữ liệu có provenance | Dữ liệu được xác định rõ nguồn và các bước xử lý |
| Kết quả đã được kiểm chứng toàn diện | Nêu chính xác phép kiểm tra đã đạt và dữ liệu dùng đánh giá |
| Nâng cấp thuật toán BG_Flood | Nêu mô-đun và bản triển khai thực sự được sửa; chỉ dùng cách gọi rộng nếu đã chứng minh đúng phạm vi |
| Hạ sàn để bảo đảm hợp lý vật lý | Giới hạn mức hạ theo ngưỡng đặt trong cấu hình; tính phù hợp thực địa cần căn cứ riêng |
| Tác giả đã cố gắng qua nhiều phiên bản | Bỏ khỏi kết quả; lịch sử kỹ thuật cần thiết đặt ở phụ lục |
| Kết quả có ý nghĩa to lớn với đời sống | Bản đồ xác định vùng ngập sâu trong kịch bản, hỗ trợ lựa chọn vị trí cần khảo sát |

Đây là quy ước cho nghiên cứu cụ thể, không phải danh sách cấm thuật ngữ. Khi viết bảng cấu hình, mã nguồn hoặc trích nguyên tên biến, giữ nguyên tên kỹ thuật để có thể đối chiếu.
