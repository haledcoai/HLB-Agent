**Bước 1: Nghiên cứu SERP** (15/12/2026; Google Việt Nam qua SerpApi, 11 truy vấn; viết lại bài cũ ID 3874 theo giao việc trong chat)

**Lưu ý trước khi duyệt:** (1) Truy vấn đã quét: "đèn led chống cháy nổ 100w" (trang 1, 2, 3), "đèn chống nổ 100w", "đèn chống cháy nổ 100w giá", "đèn highbay chống cháy nổ 100w", "đèn pha chống cháy nổ 100w", "đèn chống nổ 100w nhà sản xuất", cộng 4 truy vấn kiểm hãng (MPE LEPR-100, Rạng Đông, Philips, Paragon). (2) Khoảng 40 kết quả organic: 0 bài blog, toàn trang sản phẩm, danh mục hoặc thẻ cửa hàng. (3) Website đã có bài đúng từ khóa này: ID 3874 (mục 4), đề xuất viết lại và đăng bằng `--update 3874`, giữ URL. (4) Làm theo cách bài cùng nhóm 20W, 40W, 50W, 0.6m (toplist mẫu đang lên Google, kiểm nhà sản xuất ở website hãng).

## 1. Search intent

Chủ yếu là tìm mua đèn chống cháy nổ (chống nổ) 100W: xem thông số, hãng, giá, dạng đèn (đèn tròn kiểu highbay, đèn pha). Một phần nhỏ so sánh nhãn chống nổ và cấp IP, hỏi 100W chiếu bao xa hoặc lắp cao bao nhiêu. Ý "mua" mạnh hơn ý "tìm hiểu cách chọn". Mục Mọi người cũng hỏi toàn câu về đèn pha, bóng tròn, tuýp 100W dân dụng, lệch intent.

## 2. Định dạng nội dung

Trên khoảng 40 kết quả organic của 9 lượt truy vấn: 0 bài blog; trang sản phẩm hoặc danh mục chiếm toàn bộ (Duhal, Hasoco, haledco.com, Athaco, Potech, Zalaa, Elmall, Soho, Daxinco, Renso, Paragon, Elmall, các đại lý, vài trang cửa hàng). Định dạng hợp nhất của SERP là trang sản phẩm hoặc danh mục. `python tools/danh_muc.py tim "đèn chống cháy nổ 100w"` trả KHÔNG KHỚP (15/12/2026) và CSV sản phẩm HLB không có dòng đèn chống cháy nổ (loc_san_pham.py báo HLB không bán loại này, 19 dòng đều là đèn nhà xưởng thường), nên chưa có trang danh mục để chuyển sang; theo giao việc viết lại bài blog 3874 dạng toplist mẫu đang lên Google nên làm bài blog.

## 3. Gộp hay tách

Từ khóa phụ giữ trong bài (cùng SERP): "đèn chống nổ 100w", "đèn highbay chống cháy nổ 100w" (Potech OHBF8267, Athaco, Zalaa, Soho, Renso), "đèn pha chống cháy nổ 100w" (Paragon BZD129-100, Duhal DCN2100), "đèn chống cháy nổ 100w giá" chỉ ở mức khoảng giá trên trang hãng. Tách bài riêng: "giá đèn chống cháy nổ 100w" (intent báo giá, đã có bài bảng giá 3979); "đèn chống cháy nổ Philips" và "đèn chống cháy nổ Paragon" (theo hãng). Bỏ: "đèn pha 100w ngoài trời giá", "bóng đèn led tròn 100w giá", "giá đèn tuýp led 1m2 100w" (mục Mọi người cũng hỏi, lệch sang đèn dân dụng).

## 4. Kiểm tra trùng chủ đề trên website

**TRÙNG BÀI CŨ ID 3874**, `/tu-van/den-led-chong-chay-no-100w/`, tiêu đề "TOP 8 đèn LED chống cháy nổ 100w bán chạy nhất- Báo giá 2024", đăng 16/04/2020, sửa lần cuối 14/12/2023, đang công khai (đọc qua REST API 15/12/2026, khoảng 1.300 từ). Đề xuất: viết lại 3874 bằng `--update 3874`.

**Trùng bài khác:** bài highbay chống cháy nổ 3821 (đang viết lại) có H2 "Đèn LED highbay chống cháy nổ 100W" (bảng HLEP1-100W, HLEP2-100W, Potech OHBF8267, Benwei) và thuộc intent theo dạng đèn highbay đủ 5 mức công suất. Tránh trùng: bài này chỉ chọn 5 mẫu 100W gồm cả đèn pha và đèn tròn, bảng so sánh nhãn Ex, cấp nhiệt, nhóm khí, giá lẻ đề xuất; không viết lại mục chọn công suất theo chiều cao, không giải thích lại cấu tạo highbay chống nổ (dẫn một câu sang 3821). Hai mẫu HALEDCO HLEP1-100W và Potech OHBF8267 trùng giữa hai bài ở mức tên model và thông số cơ bản; chỗ khác là góc: 3821 so ba mức công suất, bài này so năm mẫu 100W cùng bộ tiêu chí. Bài cùng nhóm đã có: 3509 (là gì), 3897 (giá rẻ), 3979 (bảng báo giá), 3904 (1m2), 3922 (máng), 7308 (đèn tuýp), 4069 (20W), 4077 (40W), 4082 (50W), 4147 (0.6m), 4098 (250W).

Chia ý bài gốc 3874:

| Nhóm | Ý trong bài gốc | Xử lý |
|---|---|---|
| Giữ | Phân loại theo dạng đèn (đèn tròn highbay, đèn pha, bulb E40, đèn đường) và ưu, nhược từng dạng | Đưa vào H3 chọn dạng đèn (đèn tròn, đèn pha) và đoạn từng model; bulb E40, đèn đường chỉ một câu ở đoạn mẫu chưa đưa vào |
| Giữ | Ứng dụng: lọc hóa dầu, trạm xăng, nhà xưởng có chất dễ cháy nổ, giàn khoan | Đưa vào H3 chọn theo khu lắp và kết bài, ghi theo từng model có nguồn |
| Giữ | Giá phụ thuộc loại chip và nguồn | Đưa vào H3 chọn dạng đèn, một chỗ duy nhất |
| Bỏ vì sai hoặc lỗi thời | Tên "bán chạy nhất", "báo giá 2024", "giá tốt nhất", "chống cháy nổ tuyệt đối", "an toàn tối đa", "tối ưu" (Knowledge mục 5) | Thay bằng thông số và điều kiện |
| Bỏ vì sai hoặc lỗi thời | Thông số không nguồn: tuổi thọ 65.000 h, Ra 85, chứng nhận "ISO, CE, RoHS, IEC", "IECEx", "tiết kiệm 70%", "gấp 2-3 lần" | Chỉ dùng thông số có model và hãng cụ thể trên trang hãng |
| Bỏ vì sai hoặc lỗi thời | Các mã Exd II BT4, Exd IIC T6 không kèm hãng và model; bảng giá 1.285.000 đến 9.567.000 đ không kèm model | Chỉ nêu nhãn Ex đúng như trang hãng, giá lẻ đề xuất kèm ngày kiểm tra |
| Bỏ vì sai hoặc lỗi thời | Hotline 0967569588 cũ; mục "Nơi bán" quảng cáo HALEDCO "sản xuất", "ATEX", "tiết kiệm 70%", "10-15 năm" | Thay bằng CTA hiện hành (Knowledge mục 1); HLB phân phối, không dùng chữ "sản xuất" |
| Bỏ vì ngoài phạm vi | Đèn đường, đèn pha ngoài trời chống nổ chung chung, đèn công nghiệp quân sự, giàn khoan ngoài khơi, tàu chở dầu | Bỏ (ngoài phạm vi nhà xưởng, nhà kho); nơi dùng chỉ nêu khu công nghiệp |

## 5. Kiểm tra phạm vi

Thuộc phạm vi (chiếu sáng khu công nghiệp có khí, hơi, bụi cháy nổ: kho hóa chất, phòng sơn, trạm bơm, xưởng sơn, kho xăng dầu). Bỏ ý đèn đường, giàn khoan, tàu thuyền.

## Mẫu đang lên Google và kiểm nhà sản xuất (15/12/2026)

Đã mở trang hãng: 5 mẫu qua (website của chính hãng, thông số 100W):

| Mẫu | Trang hãng | Ghi nhận |
|---|---|---|
| HALEDCO HLEP1-100w | haledco.com/den-led/den-led-chong-chay-no/hlep1-100w.html | 100W, 165-265 VAC, 13.000 lm, IP66, chip COB, D290 x H130 mm, hợp kim nhôm, góc 120 độ, Ex de II CT6 Gb (Zone 1 và 2), bảo hành 2 năm, giá lẻ đề xuất 2.626.965-4.776.300 đ; HLB phân phối HALEDCO, không link sang trang này |
| Potech OHBF8267-100 | potech.com.vn/san-pham/den-led-highbay-chong-chay-no-100w/ | highbay 100W, 12.000 lm, IP66, Ex demb IIC T6 Gb, WF2, 100-305 V, góc 90 độ, Ø327,8 x 155,2 mm, 5,2 kg, môi trường -30 đến +50 độ C; giá niêm yết 100 đồng là placeholder nên không dùng |
| Paragon BZD129-100 (đèn pha) | paragon.com.vn/shop/den-pha-phong-chong-no-eew-100w-bzd129-100/ | 100W, AC 100-240 V, IP66, CRI 75, nhãn Ex nA e mc IIC T6 Gc (cấp bảo vệ Gc, khác Gb của HLEP1 và Potech), giá 14.399.000 đ gồm VAT (trang danh mục hãng); không ghi quang thông |
| Athaco HBCN100W-SMD | athaco.vn/den-chong-no-100w-led | highbay tròn 100W, SMD, hơn 130 lm/W, IP54 theo thông số công bố, Exd II BT4, D230 x H200 mm, 85-265 V, lắp cao dưới 5 m, bảo hành 24 tháng, giá 1.150.000 đ chưa VAT (thấp hơn rõ so với các mẫu có nhãn Ex khác: cần nhắc xin hồ sơ chứng nhận) |
| Duhal DCN1002 | duhal.com.vn/den-led-cong-nghiep-chong-no-100w-dcn1002 | 100W, 13.000 lm, 150-250 V, CRI 83, IP65, Ø250 x H270 mm, "chỉ sử dụng trong nhà"; không ghi nhãn Ex; giá 7.900.000 đ trên trang không khớp mặt bằng nên không dùng |

Chưa đưa vào danh sách (không đủ nguồn nhà sản xuất hoặc thiếu thông số): Renso REH-N100 (trang hãng có 13.000 lm, IP66, IK07, WF2 nhưng nhãn chống nổ chỉ ghi "EX", không giá), MPE LEPR-100 (trang hãng mpe.com.vn không còn mở được model; thông số 12.500 lm, IP67 chỉ thấy ở đại lý), Daxinco DAXIN100-16 (ghi "không phát sinh tia lửa", không nhãn Ex), Duhal DCN2100 (đèn pha IP65, thông số trang đại lý không khớp), Hasoco (trang đại lý, không model, không nhãn), Zalaa ZHB150, Soho SH-TD1-100W, TDL, Thành Đạt, Daitan (đại lý, OEM hoặc không ghi hãng sản xuất).

Điểm đáng nói cho người đọc: nhãn Ex khác nhau giữa các mẫu (Gb và Gc, d, de, demb, nA), Duhal ghi rõ chỉ dùng trong nhà và không nhãn Ex, Athaco IP54 nhưng bán như đèn chống nổ. Đây là góc khác biệt của bài.

Văn bản lưu ở `nghien_cuu/Bai_den-led-chong-chay-no-100w/serp/` (8 trang sản phẩm vì SERP không có bài blog; trang Duhal lưu 16 từ do bị chặn, đã đọc lại bằng cách khác).
