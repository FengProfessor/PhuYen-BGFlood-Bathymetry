# Mẫu viết lại các đoạn trong đồ án

Các mẫu dưới đây sửa trực tiếp những cách diễn đạt đang có trong bản đồ án ngày 20/11/2026. Mỗi mẫu giữ phạm vi số liệu, phân biệt kết quả giả lập với kết quả Phú Yên và ưu tiên cách giải thích dễ hiểu. Đây là bản đề xuất để biên tập, chưa áp dụng vào Word.

Số đoạn là chỉ số trong bản trích xuất nội bộ, không phải số trang. Phần “Trích bản hiện tại” chỉ lấy câu đầu của đoạn để nhận diện; nguyên đoạn được lưu trong tệp manifest đi kèm.

## 1 Đặt vấn đề nghiên cứu thay cho lịch sử phiên bản

**Vị trí đề xuất:** Mở đầu; lịch sử chi tiết chuyển xuống Phụ lục C.

**Vấn đề:** Mở đầu cần cho biết vấn đề phải giải quyết. Số phiên bản và những lần chạy chưa đạt không thay thế câu hỏi nghiên cứu.

**Trích bản hiện tại:**

> Đoạn 270: Dự án Phú Yên trải qua nhiều cấu hình trước khi có bộ kết quả V48–V49 đang được phân tích.

> Đoạn 444: Quá trình phát triển được trình bày theo các mốc có hồ sơ về vấn đề, phương án xử lý và kết quả kiểm tra.

**Đề xuất thay bằng:**

Dữ liệu địa hình ảnh hưởng trực tiếp đến đường đi và độ sâu của nước trong mô phỏng ngập. Khi điều chỉnh DEM, cần xác định rõ vùng được thay đổi, giới hạn mức hạ địa hình và giữ nguyên các khu vực cần bảo vệ. Nghiên cứu này xây dựng quy trình hiệu chỉnh DEM theo các yêu cầu đó và so sánh kết quả mô phỏng trước, sau hiệu chỉnh. Các phép kiểm tra dữ liệu và mô hình được thực hiện để phân biệt sai lệch trong quá trình tính toán với thay đổi do địa hình.

**Lưu ý khi ghép vào đồ án:** Dẫn tài liệu về vai trò DEM trong tổng quan, chẳng hạn QT1. Các mốc V38–V49 vẫn được lưu trong bảng lịch sử ở phụ lục; không đếm số lần thử thành số đóng góp.

## 2 Giải thích cao độ và độ sâu bằng đối tượng cụ thể

**Vị trí đề xuất:** Cơ sở lý thuyết, trước công thức độ sâu.

**Vấn đề:** Tên biến và từ “cao trình” xuất hiện trước khi người đọc hiểu đại lượng.

**Trích bản hiện tại:**

> Đoạn 306: Ba trường cơ bản trong đầu ra đang dùng là h, zs và zb.

**Đề xuất thay bằng:**

Độ sâu nước là khoảng cách thẳng đứng từ mặt đất hoặc đáy sông đến mặt nước tại vị trí có nước. Để tính khoảng cách này, mô hình sử dụng độ cao mặt nước và độ cao địa hình so với cùng một mốc quy chiếu. Trong đồ án, hai đại lượng được ký hiệu lần lượt là η và z; độ sâu nước được ký hiệu là h. Tại ô có nước, h = η − z. Độ cao địa hình có thể mang giá trị âm khi nằm dưới mốc quy chiếu, còn độ sâu nước là đại lượng không âm. Vì vậy, không thay các giá trị độ cao âm bằng 0 chỉ vì chúng mang dấu âm.

**Lưu ý khi ghép vào đồ án:** Bảng ký hiệu ghi η tương ứng zs, z tương ứng zb và h tương ứng h trong tệp đầu ra. Không tự nhận mốc độ cao là mực nước biển hoặc Hòn Dấu.

## 3 Giải thích nước sâu hơn dù mặt nước thấp hơn

**Vị trí đề xuất:** Cơ sở lý thuyết hoặc đoạn giải thích kết quả.

**Vấn đề:** “Đồng nhất thức” và “miền thống kê” làm nặng một quan hệ có thể giải thích trực tiếp.

**Trích bản hiện tại:**

> Đoạn 308: Theo đồng nhất thức trên, khi cao trình đáy giảm 0,65 m và cao trình mặt nước giảm 0,11 m, độ sâu vẫn tăng khoảng 0,54 m.

**Đề xuất thay bằng:**

Nếu đáy được hạ nhiều hơn mức giảm của mặt nước thì độ sâu nước vẫn tăng. Chẳng hạn, khi đáy thấp hơn 0,65 m và mặt nước thấp hơn 0,11 m, độ sâu tăng khoảng 0,54 m. Do đó, độ sâu tăng trong vùng hạ đáy không đồng nghĩa nước lũ dâng cao hơn trên khu vực đất xung quanh. Khi so sánh hai DEM, cần xem xét đồng thời độ sâu, mực nước và diện tích ngập, đồng thời xác định riêng vùng trong sông và vùng đất bị ngập.

**Lưu ý khi ghép vào đồ án:** Các số làm tròn ở đây chỉ minh họa quan hệ giữa ba đại lượng. Đoạn kết quả định lượng sử dụng giá trị và tập ô xác định ở mẫu 9.

## 4 Xác định đúng phạm vi sửa mô hình

**Vị trí đề xuất:** Phương pháp, phần triển khai và kiểm tra mô hình.

**Vấn đề:** Danh sách mô-đun khiến người đọc khó nhận ra phần nào thực sự là đóng góp.

**Trích bản hiện tại:**

> Đoạn 327: Trong hồ sơ Phú Yên, đường thực thi được ghi nhận ở runtime Python với các mô-đun forcing.py, read_input.py, mesh.py và write_output.py.

> Đoạn 328: Phần sửa số của nghiên cứu tập trung vào điều kiện biên và gradient trong runtime Python/CuPy của dự án.

**Đề xuất thay bằng:**

Phần mô phỏng của dự án sử dụng bản triển khai bằng Python/CuPy, được phân biệt với mã C++/CUDA của BG_Flood chính thức. Các sửa đổi trong đồ án tập trung vào xử lý dữ liệu đầu vào và một số phép tính trong bản triển khai của dự án. Chúng được đánh giá bằng các bài kiểm tra tương ứng, gồm nước tĩnh, nguồn nước, miền kín và đối chiếu kết quả tính trên CPU và GPU. Phạm vi này không bao gồm đề xuất hệ phương trình hoặc sơ đồ thông lượng mới.

**Lưu ý khi ghép vào đồ án:** Giữ các nguồn kỹ thuật và hồ sơ kiểm thử đang có trong đồ án. Bảng chi tiết nêu rõ bản sửa nào đã được kiểm tra bằng phép thử nào; kết quả R3 không thay thế kiểm định lần mô phỏng Phú Yên dùng bản khác.

## 5 Mô tả thiết kế đối chứng đã sử dụng

**Vị trí đề xuất:** Phương pháp, thiết kế so sánh BASE và CENTRAL.

**Vấn đề:** “Nên khóa” là chỉ dẫn cho người chạy, không phải mô tả thí nghiệm. Cũng cần nêu đúng thành phần DEM đã thay đổi.

**Trích bản hiện tại:**

> Đoạn 529: Đối với cặp đối chứng, nên khóa cùng runtime, forcing, nhám, thấm, điều kiện đầu và biên.

> Đoạn 773: Thực nghiệm chính sử dụng V48_FORMAL_BASE_R1.nc và V49_Method1_ScopeB1_CENTRAL.nc.

**Đề xuất thay bằng:**

Hai phương án Phú Yên được so sánh trên cùng lưới và tại các thời điểm đầu ra tương ứng. Theo cấu hình đã đối chiếu, các thiết lập ngoài địa hình và tên tệp đầu ra được giữ như nhau. Phương án BASE sử dụng DEM nền; phương án CENTRAL kết hợp hiệu chỉnh cục bộ tại 66 ô với hiệu chỉnh trên 41 đoạn sông thuộc phạm vi B1. Vì bộ kết quả không có phương án chỉ hiệu chỉnh 66 ô, chênh lệch BASE–CENTRAL được dùng để đánh giá tác động của tổ hợp thay đổi địa hình này.

**Lưu ý khi ghép vào đồ án:** Câu “theo cấu hình đã đối chiếu” giữ đúng mức xác nhận hiện có. Không biến việc khớp cấu hình thành khẳng định đã kiểm chứng độc lập mọi điều kiện thực thi.

## 6 Mô tả đầu vào và đầu ra thuật toán DEM

**Vị trí đề xuất:** Phương pháp, hiệu chỉnh DEM.

**Vấn đề:** Các từ “lưới cao trình”, “proxy”, “raster” và “hồ sơ” được xếp liền nhau làm khó theo dõi.

**Trích bản hiện tại:**

> Đoạn 564: Bài toán đặt ra là tạo DEM mới từ DEM gốc và thông tin mạng sông trong điều kiện thiếu đo sâu.

> Đoạn 566: Các yêu cầu này phản ánh bài học của các phiên bản trước.

**Đề xuất thay bằng:**

Quy trình tạo DEM hiệu chỉnh từ DEM ban đầu và thông tin về mạng sông trong điều kiện thiếu số liệu đo đáy. Đường tim sông và vùng mặt nước được dùng để xác định phạm vi hiệu chỉnh. Bề rộng, độ dốc và giá trị lưu lượng đại diện được dùng trong bước ước tính đặc trưng hình học của từng đoạn. Mức hạ được phân bố vào các ô nằm trong phạm vi đã chọn, có giới hạn và có vùng bảo vệ. Kết quả gồm DEM mới và lớp dữ liệu ghi mức thay đổi tại từng ô, phục vụ kiểm tra trước khi mô phỏng.

**Lưu ý khi ghép vào đồ án:** Phần công thức tiếp theo phải nêu rõ ý nghĩa lưu lượng đại diện và sự khác biệt Qmean–Qbf. Không gọi độ sâu ước tính là độ sâu đo được.

## 7 Giải thích giới hạn hạ địa hình

**Vị trí đề xuất:** Phương pháp, ràng buộc của thuật toán.

**Vấn đề:** “Sàn”, “bất biến” và “ràng buộc vận hành” cần được chuyển thành quy tắc có thể hình dung.

**Trích bản hiện tại:**

> Đoạn 646: Cấu hình Method1 đặt zfloor = −3,50 m, cao hơn ngưỡng minmask = −4,00 m của cấu hình đang dùng.

> Đoạn 649: Với δzraw không âm, biểu thức cho thấy lượng hạ hiệu dụng không âm và không vượt đề nghị.

**Đề xuất thay bằng:**

Thuật toán đặt mức −3,50 m làm giới hạn thấp nhất cho phép khi hạ địa hình. Ô có độ cao ban đầu nằm trên mức này chỉ được hạ đến giới hạn; ô vốn nằm dưới giới hạn được giữ nguyên. Quy tắc vì vậy không nâng địa hình tại các ô đã thấp. Đây là ngưỡng đặt trong cấu hình, không phải độ cao đáy sông được đo ngoài thực địa. Trong các raster B1 đã phân tích, ngưỡng chưa được kích hoạt, nên kết quả hiện có chưa cho thấy tác động của riêng quy tắc này đến mô phỏng ngập.

**Lưu ý khi ghép vào đồ án:** Giữ tên tham số zfloor và minmask trong bảng cấu hình. Không gọi −3,50 m là độ sâu 3,50 m; đó là giá trị độ cao theo mốc dữ liệu.

## 8 Tách kết quả nghiên cứu khỏi chi tiết kiểm tra tệp

**Vị trí đề xuất:** Phần chính giữ mô tả kiểm soát dữ liệu; chi tiết chuyển phụ lục.

**Vấn đề:** Mã băm, ZIP, kiểu float32 và tên thư mục không giúp giải thích tác động của DEM đến ngập.

**Trích bản hiện tại:**

> Đoạn 690: Sau khi có trường mức hạ, thuật toán áp dụng giới hạn sàn, ghi lại DEM và raster chênh lệch dạng float32.

> Đoạn 1108: Kiểm tra nguồn xác nhận 29 tệp runtime khớp hash; bốn bảng đối chứng tái tính từ NetCDF khớp số đã công bố; 185 tệp trong ZIP báo cáo khớp thư mục nguồn.

**Đề xuất thay bằng:**

DEM sau hiệu chỉnh được kiểm tra bằng chênh lệch với DEM ban đầu. Các chỉ tiêu kiểm tra gồm số ô thay đổi, tổng thể tích hạ địa hình và số ô trong vùng bảo vệ bị sửa. Thống kê được tính từ tệp DEM đã ghi để phản ánh đúng dữ liệu đưa vào mô phỏng. Bộ so sánh chỉ sử dụng những lần mô phỏng đã hoàn thành và đáp ứng điều kiện kiểm tra đầu ra; thông tin phiên bản, cấu hình và định danh tệp được lưu trong phụ lục để phục vụ tái lập.

**Lưu ý khi ghép vào đồ án:** Chuyển nguyên các số 29 tệp mã, 185 tệp đối chiếu, lượt chưa hoàn thành và thời gian 78,87 phút sang bảng hồ sơ tương ứng. Không xóa dấu vết loại trừ và không dùng thời gian này để kết luận tăng tốc.

## 9 Trình bày kết quả độ sâu và mực nước

**Vị trí đề xuất:** Kết quả Phú Yên, tại thời điểm khoảng 102 giờ.

**Vấn đề:** Đoạn hiện tại đúng số liệu nhưng chưa định nghĩa rõ “ô hạ đáy” và còn thiên về kiểm tra phép tính.

**Trích bản hiện tại:**

> Đoạn 851: Tại khung khoảng 102 h, độ sâu trung bình trên 17.373 ô hạ đáy tăng từ 4,68530 m ở BASE lên 5,23131 m ở CENTRAL.

> Đoạn 852: Quan hệ Δh = Δη − Δz cung cấp một kiểm tra chéo định lượng.

**Đề xuất thay bằng:**

Tại thời điểm khoảng 102 giờ, xét 17.373 ô được hạ địa hình hơn 1 cm, độ sâu nước trung bình tăng từ 4,68530 m ở phương án DEM nền lên 5,23131 m ở phương án DEM hiệu chỉnh, tương ứng tăng khoảng 0,546 m. Trong cùng tập ô, mặt nước thấp hơn trung bình 0,106 m, còn đáy thấp hơn trung bình 0,652 m. Độ sâu tăng vì mức hạ đáy lớn hơn mức giảm của mặt nước. Kết quả mô tả thay đổi trong vùng hiệu chỉnh; chưa xác định độ sâu của phương án nào gần thực tế hơn do thiếu số đo độ sâu độc lập tại các ô này.

**Lưu ý khi ghép vào đồ án:** Giữ giá trị đầy đủ trong bảng và làm tròn trong đoạn giải thích. Không dùng mức tăng độ sâu trong vùng này để kết luận mức ngập trên toàn đồng bằng tăng.

## 10 Báo cáo kết quả SAR bất lợi bằng lời trung tính

**Vị trí đề xuất:** Kết quả đối chiếu phạm vi ngập.

**Vấn đề:** Chi tiết truy vết làm loãng kết quả chính; cần giải thích chỉ tiêu bằng tiếng Việt.

**Trích bản hiện tại:**

> Đoạn 1051: Tổng TP và FN giữ nguyên vì ảnh quan trắc và mask giống nhau; tổng FP và TN cũng giữ nguyên.

> Đoạn 1053: CSI của BASE là 0,385500, còn CENTRAL là 0,382741, giảm khoảng 0,2759 điểm phần trăm.

**Đề xuất thay bằng:**

Khi đối chiếu với cùng bản đồ ngập từ ảnh SAR và cùng vùng đánh giá, CSI giảm từ 0,385500 ở phương án DEM nền xuống 0,382741 ở phương án DEM hiệu chỉnh. F1 cũng giảm từ 0,556478 xuống 0,553597. Như vậy, trong phép so sánh này, hiệu chỉnh DEM chưa làm tăng mức trùng khớp của phạm vi ngập mô phỏng với phạm vi ngập xác định từ ảnh vệ tinh. Các chỉ tiêu trên đánh giá vị trí ngập và không ngập, không trực tiếp xác định sai số độ sâu theo mét.

**Lưu ý khi ghép vào đồ án:** Công thức CSI và F1 đặt ở phương pháp. Chi tiết kiểm tra tổng TP, FP, FN, TN chuyển sang bảng hoặc phụ lục; không suy nguyên nhân CSI giảm khi chưa có đối chứng tách nguyên nhân.

## 11 Nêu điểm tích cực của mẫu nhỏ đúng phạm vi

**Vị trí đề xuất:** Kết quả đối chứng địa hình giả lập.

**Vấn đề:** Cần gọi rõ đối chứng và loại cải thiện, tránh biến “lợi thế” thành ưu thế tổng quát.

**Trích bản hiện tại:**

> Đoạn 1128: RECT_EQVOL và V49 cùng sửa 992 ô, tổng thể tích hạ khoảng 901.295,03 m³.

> Đoạn 1131: Lợi thế còn tồn tại khi giữ bằng nhau thể tích và phạm vi hiệu chỉnh, cho thấy tổng lượng hạ DEM không giải thích đầy đủ khác biệt trong mẫu này.

**Đề xuất thay bằng:**

Trong mẫu kênh giả lập, phương án V49 và đối chứng RECT_EQVOL cùng hiệu chỉnh 992 ô với tổng thể tích hạ địa hình xấp xỉ 901.295 m³. Khi lấy kết quả mô phỏng trên địa hình tham chiếu làm chuẩn, RMSE độ sâu của V49 thấp hơn 54,33% so với đối chứng cùng thể tích. Do phạm vi và tổng thể tích hạ đã được giữ tương đương, kết quả cho thấy cách phân bố độ cao trong vùng hiệu chỉnh có ảnh hưởng đến độ sâu mô phỏng. Mức giảm sai số này thuộc mẫu kênh đã khảo sát, không phải mức cải thiện độ chính xác bản đồ Phú Yên.

**Lưu ý khi ghép vào đồ án:** Giữ các chỉ tiêu mực nước, độ sâu lớn nhất và kết quả bất lợi của những đối chứng khác ở bảng/thảo luận. Không gộp mức giảm 54,33% với thí nghiệm bật/tắt bảo vệ.

## 12 Trình bày đóng góp bằng nội dung cụ thể

**Vị trí đề xuất:** Thảo luận đóng góp và Kết luận.

**Vấn đề:** Tự mô tả “chuỗi bằng chứng” chưa giúp người đọc thấy sản phẩm và phát hiện.

**Trích bản hiện tại:**

> Đoạn 1206: Đóng góp khoa học được củng cố bởi hai tầng chứng cứ.

> Đoạn 1242: Đóng góp 3: Cung cấp thiết kế đối chứng và sản phẩm bản đồ có bằng chứng định lượng.

**Đề xuất thay bằng:**

Nghiên cứu xây dựng quy trình hiệu chỉnh DEM có giới hạn phạm vi, kiểm soát mức hạ tại vùng chồng lấn và giữ nguyên các vùng bảo vệ. Bộ mẫu giả lập cho phép so sánh các cách biểu diễn địa hình khi giữ tương đương tổng thể tích hạ, qua đó đánh giá ảnh hưởng của phân bố địa hình đến kết quả mô phỏng. Với trường hợp Phú Yên, nghiên cứu thành lập bản đồ độ sâu ngập và định lượng thay đổi về độ sâu, mực nước, diện tích ngập giữa hai phương án DEM. Đối chiếu SAR chưa cho thấy phương án hiệu chỉnh cải thiện mức trùng khớp phạm vi ngập. Đóng góp thuộc phát triển quy trình và đánh giá ứng dụng; các phương trình nền tảng được kế thừa.

**Lưu ý khi ghép vào đồ án:** Phần sửa bản triển khai được trình bày thành đóng góp kỹ thuật riêng, gắn với các kiểm thử đã có. Không dùng số lượng phiên bản để nâng mức đóng góp khoa học.

## Cách áp dụng các mẫu

Không ghép nối toàn bộ 12 đoạn thành một chương. Đặt mỗi đoạn vào mục tương ứng, cập nhật dẫn chiếu và bỏ phần giải thích trùng nhau. Thuật ngữ chỉ cần định nghĩa đầy đủ ở lần đầu. Các bảng và số liệu gốc vẫn là căn cứ; đoạn văn chọn những kết quả cần giải thích thay vì đọc lại toàn bộ bảng.

Sau khi tổ chức lại cấu trúc, rà soát từng kết luận theo bốn điểm: đối chứng nào, vùng nào, thời điểm nào và dữ liệu nào hỗ trợ. Một kết quả nhỏ nhưng được mô tả chính xác có sức thuyết phục hơn một nhận định lớn không có điều kiện so sánh.
