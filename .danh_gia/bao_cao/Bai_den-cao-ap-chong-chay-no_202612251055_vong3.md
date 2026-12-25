# ĐÁNH GIÁ: bai_viet/Bai_den-cao-ap-chong-chay-no.md

Kết luận: ĐẠT. Tổng điểm: 99/100. Điểm chờ người dùng: 0. Điểm tính ngưỡng: 99/100 (cần từ 95). Lỗi bắt buộc: 0. Vòng: 3 (chấm đủ cả bài vì heading H3 giá đã đổi theo người dùng chốt 25/12/2026)
Kết luận: DAT (điểm 99/100, điểm tính ngưỡng 99/100, cần từ 95; lỗi bắt buộc 0; vòng 3)

| Tiêu chí | Điểm | Nhận xét ngắn |
|---|---|---|
| Đáp ứng search intent | 15/15 | Sapo vào thẳng giữ hay thay, có điều kiện và số 44%, 6-11 năm |
| Chính xác dữ liệu và nguồn | 25/25 | Câu Ra 65 đã đúng; Duhal DCN1502 khớp trang hãng; HLEP2-150 khớp trang; mọi phép tính đúng |
| Chuyên môn và EEAT | 15/15 | Lời khuyên kỹ sư Quốc Việt đúng mẫu Knowledge 9.9, đúng ý outline, một lần |
| Thương hiệu và tuân thủ | 15/15 | Bảng giá hãng khác trung tính, "cần xin hồ sơ Ex" thay vì "không có"; CTA đúng |
| Giọng văn | 14/15 | Đoạn model HLEP2-150 dòng 43 chỉ xếp thông số (G13, quy tắc mới 25/12/2026) |
| Cấu trúc và SEO | 15/15 | H2 khu vực đã có câu kết; H3 giá khớp outline mới, nội dung đúng heading |

## Checklist (mục đạt / mục áp dụng)
- Intent: 6/6 (I4 không có vấn đề, không áp dụng 2b)
- Dữ liệu: 12/12 (D6, D7 không áp dụng phần chính sách, chỉ có bảo hành HLEP2-150 ở phần C)
- EEAT: 4/4
- Thương hiệu: 7/7 (T8, T9 không áp dụng)
- Giọng văn: 12/13, chưa đạt G13 (G6 không áp dụng như bài lắp đặt; lưu ý an toàn mở vỏ đã có)
- Cấu trúc và SEO: 13/13 (S11 không áp dụng)

## Vấn đề lần trước
- kien-thuc-chung-chua-chinh-xac (bắt buộc): đã sửa (dòng 35, "nên chưa hợp khu cần phân biệt màu", đúng nguồn CRI 65).
- cau-ket-h2-rong (nên sửa): đã sửa (dòng 89, câu kết có thông tin, dẫn sang H2 so sánh).
- cau-ghep-kho-hieu (nên sửa): đã sửa (dòng 131, bỏ "nằm giữa hai mức").
- heading-lech-noi-dung (chờ người dùng): đã giải quyết theo phương án (a) người dùng chốt; H3 "Giá tham khảo đèn LED chống nổ 150W" khớp outline, câu "Chưa có giá công khai..." đã bỏ (D11 đạt), thêm Duhal DCN1502 có nguồn.

So với lần trước: 95 (tính ngưỡng 96) -> 99 (tính ngưỡng 99), lý do chính: sửa đúng lỗi bắt buộc Ra 65, hai mục nên sửa và mục 2b; trừ 1 điểm mới theo G13 (quy tắc diễn đạt liền mạch thêm 10:08 ngày 25/12/2026, sau vòng 2).

## 1. Lỗi bắt buộc sửa

Không có.

## 2. Nên sửa để bài tốt hơn (agent chính tự sửa)

- [G13, dòng 43, H3 "Đèn LED công suất lớn thay bóng cao áp"] Đoạn chỉ xếp thông số, không nói IP66, dải điện áp 85-265 V có tác dụng gì; còn dùng "hiệu suất" thay cho thuật ngữ chuẩn "hiệu suất phát quang". Đoạn hiện tại: "HALEDCO HLEP2-150 đại diện cho mức 150W: quang thông 19.500 lm, hiệu suất 130 lm/W, IP66, điện áp vào 85-265 V. Thân tròn Dia 400 x H190 mm bằng hợp kim nhôm sơn tĩnh điện." Gợi ý thay (giữ nguyên số liệu): "HALEDCO HLEP2-150 là mẫu đại diện cho mức 150W, cho quang thông 19.500 lm với hiệu suất phát quang 130 lm/W, gần ngang bóng natri tính trên mỗi watt. Cấp IP66 chịu được tia nước mạnh nên đèn không ngại khi khu được xịt rửa, còn dải điện áp vào 85-265 V cho đèn chạy được khi điện lưới trong xưởng dao động. Thân đèn tròn Dia 400 x H190 mm, làm bằng hợp kim nhôm sơn tĩnh điện." (-1 ở tiêu chí Giọng văn)

## 2b. Cần người dùng quyết định (không tự sửa)

Không có.

## 3. Kết quả kiểm tra cơ học

`kiem_tra_bai.py --gon`: 0 lỗi, 12 cảnh báo, đều là dương tính giả:
- 5 cảnh báo HLEP2-150 không có trong CSV (dòng 43, 97, 116, 135, 141): model HALEDCO, đã đối chiếu haledco.com/den-led/den-led-chong-chay-no/hlep2-150.html ở vòng này (19.500 lm, 130 lm/W, IP66, 85-265 VAC, Dia 400 x H190, 50.000-65.000 giờ, giá 4.403.438-8.006.250 đ, bảo hành 2 năm: khớp).
- 6 cảnh báo giá không khớp CSV: 624.000 đồng là tiền điện tính ra; 8.006.250 là giá HALEDCO; Athaco, PolyLed đã đối chiếu ở vòng 1; Duhal DCN1502 9.604.000 đ đã mở trang duhal.com.vn vòng này (150W, 19.500 lm, IP65, "Giá sản phẩm đã bao gồm VAT", trang không ghi nhãn Ex): khớp, bài ghi "cần xin hồ sơ Ex" đúng D12.
- 1 cảnh báo câu giống bài khác: dòng 167 là câu mẫu bắt buộc của Knowledge 9.9; dòng 53, 55 là định nghĩa ngắn (phân vùng IEC 60079-10-1, cấp T), được phép theo D13.

Phép tính đã tính lại bằng Python: 82 x 395 = 32.390, làm tròn 32.400 lm (ghi "ước tính"); E = 241,9 lux, làm tròn 240; N = 9,89, làm tròn lên 10; 1.200/2.700 = 44%; 702 - 390 = 312 kWh x 2.000 = 624.000 đồng; 10 bộ 44,0-80,1 triệu đồng; hoàn vốn 5,9-10,7 năm, khớp "6-11 năm"; 20.000/3.000 = 6,7 năm, 20.000/8.760 = 2,3 năm; 55.900/19.500 = 2,9 lần ("gần gấp ba"). MF 0,7 cho kho bụi trung bình đúng Knowledge 8.2, có lưu ý DIALux.

Tự rà: title (S13) có chi tiết riêng "giữ bóng natri hay thay LED?", đạt; sapo (I6 a-e) đạt; G10 không có câu lộ hậu trường (dòng 110, 172 chỉ là câu dẫn trong bài, không kể việc tra cứu).

## 4. Chưa kiểm tra được

- Không mở lại trang Athaco, PolyLed, datasheet Philips SON-T, HPI Plus, catalogue Dacpol, nsw.gov.au, psu.edu ở vòng này: các số liệu này không đổi so với vòng 1, 2 (đã đối chiếu hoặc đã ghi chưa kiểm tra ở vòng 1).

## 5. Điểm làm tốt

- Bảng giá 150W có 5 mẫu, mỗi dòng ghi đúng VAT và tình trạng nhãn Ex theo trang hãng, không viết "không có Ex".
- Lời khuyên của kỹ sư Quốc Việt đúng mẫu câu Knowledge 9.9, đúng ý người dùng xác nhận, chỉ một lần.
- Ví dụ kho 15 x 30 m đủ giả định, tính đúng, kết luận trung thực rằng tiền điện không phải lý do chính để thay.
