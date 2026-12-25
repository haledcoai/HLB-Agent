## Dữ liệu cần dùng

Chưa tra từng thông số (bước nghiên cứu). Khi viết phải tự tra trước, hỏi sau; không quét được thì bỏ ý đó.

| Số liệu | Nguồn | Đúng cho |
|---|---|---|
| Bóng natri cao áp 150W, 250W, 400W: quang thông, hiệu suất, tuổi thọ, thời gian khởi động và sáng lại | Datasheet Philips MASTER SON-T PIA Plus (mã 928144709230, 928144709293, 928144709295, signify.com). Tìm kiếm ngày 25/12/2026 cho 250W E40: khoảng 33.000 lm, 127 lm/W; chưa xác nhận tuổi thọ 28.000 giờ vì đọc bảng chưa rõ | Từng công suất và từng đời bóng; không gộp cả dòng |
| Bóng metal halide 150W, 250W, 400W: quang thông, tuổi thọ, thời gian khởi động lại | Datasheet Philips MASTER HPI Plus (signify.com) | Từng công suất, từng loại đui |
| Cấp nhiệt độ bề mặt T của bộ đèn bóng theo công suất (150W, 250W có T4/T3; 400W có T3 trong catalogue Dacpol dòng HIE) | dacpol.eu trang HIE metal halide ex pendant luminaires; Proex catalogue HIE (directindustry.com). Chỉ dùng như ví dụ "công suất lớn thì cấp T thấp đi", nêu đúng cho dòng hãng đó | Chỉ dòng HIE của Dacpol; không nói cho mọi bộ đèn cao áp |
| Nhóm khí IIA, IIB, IIC và cấp T1-T6 (T4 135 độ C, T6 85 độ C) | `tieu_chuan_da_kiem.csv`: IEC 60079-0 (07/12/2026), nguồn thứ cấp engineeringtoolbox.com đã khớp bảng ngày 08/12/2026 | Chuẩn ở môi trường 40 độ C; không ghi năm IEC khi nói chung |
| Khí và hơi thường gặp theo nhóm (xăng, dung môi, hydro, axetylen) | engineeringtoolbox.com hazardous-areas; bảng nhóm khí và nhiệt độ tự bốc cháy của IEC 60079-20-1 nếu mở được. Tra từng chất khi viết bảng khu vực; chất nào không tra ra nhóm khí thì bỏ khỏi bảng | Từng chất; không gán nhóm cho "hóa chất" chung |
| Nhóm bụi IIIA, IIIB, IIIC và nhãn Ex t cho bụi | IEC 60079-0 và 60079-31 (tra webstore.iec.ch, chưa thêm vào `tieu_chuan_da_kiem.csv`); nếu không quét được thì bỏ H3 xưởng bụi, giữ một câu dẫn sang bài tiêu chuẩn | Bụi, không phải khí |
| Phân vùng (Zone 0/1/2, 20/21/22): ai xác định | `tieu_chuan_da_kiem.csv`: IEC 60079-10-1 (ed.3, 18/12/2020). Bài không tự kết luận vùng cho khách | Do chủ cơ sở hoặc kỹ sư xác định |
| HALEDCO HLEP2-150: quang thông, IP, bảo hành, kích thước, nhãn Ex ghi trên trang | Trang sản phẩm HALEDCO (`.../den-led/den-led-chong-chay-no/hlep2-150.html`, domain hãng không ghi trong bài); bài highbay đã ghi trang không thống nhất nhãn Ex (HLEP2-150 chỉ ghi "Exd II"), nên chỉ nêu đúng chữ trang ghi, không bổ sung nhóm khí, cấp T | Riêng HLEP2-150 |
| Giá bộ đèn bóng cao áp chống nổ (BCD, LSC, BAD) và LED 100-150W | Trang bán hàng hoặc trang hãng mở được ngày viết. Bài highbay đã đọc: Athaco HBCN100W-SMD 1.150.000 đồng, HBCN150W-SMD 1.550.000 đồng (chưa VAT 8%); PolyLed NP-HBCN100 2.000.000, NP-HBCN150 3.040.000. Đọc lại ngày viết, ghi theo triệu đồng một chữ số thập phân trong câu, hai mức thấp và cao | Từng model; giá HLB không có |
| Điện năng ví dụ: 6 bộ 400W (cả bộ kèm chấn lưu ước 440-460W, ghi là giả định) so LED | Công suất cả bộ lấy từ catalogue chấn lưu hoặc ghi giả định; tính bằng Python; MF theo Knowledge 8.2 (kho bụi trung bình 0,7) | Giả định, ghi rõ |
| Bảo hành, giao hàng, liên hệ | Knowledge mục 1, 1.1 | HLB |

Chưa đọc được: webstore.iec.ch (chặn, đã ghi trong `tieu_chuan_da_kiem.csv`); trang Signify chỉ đọc qua kết quả tìm kiếm, mở trực tiếp datasheet khi viết.

## Link

- **Link nội bộ trong bài mới** (đã kiểm HTTP 200 ngày 25/12/2026):
  1. https://denlednhaxuongcaocap.com/tu-van/den-chong-chay-no-250w/ , anchor "đèn chống cháy nổ 250W", H3 bộ đèn dùng bóng (một dòng 250W) hoặc H2 giữ hay thay.
  2. https://denlednhaxuongcaocap.com/tu-van/den-led-highbay-chong-chay-no/ , anchor "đèn LED highbay chống cháy nổ", H3 đèn LED công suất lớn.
  3. https://denlednhaxuongcaocap.com/tu-van/tieu-chuan-den-chong-chay-no/ , anchor "tiêu chuẩn đèn chống cháy nổ", H2 khu vực (cách đọc nhãn Ex, không giải thích lại trong bài này).
  4. https://denlednhaxuongcaocap.com/tu-van/den-chong-chay-no-la-gi/ , anchor "đèn chống cháy nổ", sapo hoặc H2 đầu (bài 3509 đang đóng vai trang chính của cụm vì website chưa có danh mục chống nổ).
  5. https://denlednhaxuongcaocap.com/den-led-nha-xuong-150w/ , anchor "đèn LED nhà xưởng 150W", H2 giữ hay thay hoặc FAQ (khu không có khí hay bụi nguy hiểm). Website HLB không có danh mục chống nổ nên chỉ 1 link danh mục. Bài đèn pha chống nổ (4018, đã kiểm 200) dùng thay link 4 nếu H3 trạm xăng cần dẫn chiếu bồn bể.
- **Link ngoài trong bài mới:** 0-1 tới văn bản tiêu chuẩn (TCVN 10888-0:2015 nếu nêu); không link hãng, không link haledco.com.
- **Link từ bài cũ về bài mới** (đề xuất, ghi vào phần C):

| Bài cũ | Câu đặt link | Anchor |
|---|---|---|
| /tu-van/den-chong-chay-no-250w/ (4098) | Đã link (đoạn thay bóng 250W); giữ anchor "đèn cao áp chống cháy nổ" | đèn cao áp chống cháy nổ |
| /tu-van/den-led-highbay-chong-chay-no/ (3821) | FAQ "Có thay bộ đèn cao áp chống nổ cũ bằng đèn highbay LED chống nổ được không?": thêm "Chọn giữ hay thay theo khu vực ở bài..." | bộ đèn cao áp chống nổ |
| /tu-van/den-chong-chay-no-la-gi/ (3509) | Đoạn phân loại theo nguồn sáng | đèn cao áp chống nổ dùng bóng natri |
| /tu-van/bang-bao-gia-den-led-chong-chay-no/ (3979) | Dòng đèn bộ cao áp trong bảng giá | bộ đèn cao áp chống cháy nổ |
| /tu-van/den-pha-chong-chay-no/ (4018) | Đoạn thay đèn pha dùng bóng | thay bộ đèn cao áp chống nổ |

## Lưu ý khi viết

- Website HLB không đăng bán đèn chống cháy nổ: không dùng đèn nhà xưởng thường (B1, BUFO, Philips BNX) làm đèn chống nổ. Model HALEDCO HLEP2 nêu theo cách bài highbay đã được người dùng xác nhận 16/12/2026 (HLB phân phối, giá báo theo đơn); chờ trả lời câu hỏi 2 để chốt CTA.
- Không lặp: nhãn Ex giải thích chỉ trỏ sang bài tiêu chuẩn, không làm bảng đọc nhãn như bài 250W; ví dụ điện năng không dùng lại kho 12 x 20 m (highbay), 20 x 30 m (250W), 6 x 10 m, 10 x 15 m hay 4 x 6 m của các bài kia; lỗi "IP66 chưa phải Ex" đã có ở bài highbay, bỏ khỏi H2 lỗi hay gặp.
- Hai ý chỉ nói một chỗ: "thay nguyên bộ, không lắp bóng LED vào vỏ cũ" ở H2 giữ hay thay (FAQ không nhắc lại); mở vỏ trong khu nguy hiểm ở H2 lỗi hay gặp; thời gian khởi động lại chỉ ở FAQ, không đưa vào bảng so sánh nếu FAQ đã trả lời (bảng chỉ ghi tuổi thọ, nhiệt, điện).
- Bài có nhiều yếu tố kỹ thuật: gắn tên kỹ sư Quốc Việt chỉ khi người dùng xác nhận câu hỏi 1 (Knowledge 9.9).
- Mô tả bộ đèn bóng cao áp có nhãn Ex phải theo catalogue một dòng cụ thể (Dacpol HIE, Duhal LSC 250); không nói "mọi bộ cao áp có cấp T4".
- Bảng khu vực: nhãn "tối thiểu" chỉ viết khi tra được nhóm khí và cấp T của đúng chất; phân vùng do kỹ sư và chủ cơ sở xác định, bài không kết luận vùng.
- Duhal LSC 250 (ảnh 7400): chỉ nêu tên model làm ví dụ bộ đèn bóng nếu tra được thông số trên trang Duhal; không thì ảnh chỉ minh họa, chú thích "hãng khác".
- Cách chọn mẫu: bộ đèn bóng lấy 1-2 dòng có catalogue đọc được (Dacpol HIE, Duhal LSC); LED lấy HALEDCO HLEP2-150 (luân phiên, 4 bài đã dùng so với HLEP1 6 bài).

## Bài cũ ID 3984

Ý bỏ chi tiết (19 ý):
- Sai hoặc lỗi thời, chưa kiểm chứng (13): tiêu đề "Top 9 ... bán chạy nhất - báo giá 2023"; giá LED 1.450.000-3.550.000; giá highbay 20.979.000; giá bóng tròn 1.899.000-5.102.000; giá huỳnh quang 1.793.000-2.950.000; giá Rạng Đông 40W 1.640.000-2.356.000; giá Philips 2.860.000-6.432.000; giá Paragon 15.230.000-21.912.000; "tiết kiệm điện 70% so với đèn LED thông thường"; "phòng nổ tốt nhất hiện nay"; "tiêu thụ điện chỉ bằng 1/4"; tuổi thọ 65.000 giờ và chứng nhận IECEx, RoHS, CE không dẫn mã; câu chung "chip Cree, Nichia, Bridgelux giá cao hơn Epistar".
- Ngoài phạm vi (6): mục đèn huỳnh quang chống nổ (bài riêng), Rạng Đông 40W (bài 40W), Philips (bài Philips), Paragon 150W, Duhal E27/E40 gộp chung, hai dòng "Xem thêm" sang đèn exit và đèn khẩn cấp chống nổ.

Ảnh cũ bỏ (5): 3985 (LED 3 chip vỏ vàng, trùng vai trò với 3986), 3989 (tuýp huỳnh quang, ngoài phạm vi), 7399 (đèn pha LED vỏ cam, alt ghi Philips nhưng không có nguồn xác nhận hãng), 7401 (tuýp Rạng Đông 40W), 7402 (đèn LED Paragon vỏ xanh, mục Paragon bỏ). Tất cả ảnh cũ có watermark "denlednhaxuongcaocap" (ảnh dùng lại giữ nguyên).

## Chủ đề nên viết bài riêng

- Bảng nhóm khí và nhiệt độ tự bốc cháy của các chất hay gặp ở trạm xăng, kho dung môi (nếu bài tiêu chuẩn chưa có): tra chất cụ thể rồi viết, tránh nhồi vào bài này.
- Trang chính của cụm đèn chống cháy nổ chưa có danh mục sản phẩm; bài `den-chong-chay-no-la-gi` (3509) đang đóng vai trang chính, nên đề xuất danh mục "đèn chống cháy nổ" khi HLB có sản phẩm đăng bán.
