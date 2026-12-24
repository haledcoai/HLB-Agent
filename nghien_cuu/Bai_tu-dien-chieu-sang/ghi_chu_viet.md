## Dữ liệu cần dùng

| Số liệu | Nguồn | Đúng cho |
|---|---|---|
| B6-150: 150W, điện áp vào 165-240 VAC 50/60Hz, hệ số công suất 0,8, IP40, 19.500 lm, 130 lm/W | https://denlednhaxuongcaocap.com/den-led-nha-xuong-150w/cao-cap-150w/b6-150/ (mở 23/12/2026) | Riêng B6-150; giá lấy lại từ trang khi viết |
| Công thức I = P / (√3 x U x PF), U = 380V; dòng tính toán x 1,25 dự phòng | Công thức điện 3 pha, tự tính | Tải đèn LED một nhóm, đã chia đều 3 pha |
| Ví dụ 80 x 150W = 12 kW; S = 12/0,8 = 15 kVA; I = 22,8 A; x 1,25 = 28,5 A; chọn aptomat tổng 3P 32A (nếu chọn 40A thì ghi lý do dây) | Tính bằng Python 23/12/2026 | Điện 3 pha 4 dây 380/220V, tải cân đều, PF 0,8 |
| Bảng chọn nhanh (PF 0,8, 380V): 5 kW = 9,5 A (x1,25 = 11,9 A); 10 kW = 19,0 A (23,7 A); 20 kW = 38,0 A (47,5 A); 40 kW = 76,0 A (95,0 A) | Tính bằng Python 23/12/2026 | Đèn PF 0,8; đèn PF 0,95 trở lên thì dòng nhỏ hơn, ghi rõ |
| Giá tủ tham khảo (không phải giá HLB): 50A LS 5.540.000; 60A LS 5.720.000; 75A PLC Siemens Logo 12.500.000; 3P 100A 12.870.000 | https://saphaco.com/danh-muc-san-pham/tu-dien/tu-dien-chieu-sang/ (mở 23/12/2026) | Từng sản phẩm, hãng thiết bị bên trong khác nhau; viết "khoảng 5,5 đến 12,9 triệu" |
| Tủ 100A ZALAA 1200x600x350x1,2mm kèm giá đỡ, IP54: 7.500.000 (giá thị trường ghi 10.200.000) | https://www.zalaa.vn/tu-dien-chieu-sang-100a-zalaa-1200x600x350mm | Một mẫu OEM; không dẫn tên website |
| Thiết bị bên trong tủ PLC 63A tham khảo: MCCB 2P 63A 18kA, 2 MCB ngõ ra, 2 contactor 3P 65A 220VAC, PLC LOGO 230RC | https://www.tudiensaigon.com/ (nhãn tủ chiếu sáng, mở 23/12/2026) | Một mẫu cụ thể, không suy ra cho tủ khác |
| Phân loại timer, cảm biến, PLC; dimming 0-10V, DALI; lưu ý dòng xung khởi động, MCB đường cong C, sóng hài bậc 3 trên dây trung tính, cân tải 3 pha | https://btb-electric.com/vi/tu-dien-chieu-sang-la-gi/ (tóm tắt qua WebFetch) | Ý tham khảo; số liệu cụ thể (độ lớn dòng xung) phải tra datasheet driver hoặc hãng aptomat, không tra được thì chỉ viết định tính |
| IEC 61439-1 (tổ hợp đóng cắt và điều khiển hạ áp, thay IEC 60439-1; bản mới nhất IEC 61439-1:2020) | https://webstore.iec.ch/en/publication/5457 | Tiêu chuẩn tủ điện hạ áp nói chung; chưa có trong `tieu_chuan_da_kiem.csv`, chưa tìm ra mã TCVN tương ứng: nếu dùng thì thêm dòng IEC vào file kèm nguồn, không ghi mã TCVN |
| Cấp IP theo TCVN 4255:2025 (IEC 60529:2013), Knowledge mục 6 | `tieu_chuan_da_kiem.csv` | Giải thích số IP, dùng cho vỏ tủ |
| Meanwell HLG-150H: dòng xung bật nguội 65A (425 µs, 230 VAC); tối đa 4 driver trên MCB B 16A, 7 driver trên MCB C 16A; rò dưới 0,75 mA; chịu xung L-PE 4 kV, L-L 2 kV; PF 0,95 | https://www.meanwell.com/Upload/PDF/HLG-150H/HLG-150H-SPEC.PDF (đọc 24/12/2026) | Riêng driver HLG-150H, ví dụ về driver 150W; không khẳng định B6-150 dùng driver này |
| IEC 61439-1:2020 | https://webstore.iec.ch/en/publication/32338, đã thêm vào `tieu_chuan_da_kiem.csv` 24/12/2026 | Tiêu chuẩn tủ hạ áp nói chung |

Chưa đọc được: btb-electric.com (bản lưu `serp/06` chỉ có 15 từ, đã đọc bằng WebFetch, bản tóm tắt); codienhanoi.vn, haledco.com mục tủ đèn đường (chỉ xem tiêu đề SERP, không cần cho bài). Giá thật của aptomat, contactor, timer từng hãng và độ lớn dòng khởi động driver B6-150 chưa tra.

## Link

- **Link nội bộ trong bài mới (5):**
  - "đèn LED nhà xưởng 150W" -> https://denlednhaxuongcaocap.com/den-led-nha-xuong-150w/ , ở H3 Ví dụ 80 đèn LED 150W (danh mục).
  - "cảm biến cường độ ánh sáng" -> https://denlednhaxuongcaocap.com/tu-van/cam-bien-cuong-do-anh-sang/ , ở H3 Tủ cảm biến ánh sáng (bài Tư vấn, trả 200).
  - "cách tính chiếu sáng nhà xưởng" -> https://denlednhaxuongcaocap.com/tu-van/tinh-toan-chieu-sang-nha-xuong/ , ở H2 Tính dòng điện tủ (bài Tư vấn, trả 200); dùng để nói tính số đèn trước rồi mới tính tủ.
  - "thiết kế điện công nghiệp" -> https://denlednhaxuongcaocap.com/tu-van/thiet-ke-dien-cong-nghiep/ , ở FAQ tự đấu nối (bài Tư vấn, trả 200).
  - "liên hệ HLB" -> https://denlednhaxuongcaocap.com/lien-he/ , ở CTA.
- **Link ngoài trong bài mới (0-1):** có thể link trang IEC 61439-1 (webstore.iec.ch) khi nhắc tiêu chuẩn tủ; không link trang bán tủ, không link haledco.com.
- **Link từ bài cũ về bài mới (3-4):**
  - `thiet-ke-dien-cong-nghiep` (ID 4438), mục 2.1 Cách tính toán thiết kế tủ điện: thêm câu "Với tủ cho hệ thống đèn LED, xem cách tính dòng theo số đèn" anchor "tính tủ điện chiếu sáng nhà xưởng".
  - `tinh-toan-chieu-sang-nha-xuong`: cuối bài, câu "Có số đèn rồi thì chọn tủ điều khiển ra sao" anchor "chọn tủ điện chiếu sáng nhà xưởng".
  - `cam-bien-cuong-do-anh-sang`: ở đoạn ứng dụng cảm biến, câu "Cảm biến gắn vào tủ điều khiển thế nào" anchor "tủ điều khiển chiếu sáng nhà xưởng".
  - `5-giai-phap-chieu-sang-nha-xuong-tiet-kiem-dien`: ở giải pháp bật tắt theo giờ, anchor "tủ điện chiếu sáng theo ca".

## Lưu ý khi viết

- Phạm vi chỉ nhà xưởng, nhà kho; tuyệt đối không viết đèn đường, công cộng, sân vườn, GPRS. Bài cũ đã bị chấm lỗi nếu còn mục này.
- Câu đầu bài có đúng "tủ điện chiếu sáng". Bài là lời khuyên cách chọn, tính; không bán tủ; không ghi giá HLB cho tủ.
- Dòng khởi động: không có số liệu thì chỉ viết "dòng xung lớn hơn dòng định mức trong thời gian rất ngắn", không nêu bội số. Nếu tra được datasheet driver (Meanwell, Philips Xitanium) hoặc catalog aptomat (đường cong B, C, D) thì mới nêu số; không tra được thì bỏ.
- Bảng chọn nhanh: cột công suất đèn, dòng tính toán, dòng sau dự phòng 1,25, cỡ aptomat tổng chuẩn gần nhất (10, 16, 20, 25, 32, 40, 50, 63, 80, 100 A; dòng 95A thì 100A). Ghi PF 0,8 theo B6-150, và dây dẫn phải do người thiết kế chọn theo cách đi dây và nhiệt độ.
- Ví dụ tính ghi lý do: PF 0,8 theo trang B6-150; chia 3 pha đều nên dòng mỗi pha bằng dòng tính ra; hệ số dự phòng 1,25 là thói quen thiết kế để aptomat không làm việc sát dòng định mức, không phải số theo tiêu chuẩn.
- Hệ số MF, độ rọi: không cần trong bài này.
- Mỗi ý một chỗ: IP vỏ tủ chỉ ở H2 vỏ tủ; chống rò đặt ở H3 Thiết bị bảo vệ, không nhắc ở FAQ; chống sét lan truyền chỉ ở FAQ cuối, không tra được nguồn thì bỏ câu hỏi FAQ đó.
- FAQ tự đấu nối: không viết "bắt buộc theo luật" nếu không tra được văn bản; viết lời khuyên an toàn chung.
- Không ghi mã TCVN cho tủ điện (chưa xác nhận). IEC 61439-1 chỉ ghi khi đã thêm vào `tieu_chuan_da_kiem.csv`.
- Cách chọn mẫu: model ví dụ lấy B6-150 (số bài dùng 0, bảng `loc_san_pham.py` 23/12/2026); B9-150 cũng 0 bài, dùng nếu B6 không khớp.

## Bài cũ (ID 2766)

Bỏ 9 ý:
1. Giá 18.034.000-30.120.000, 17.201.000-18.506.000, 15.072.000-16.780.000, 16.503.000-16.789.000 đồng (năm 2020, lỗi thời); thay bằng giá Saphaco, Zalaa năm 2026.
2. Tiêu chuẩn lắp ráp IEC 60439-1 (đã thay bằng bộ IEC 61439).
3. IEC 62271 (thiết bị đóng cắt trung thế), IEC 60265-1, IEC 60255 trong mục tủ công nghiệp 200-2500A: không đúng cho tủ chiếu sáng, bỏ.
4. Mục 9 "Phát biểu nào sau đây sai về tủ điện chiếu sáng?" (câu trắc nghiệm, không dùng).
5. Mục tủ GPRS 50A, tủ chiếu sáng công cộng (mục 6, 7): đèn đường, ngoài phạm vi.
6. Mục báo giá tủ điều khiển đèn đường (8.2): ngoài phạm vi.
7. Mục "Đèn chiếu sáng trong tủ điện hoạt động như thế nào" (10.4): đèn trong tủ điện, ngoài ý định chọn tủ.
8. Mục quy trình sản xuất tủ (mục 11): HLB không sản xuất tủ.
9. Mục tủ ngoài trời 1200x700x500mm (mục 1): tủ ngoài trời, bỏ; chỉ giữ khái niệm IP khi nói vỏ tủ.

Ảnh bỏ (5): media 2769 (tủ ngoài trời, đèn đường), 2771 (tủ PLC, ảnh minh họa chung), 5996 (tủ composite gắn cột đèn đường), 5994 (sơ đồ tủ công cộng), 5995 (tủ công cộng).

## Chủ đề nên viết bài riêng

- "Giá tủ điện chiếu sáng ngoài trời", "tủ điều khiển chiếu sáng đèn đường": ngoài phạm vi website, không viết.
- Cách bật tắt đèn nhà xưởng theo ca, theo cảm biến ánh sáng ngày: có thể thành bài riêng nếu bài cảm biến hiện tại (năm 2023) không phủ; chưa kiểm.
