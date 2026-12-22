# ĐÁNH GIÁ DANH MỤC: DM_den-led-nha-xuong-120w.md

Kết luận: CẦN SỬA. Tổng điểm: 94/100. Điểm chờ người dùng: 0. Điểm tính ngưỡng: 94/100 (cần từ 95). Vòng: 1
Kết luận: CAN_SUA (điểm 94/100, điểm tính ngưỡng 94/100, cần từ 95; lỗi bắt buộc 0; vòng 1)

| Tiêu chí | Điểm | Nhận xét ngắn |
|---|---|---|
| Chính xác dữ liệu và kỹ thuật | 23/25 | Model, giá, quang thông, góc chiếu, IP, số đếm, phép tính đều khớp nguồn; một câu IP65 cho "vòi áp lực" sai mức bảo vệ |
| Giúp chọn mua | 18/20 | Bảng chọn theo trần và bảng so sánh tốt; khối trên chưa nêu số mét trần, dòng 4-6 m sót HB03L |
| SEO và technical | 15/15 | Title 65, meta 154 ký tự, H2 đúng outline, 6 link nội bộ sống, phân vai và link hai chiều với bài bảng giá 120W |
| Gọn, đúng phạm vi | 9/10 | Khối trên đoạn 2 và câu dẫn khối dưới cùng là câu "mục lục"; có câu ghi nguồn trong thân |
| Thương hiệu, giọng văn | 14/15 | Vai trò HLB, bảo hành Philips theo từng model đúng; giá trong câu ghi đủ đến đồng ở 2 chỗ |
| Mời mua hàng (CTA) | 15/15 | Khối trên có hotline; CTA cuối đủ hotline, Zalo, email, Liên hệ, nói rõ gửi gì, nhận DIALux và báo giá |

## Checklist (mục đạt / mục áp dụng)
- Dữ liệu và kỹ thuật: 10/11, chưa đạt K1 (D7 không áp dụng)
- Giúp chọn mua: 4/6, chưa đạt C1, C2
- SEO và technical: 8/8
- Gọn: 5/6, chưa đạt G3 (gộp G4: câu ghi nguồn)
- Thương hiệu, giọng văn: 5/6, chưa đạt T5
- Mời mua hàng: 4/4

## 1. Lỗi bắt buộc sửa

Không có.

## 2. Nên sửa (agent chính tự sửa)

- [H2 "Đèn nhà xưởng 120w cho xưởng bụi, ẩm: khi nào chọn IP65", đoạn 1, câu 2] (K1) Câu "xưởng ẩm cao hoặc rửa bằng vòi áp lực cần IP65, tức kín bụi và chịu được tia nước" xếp rửa bằng vòi áp lực vào IP65. Theo IEC 60529 (Knowledge mục 6, `cham_chung.md` mục 4): IP65 chịu tia nước, IP66 mới chịu tia nước mạnh; rửa bằng vòi áp lực là tia nước mạnh, IP65 không đủ. Khách xưởng thực phẩm, hóa chất đọc câu này có thể chọn sai đèn. Gợi ý thay hai câu 2-3 của đoạn bằng: "Xưởng nhiều bụi hoặc bụi mịn (gỗ, dệt, xi măng, bột), xưởng ẩm cao hoặc có tia nước bắn vào đèn cần IP65, tức kín bụi và chịu được tia nước. Khu rửa bằng vòi áp lực cần IP66 trở lên, cao hơn mức IP65 của các model 120W đang bán. Danh mục không có model IP54, nên xưởng bụi vừa cũng nên chọn trong nhóm IP65." (-2 ở du_lieu)

- [Khối trên, đoạn 1, câu 1] (C1, K2) "hợp với xưởng, kho có trần cao vừa phải" không cho khách con số để tự loại phương án, trong khi bảng chọn ở khối dưới đã chốt 6-8 m là "đúng tầm của 120W". Gợi ý sửa vế cuối câu thành: "..., hợp nhất với xưởng, kho có trần khoảng 6-8 m." (-1 ở chon_mua)

- [H2 "Cách chọn ... theo chiều cao trần và diện tích", bảng, dòng 4-6 m] (C2) Cột "Model 120w trong danh mục" liệt kê các model có góc 120 độ nhưng bỏ sót Rạng Đông BD HB03L 310/120W, model này có góc 45/60/90/120 độ (`kiem_tra_bai.py --tra HB03L`, CSV 15/12/2026). Khách xưởng trần 5 m sẽ tưởng HB03L không dùng được. Gợi ý thay ô thành: "B1, B2, B3, B5, B11 (90/120 độ), Rạng Đông HB03L (45/60/90/120 độ), Philips OEM HB-120 và BY688P-120 (120 độ)". (-1 ở chon_mua)

- [Khối trên đoạn 2, câu đầu; câu dẫn khối dưới] (G3, G4) Hai chỗ cùng là câu "mục lục": khối trên "Bạn có thể xem bảng chọn nhanh theo chiều cao lắp, bảng so sánh các dòng đèn và giá tham khảo..." và khối dưới "Phần dưới giúp bạn chọn model theo chiều cao lắp và diện tích, so sánh các dòng đèn, xem giá tham khảo và chính sách mua hàng." Thêm nữa câu "Mỗi thông số lấy đúng từ trang sản phẩm của từng model." là ghi chú nguồn, thuộc phần C (`cham_chung.md` mục 6: không đưa quy trình nghiên cứu vào bài). Cách sửa: giữ câu dẫn đầu khối dưới, xóa câu "Mỗi thông số lấy đúng từ trang sản phẩm..."; viết lại đoạn 2 khối trên cho có ý chọn mua thay vì liệt kê mục:
  "Xưởng khô, sạch chọn trong 9 model IP40, giá tham khảo từ 1,5 đến 3,3 triệu đồng; xưởng bụi, ẩm nên chọn 2 model Philips IP65. Gọi hotline 0967569588 (có Zalo cùng số) để nhận báo giá theo số lượng."
  Đã kiểm: 9 model IP40 đúng là 9 model có giá (B-series 6, Rạng Đông 2, OEM HB-120), thấp nhất B5-120 1.494.000 đồng, cao nhất HB03L 3.331.000 đồng; khối trên sau khi sửa cả mục này và mục C1 khoảng 95 từ, vẫn trong 80-150. (-1 ở gon)

- [H2 giá, câu đầu; H2 kết, gạch đầu dòng 1] (T5, `cham_chung.md` mục 6: giá trong câu viết theo triệu đồng một chữ số thập phân, giá đủ đến đồng để bảng) Hai câu ghi giá đủ đến đồng. Gợi ý:
  - H2 giá: "Giá tham khảo tại thời điểm 22/12/2026: 9 model có giá niêm yết từ 1,5 triệu đồng (B5-120) đến 3,3 triệu đồng (Rạng Đông HB03L). Hai model Philips BY698P-120 G3 và BY688P-120 báo giá theo liên hệ."
  - Kết: "**Xưởng khô, sạch, trần 6-8 m, cần giá thấp:** B-series, từ 1,5 triệu đồng (B5-120) đến 2,8 triệu đồng (B11-120)."
  (2.750.700 làm tròn một chữ số thập phân là 2,8.) (-1 ở thuong_hieu)

## 2b. Cần người dùng quyết định

Không có.

## 3. Kết quả kiểm tra cơ học

`kiem_tra_bai.py --gon`: 0 lỗi, 9 cảnh báo. Khối trên 102 từ, 6 link nội bộ, 0 link ngoài, 1 link CTA Liên hệ, đã so với 7 bài top SERP. Xác nhận từng cảnh báo:
- Dòng 60 "4.600 lm ghi cho HB-120": dương tính giả, 4.600 là chênh lệch 16.000 - 11.400 (tính lại bằng Python).
- Dòng 64, 110 "giá ghi cho B5-120": dương tính giả, câu nêu khoảng giá có hai đầu (B5-120 và HB03L / B11-120), từng giá khớp CSV.
- Dòng 98 Philips bảo hành: bài ghi "theo từng model", đúng quy tắc.
- Dòng 119, 123, 127 FAQ H3 "không có trong outline": dương tính giả, outline mục 4 ghi đúng ba câu hỏi này dạng gạch đầu dòng.
- Dòng 121 giá 78.000, 216.000 đồng: tiền điện, không phải giá sản phẩm; đã tính lại (120 W x 10 h x 26 ngày = 31,2 kWh x 2.500 = 78.000; 120 W x 24 h x 30 ngày = 86,4 kWh x 2.500 = 216.000), đơn giá ghi là giả định.

Tính lại bằng Python: N = 200 x 300 / (15.600 x 0,8 x 0,7) = 6,87, làm tròn 7 (UF 0,8, MF 0,7 khớp Knowledge 8.2 và bài cách chọn); 15.600/120 = 130 lm/W; 13.200/120 = 110 lm/W. SEO title 65 ký tự, meta 154 ký tự, từ khóa chính ở đầu meta, xuất hiện 1 lần. Link nội bộ (150w, bài cách chọn, cao-cap-120w, rang-dong-120w, philips-120w, bài giá 120W, Liên hệ) đều trả 200, không redirect. Bài blog giá 120W có 3 link về danh mục 120w và link tới cả 3 danh mục con: link hai chiều đã có.

Đối chiếu dữ liệu: 11 model đều có trong `san_pham.json`; Philips 3, Rạng Đông 2, B-series 6; IP40 9, IP65 2; quang thông 11.400-16.000 lm; 11 giá khớp `san_pham.md`; góc chiếu trong bảng chọn khớp CSV (B4-120 chỉ 90 độ, HB02L 90 độ, BY698P 60/100, BY688P 120, OEM HB-120 120). Ra BY688P 85, BY698P 80 khớp. Bảo hành, đổi trả, giao hàng, DIALux, đặt hàng tối thiểu 100, danh sách chip và driver khớp Knowledge mục 1, 1.1. Phần C ý bỏ (IP65 cho HB03L và OEM HB-120, 11.000 lm BY698P, 75.000 giờ BY688P, 30+ mẫu, 500 m² cần 300 bộ...) đã không còn trong phần B. Bảng chọn khớp bảng chiều cao của bài `Bai_cach-chon-den-led-nha-xuong.md` (6-8 m: 100-150W; 8-10 m: 150-200W).

## 4. Chưa kiểm tra được

- Không mở lại từng trang sản phẩm Philips để xem thời hạn bảo hành từng model; bài đã viết "theo từng model, hỏi HLB" nên không ảnh hưởng.
- Nhiệt độ màu không có trong CSV và `san_pham.md`, nên ý "màu ánh sáng" ở bảng chọn (outline mục 4) bị bỏ là hợp quy tắc "thông số không có nguồn thì bỏ"; không trừ điểm.

## 5. Điểm làm tốt

- Bảng chọn theo chiều cao lắp nói rõ khi nào 120W thừa (dưới 4 m) và không đủ (trên 8 m), dẫn sang 150w; đúng góc khác biệt mà trang top chưa có.
- Bảng so sánh cùng tiêu chí (giá, IP, quang thông, bảo hành), nói thẳng 9 model IP40 không hợp xưởng ẩm, bụi, kể cả B-series của HLB: so sánh công bằng.
- Nhấn "so theo lm thay vì số W" với số liệu chênh 4.600 lm: kiến thức đúng, giúp khách B2B.
- Ví dụ tính số đèn ghi đủ giả định, kết bằng lưu ý DIALux; FAQ tiền điện ghi rõ đơn giá giả định.
- FAQ "thay cao áp bao nhiêu W" không bịa tỷ lệ quy đổi khi không có nguồn, hướng khách so quang thông.
- CTA nói rõ khách gửi diện tích, chiều cao trần, môi trường, số lượng và nhận bố trí DIALux kèm báo giá.
