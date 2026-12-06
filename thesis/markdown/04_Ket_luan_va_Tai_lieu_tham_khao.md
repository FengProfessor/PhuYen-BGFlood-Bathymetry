# Kết luận và kiến nghị

## 1. Kết luận

Đồ án đã xây dựng và áp dụng thử nghiệm quy trình tích hợp dữ liệu mở GIS 30 m, hiệu chỉnh hạ thấp đáy sông có ràng buộc an toàn trên DEM, mô phỏng thủy động lực hai chiều trên GPU bằng mô hình BG_Flood và đóng gói Cơ sở dữ liệu địa lý cho đợt lũ ngày 26–30/11/2021 tại hạ lưu sông Ba – tỉnh Phú Yên với năm kết quả chính:

Thứ nhất, chuẩn hóa bộ dữ liệu mở GIS 30 m về cùng hệ tọa độ WGS 84 / UTM múi 49 Bắc (EPSG:32649, cao độ EGM2008, khung bao 63 × 63 km, đồng bộ quy ước tâm ô lưới 30 m giữa GeoTIFF và BG_Flood) gồm Copernicus DEM, độ dốc, HAND 30 m, mạng sông HydroRIVERS – đập Đồng Cam, ESA WorldCover 2021, nhám Manning, thấm tham chiếu IL/CL, mặt nước WF, mưa ERA5 hiệu chỉnh ×2,0 (344,71 mm; 1.368,15 triệu m³/105h), lưu lượng 4 cửa sông (1.710,88 triệu m³), ảnh Sentinel-1A SAR tự xử lý và số liệu thực địa sưu tầm.

Thứ hai, quy trình đào mặt cắt lòng máng hình cosin cho 41 đoạn sông lớn phạm vi B1 (102,82 km; 10,17 triệu m³ ước lượng cận dưới từ biến thể HydroMT dùng Q_mean) ghép 66 ô cầu cống (0,031 triệu m³), chặn sàn cao độ −3,50 m và giữ nguyên cao độ DEM gốc tại 187 ô khu vực đập Đồng Cam đạt tổng thể tích đào 10,20 triệu m³. Trên kênh mẫu đồng thể tích, mặt cắt cosin giảm 54,33% RMSE độ sâu (IoU 0,75) và khóa ngưỡng tràn giảm 60,28% sai số; trong thực nghiệm Phú Yên (913.522 bước CFL, thoát biên mở ~2,98%), CENTRAL tăng +9,07% lưu lượng đơn vị trung bình lòng dẫn (6,175 lên 6,735 m²/s), hạ mực nước sông trung bình 0,106 m và giảm 4,99 km² ngập tràn bãi.

Thứ ba, chuỗi 35 mốc mô phỏng (3–105 giờ) phản ánh bốn giai đoạn truyền lũ ra đồng bằng Tuy Hòa, mở rộng vùng ngập đất liền từ 16,17 lên 540,14 km² (1.226,27 triệu m³ nước). Tại mốc 102 giờ, kết quả cho thấy chênh lệch lưu lượng đơn vị q gần 15 lần giữa lòng sông (6,735 m²/s; trung vị vận tốc 0,90 m/s) và đồng bằng ứ đọng (0,451 m²/s; trung vị 0,03 m/s; sâu trung bình 2,47 m), đồng thời thành lập bản đồ phân cấp 6 cấp độ sâu ngập 30 m (537,44 km² ở BASE; 532,45 km² ở CENTRAL) kèm trường vận tốc và lưu lượng đơn vị hạ lưu.

Thứ tư, kết quả kiểm chứng đa nguồn tại mốc 102 giờ (trên nhánh lũ lên, khi chưa hiệu chỉnh tham số bằng số liệu thực đo) cho thấy sự phù hợp bước đầu về xu thế phân bố ngập không gian. Đối chiếu Sentinel-1A SAR cho kết quả tương đương giữa BASE và CENTRAL (CSI gốc 38,55% và 38,27%; sau lọc 105,54 km² bóng núi bằng HAND ≤ 15 m đạt 42,93% và 42,63% trên toàn miền, 47,79% và 47,48% trong đới địa hình thấp, Precision 62,85% và 62,91%). Đối chiếu thực địa sưu tầm giữ đúng thứ tự diện tích ngập ở cả 4 địa phương đồng bằng Tuy Hòa [2] (275,58 và 270,93 so với 310,22 km²) và phản ánh xu thế hạ dốc mặt nước dọc 20 bản ghi (17 tọa độ duy nhất) vết lũ sông Ba [1] (19 điểm đồng bằng: Bias −2,52 m, RMSE 2,63 m trước đỉnh xả, R = 0,984; R = 0,983 trên 16 tọa độ duy nhất).

Thứ năm, toàn bộ dữ liệu đầu vào, kết quả mô phỏng và kiểm chứng được tổ chức vào tệp Cơ sở dữ liệu địa lý GeoPackage (PhuYen_Flood_BGFlood_2021.gpkg, 388,0 KB; 8 chỉ mục R-tree, 3 quan hệ liên bảng, 4 SQL Views, ISO 19115) liên kết theo đường dẫn tương đối với 19 GeoTIFF 30 m DEFLATE (102,71 MB) trong dự án QGIS 3.44 (PhuYen_Flood_BGFlood_2021.qgz, 43,4 KB; tổng 103,13 MB). Kiểm tra kỹ thuật xác nhận 31/31 lớp và 4/4 Views mở hợp lệ trên hệ WGS 84 / UTM 49N (EPSG:32649), 0 lỗi hình học, 0 NoData trên 16 lớp mô phỏng, đồng bộ quy ước tâm ô 30 m và hỗ trợ thực thi trực tiếp các truy vấn SQL, ST_Within, ST_Intersects theo huyện, đoạn sông và vết lũ.

## 2. Kiến nghị hướng phát triển

Trên cơ sở đánh giá các nguồn bất định của mô hình và yêu cầu ứng dụng thực tiễn, đồ án kiến nghị bốn hướng phát triển tiếp theo:

Một là, bổ sung mặt cắt đo sâu sông Ba, Bàn Thạch kết hợp DEM tỷ lệ 1:10.000–1:2.000; tách nhám lòng kênh hở (0,033 s/m^1/3) khỏi vùng nhân đồng bằng ×1,5, hiệu chỉnh lớp thấm IL/CL lũ đầu mùa và tích hợp mưa ra-đa, trạm mặt đất cùng lưu lượng thực đo tại Củng Sơn, Phú Lâm.

Hai là, kéo dài mô phỏng vượt 120–144 giờ để bao quát đỉnh xả cực đại và pha lũ rút; tích hợp triều biến thiên theo giờ tại cửa Đà Diễn – Đà Nông, cống qua Quốc lộ 1A – đường sắt – nội thị Tuy Hòa và hiệu chỉnh đồng bộ mốc cao độ đứng EGM2008 với hệ Quốc gia Hòn Dấu.

Ba là, khai thác tốc độ GPU để mô phỏng thêm kịch bản mưa thiết kế, tổ hợp xả liên hồ và triều vào cùng cấu trúc GeoDatabase 30 m, từng bước tạo bộ dữ liệu mô phỏng phục vụ thử nghiệm mô hình học máy kết hợp dữ liệu không gian (GeoAI) ước tính nhanh diện tích ngập.

Bốn là, sau khi mô hình được hiệu chỉnh bổ sung bằng số liệu thực đo, nghiên cứu xuất bản kho GeoDatabase OGC GeoPackage và thư viện kịch bản lên WebGIS nhằm cung cấp thông tin tham khảo về phạm vi và độ sâu ngập theo các cấp xả liên hồ chứa.

# Tài liệu tham khảo

- **[1]** Lương Hữu Dũng, Lê Quốc Huy, Phan Văn Thành, Văn Thị Hằng, Trần Thanh Thủy và Nguyễn Văn Đại, “Ứng dụng mô hình HEC-RAS mô phỏng ngập lụt cho hạ lưu sông Ba,” *Tạp chí Khoa học Biến đổi khí hậu,* số 30, pp. 65–76, 2024. doi: 10.55659/2525-2496/30.99719. [Trực tuyến]. Available: [https://jccs.vn/index.php/imhems/article/view/34/21](https://jccs.vn/index.php/imhems/article/view/34/21) [Đã truy cập: 26/11/2026].

- **[2]** Lê Đức Hạnh, Hoàng Thanh Sơn, Tống Phúc Tuấn, Bùi Anh Tuấn, Vũ Hải Đăng, Nguyễn Thị Hải Yến và Trịnh Việt Nga, “Ứng dụng công nghệ viễn thám, RTK, GIS thành lập bản đồ ngập lũ đồng bằng Tuy Hòa – tỉnh Phú Yên,” *Tạp chí Khí tượng Thủy văn,* số 740, pp. 36–45, 2022. doi: 10.36335/VNJHM.2022(740).36-45. [Trực tuyến]. Available: [http://tapchikttv.vn/article/3254](http://tapchikttv.vn/article/3254) [Đã truy cập: 26/11/2026].

- **[3]** UBND tỉnh Phú Yên & Ban Chỉ huy PCTT–TKCN tỉnh Phú Yên, “Phú Yên khẩn trương khắc phục hậu quả mưa lũ (Báo cáo công tác ứng phó mưa lũ đợt 26–30/11/2021 gửi Văn phòng Chính phủ và Ban Chỉ đạo Quốc gia về Phòng, chống thiên tai),” Báo Nông nghiệp và Môi trường (công bố ngày 01/12/2021), 2021. [Trực tuyến]. Available: [https://nongnghiepmoitruong.vn/phu-yen-khan-truong-khac-phuc-hau-qua-mua-lu-d309394.html](https://nongnghiepmoitruong.vn/phu-yen-khan-truong-khac-phuc-hau-qua-mua-lu-d309394.html) [Đã truy cập: 26/11/2026].

- **[4]** EO4GEO & Friedrich-Schiller-Universität Jena, “SAR Data for Flood Mapping: Radar Backscatter, Specular Reflection and Thresholding,” EO4GEO Open-Access Remote Sensing Lecture Series, 2021. [Trực tuyến]. Available: [https://eo4geocourses.github.io/FSU-Jena_SAR-Data-for-Flood-Mapping/](https://eo4geocourses.github.io/FSU-Jena_SAR-Data-for-Flood-Mapping/) [Đã truy cập: 26/11/2026].

- **[5]** Nguyễn Quang Bình, “Xây dựng bản đồ ngập lụt dựa trên ảnh viễn thám Sentinel-1 và mô hình số hóa độ cao SRTM cho tỉnh Bình Định,” *Tạp chí Khoa học và Công nghệ – Đại học Đà Nẵng,* tập 5, số 126, Quyển 1, pp. 1–5, 2018. [Trực tuyến]. Available: [https://jst-ud.vn/jst-ud/article/view/460/460](https://jst-ud.vn/jst-ud/article/view/460/460) [Đã truy cập: 26/11/2026].

- **[6]** O. Delestre, C. Lucas, P.-A. Ksinant, F. Darboux, C. Laguerre, T.-N.-T. Vo, F. James và S. Cordier, “SWASHES: A compilation of shallow water analytic solutions for hydraulic and environmental studies,” *International Journal for Numerical Methods in Fluids,* tập 72, số 3, pp. 269–300, 2013. doi: 10.1002/fld.3741. [Trực tuyến]. Available: [https://arxiv.org/pdf/1110.0288](https://arxiv.org/pdf/1110.0288) [Đã truy cập: 26/11/2026].

- **[7]** S. Linke, B. Lehner, C. Ouellet Dallaire, J. Ariwi, G. Grill, M. Anand, P. Beames, V. Burchard-Levine, S. Maxwell, H. Moidu, F. F. Tan và M. Thieme, “Global hydro-environmental sub-basin and river reach characteristics at high spatial resolution,” *Scientific Data,* tập 6, số 1, p. 283, 2019. doi: 10.1038/s41597-019-0300-6. [Trực tuyến]. Available: [https://www.nature.com/articles/s41597-019-0300-6.pdf](https://www.nature.com/articles/s41597-019-0300-6.pdf) [Đã truy cập: 26/11/2026].

- **[8]** M. Nguyen, M. D. Wilson, E. M. Lane, J. Brasington và R. A. Pearson, “Quantifying uncertainty in flood predictions due to river bathymetry estimation,” *Hydrology and Earth System Sciences,* tập 30, số 1, pp. 183–203, 2026. doi: 10.5194/hess-30-183-2026. [Trực tuyến]. Available: [https://hess.copernicus.org/articles/30/183/2026/hess-30-183-2026.pdf](https://hess.copernicus.org/articles/30/183/2026/hess-30-183-2026.pdf) [Đã truy cập: 26/11/2026].

- **[9]** European Space Agency (ESA Copernicus), “Sentinel-1 SAR Mission & C-Band Instrument Technical Overview,” Copernicus SentiWiki Official Documentation, 2024. [Trực tuyến]. Available: [https://sentiwiki.copernicus.eu/web/s1-mission](https://sentiwiki.copernicus.eu/web/s1-mission) [Đã truy cập: 26/11/2026].

- **[10]** L. Hawker, J. Neal, J. Savage, T. Kirkpatrick, R. Lord, Y. Zylberberg, A. Groeger, T. D. Thuy, S. Fox, F. Agyemang và P. K. Nam, “Assessing LISFLOOD-FP with the next-generation digital elevation model FABDEM using household survey and remote sensing data in the Central Highlands of Vietnam,” *Natural Hazards and Earth System Sciences,* tập 24, số 2, pp. 539–566, 2024. doi: 10.5194/nhess-24-539-2024. [Trực tuyến]. Available: [https://nhess.copernicus.org/articles/24/539/2024/nhess-24-539-2024.pdf](https://nhess.copernicus.org/articles/24/539/2024/nhess-24-539-2024.pdf) [Đã truy cập: 26/11/2026].

- **[11]** Nguyễn Thị Minh Tâm, Trịnh Đình Lai, Trịnh Công Tý và Đỗ Anh Đức, “Ứng dụng mô hình MIKE FLOOD xây dựng bản đồ ngập lụt có xét sự thay đổi của thảm phủ, lưu vực sông Nhật Lệ,” *Tạp chí Khoa học Công nghệ Xây dựng,* tập 17, số 3V, pp. 138–151, 2023. doi: 10.31814/stce.huce2023-17(3V)-11. [Trực tuyến]. Available: [https://stce.huce.edu.vn/index.php/vn/article/view/2697/1384](https://stce.huce.edu.vn/index.php/vn/article/view/2697/1384) [Đã truy cập: 26/11/2026].

- **[12]** C. Bosserelle, E. M. Lane, A. Harang (NIWA), “BG-Flood: A GPU adaptive, open-source, general inundation hazard model (Official GitHub Repository & Technical Wiki Manual),” NIWA Open-Source GitHub Repository & Technical Wiki Manual, 2022. [Trực tuyến]. Available: [https://github.com/CyprienBosserelle/BG_Flood/wiki/Manual](https://github.com/CyprienBosserelle/BG_Flood/wiki/Manual) [Đã truy cập: 26/11/2026].

- **[13]** Võ Quốc Tuấn, Đặng Hoàng Khải, Huỳnh Thị Kim Nhân và Nguyễn Thiên Hoa, “Phát triển thuật toán giám sát lũ lụt vùng Đồng bằng sông Cửu Long dựa vào nền tảng Google Earth Engine,” *Tạp chí Khoa học Trường Đại học Cần Thơ,* tập 54, số 9A, pp. 29–36, 2018. doi: 10.22144/ctu.jvn.2018.157. [Trực tuyến]. Available: [https://ctujsvn.ctu.edu.vn/index.php/ctujsvn/article/view/3064/755](https://ctujsvn.ctu.edu.vn/index.php/ctujsvn/article/view/3064/755) [Đã truy cập: 26/11/2026].

- **[14]** Lưu Thị Diệu Chinh, Dương Đình Nam, Trịnh Đình Lai và Bùi Duy Quỳnh, “Nghiên cứu xây dựng bản đồ hiểm họa lũ lụt sử dụng vết lũ lịch sử và mô hình độ cao số,” *Tạp chí Khoa học Công nghệ Xây dựng,* tập 15, số 3V, pp. 152–164, 2021. doi: 10.31814/stce.nuce2021-15(3V)-13. [Trực tuyến]. Available: [https://stce.huce.edu.vn/index.php/vn/article/view/1916/1048](https://stce.huce.edu.vn/index.php/vn/article/view/1916/1048) [Đã truy cập: 26/11/2026].

- **[15]** G. Donchyts, H. Winsemius, J. Schellekens, T. Erickson, H. Gao, H. Savenije, N. van de Giesen (Deltares / GEE Community Catalog), “Global 30m Height Above the Nearest Drainage (HAND) – Awesome GEE Community Catalog,” Deltares & Awesome GEE Community Catalog (Geophysical Research Abstracts, Vol. 18, EGU2016-17445-3), 2016. [Trực tuyến]. Available: [https://gee-community-catalog.org/projects/hand/](https://gee-community-catalog.org/projects/hand/) [Đã truy cập: 26/11/2026].

- **[16]** QGIS Project – Open Source Geospatial Foundation (OSGeo), “QGIS 3.44 Desktop User Guide: Working with Projections, Raster/Vector Data, GeoPackage (OGC), Relations and DB Manager SQL Views,” QGIS 3.44 LTR Official Documentation (OSGeo), 2025. [Trực tuyến]. Available: [https://docs.qgis.org/3.44/en/docs/user_manual/](https://docs.qgis.org/3.44/en/docs/user_manual/) [Đã truy cập: 26/11/2026].

- **[17]** D. Zanaga, R. Van De Kerchove và cộng sự (ESA WorldCover Consortium), “ESA WorldCover 10 m 2021 v200 Dataset & Product User Manual,” Zenodo Open-Access Repository, DOI: 10.5281/zenodo.7254221, 2022. [Trực tuyến]. Available: [https://zenodo.org/records/7254221](https://zenodo.org/records/7254221) [Đã truy cập: 26/11/2026].

- **[18]** Copernicus Programme & Open Data Registry, “Copernicus Digital Elevation Model (GLO-30) Public Dataset Technical Readme,” European Space Agency / Sinergise Open Data Documentation, 2022. [Trực tuyến]. Available: [https://copernicus-dem-30m.s3.amazonaws.com/readme.html](https://copernicus-dem-30m.s3.amazonaws.com/readme.html) [Đã truy cập: 26/11/2026].

- **[19]** Deltares Open-Source Software Team, “HydroMT River Bathymetry Process Module (hydromt/model/processes/rivers.py),” Deltares Official Open-Source GitHub Repository, 2024. [Trực tuyến]. Available: [https://github.com/Deltares/hydromt/blob/main/hydromt/model/processes/rivers.py](https://github.com/Deltares/hydromt/blob/main/hydromt/model/processes/rivers.py) [Đã truy cập: 26/11/2026].

- **[20]** H. Hersbach, B. Bell và cộng sự (ECMWF / Copernicus Climate Change Service), “ERA5 Hourly – ECMWF Atmospheric Reanalysis Dataset Documentation,” Copernicus C3S / Earth Engine Open Data Catalog (DOI gốc: 10.1002/qj.3803), 2020. [Trực tuyến]. Available: [https://developers.google.com/earth-engine/datasets/catalog/ECMWF_ERA5_HOURLY](https://developers.google.com/earth-engine/datasets/catalog/ECMWF_ERA5_HOURLY) [Đã truy cập: 26/11/2026].

- **[21]** M. Cucchi, G. P. Weedon, A. Amici, N. Bellouin, S. Lange, H. Müller Schmied, H. Hersbach và C. Buontempo, “WFDE5: bias-adjusted ERA5 reanalysis data for impact studies,” *Earth System Science Data,* tập 12, số 3, pp. 2097–2120, 2020. doi: 10.5194/essd-12-2097-2020. [Trực tuyến]. Available: [https://essd.copernicus.org/articles/12/2097/2020/essd-12-2097-2020.pdf](https://essd.copernicus.org/articles/12/2097/2020/essd-12-2097-2020.pdf) [Đã truy cập: 26/11/2026].

- **[22]** Thủ tướng Chính phủ, “Quyết định số 878/QĐ-TTg ngày 18/07/2018 ban hành Quy trình vận hành liên hồ chứa trên lưu vực sông Ba,” Cổng Thông tin điện tử Chính phủ, Hà Nội, 2018. [Trực tuyến]. Available: [https://datafiles.chinhphu.vn/cpp/files/vbpq/2018/07/878-qd-ttg.signed.pdf](https://datafiles.chinhphu.vn/cpp/files/vbpq/2018/07/878-qd-ttg.signed.pdf) [Đã truy cập: 26/11/2026].

- **[23]** Ban Chỉ đạo Quốc gia về Phòng, chống thiên tai, “Đặc điểm Thiên tai Việt Nam năm 2021,” Tổng cục Phòng, chống thiên tai – Bộ Nông nghiệp và Phát triển nông thôn, Hà Nội, 2022. [Trực tuyến]. Available: [https://chinhsach.dmptc.gov.vn/Uploads/Thu%20vien%20tai%20lieu/Tai%20lieu%20truyen%20thong/Thien%20tai%20Viet%20Nam%202021%20fix%203.pdf](https://chinhsach.dmptc.gov.vn/Uploads/Thu%20vien%20tai%20lieu/Tai%20lieu%20truyen%20thong/Thien%20tai%20Viet%20Nam%202021%20fix%203.pdf) [Đã truy cập: 26/11/2026].

- **[24]** Nguyễn Bách Tùng, Đặng Đình Đức, Trần Ngọc Anh và Trần Thanh Tùng, “Mô phỏng ngập lụt khu vực sông Kỳ Lộ, tỉnh Phú Yên dưới tác động của biến đổi khí hậu và nước biển dâng,” *Tạp chí Khoa học ĐHQGHN: Các Khoa học Trái đất và Môi trường,* tập 37, số 4, pp. 80–89, 2021. doi: 10.25073/2588-1094/vnuees.4695. [Trực tuyến]. Available: [https://js.vnu.edu.vn/EES/article/view/4695](https://js.vnu.edu.vn/EES/article/view/4695) [Đã truy cập: 26/11/2026].
