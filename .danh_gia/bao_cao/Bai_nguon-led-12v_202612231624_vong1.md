# ĐÁNH GIÁ: bai_viet/Bai_nguon-led-12v.md

Kết luận: CẦN SỬA. Tổng điểm: 88/100. Điểm chờ người dùng: 1. Điểm tính ngưỡng: 89/100 (cần từ 95). Vòng: 1
Kết luận: CAN_SUA (điểm 88/100, điểm tính ngưỡng 89/100, cần từ 95; lỗi bắt buộc 2; vòng 1)

| Tiêu chí | Điểm | Nhận xét ngắn |
|---|---|---|
| Đáp ứng search intent | 15/15 | Sapo vào thẳng quy tắc 80% kèm số, trả lời nhanh gộp sapo 59 từ, đúng ý định chọn nguồn |
| Chính xác dữ liệu và nguồn | 19/25 | Thông số Meanwell khớp datasheet; ví dụ sụt áp tính theo dòng nguồn thay vì dòng tải; làm tròn chưa nhất quán; giá LRS-350 thiếu khoảng; trùng ý bài Meanwell |
| Chuyên môn và EEAT | 15/15 | Bảng sụt áp theo tiết diện, so 12V với 24V, lỗi ghi sai A là điểm bài top không có |
| Thương hiệu và tuân thủ | 15/15 | Không link hãng, không nhận vơ bán nguồn, CTA đúng outline |
| Giọng văn | 13/15 | Giọng kỹ sư tốt; còn một câu nói về chính bài viết |
| Cấu trúc và SEO | 11/15 | Heading khớp outline; thiếu câu kết 2 H2, anchor lệch ngữ cảnh, alt ảnh ghi điều không thấy; title là nhãn mục lục (2b) |

## Checklist (mục đạt / mục áp dụng)
- Intent: 7/7
- Dữ liệu: 7/11, chưa đạt D1, D3, D4, D13 (D6, D7 không áp dụng)
- EEAT: 4/4
- Thương hiệu: 5/5 (T1, T2, T4, T9 không áp dụng; T3 chỉ có hotline bán hàng, đúng chỗ)
- Giọng văn: 10/11, chưa đạt G10
- Cấu trúc và SEO: 9/13, chưa đạt S5, S7, S12, S13 (S11 không áp dụng)

Ghi chú từng mục phải tự đọc: S13 Chưa đạt (2b, xem dưới). I6 Đạt: (a) câu đầu là quy tắc quyết định 80% kèm ví dụ 288W/30A; (b) có điều dùng được kèm điều kiện (dây 6 mm², 3%); (c) không câu mục lục, không giới thiệu HLB; (d) đổi sang 24V thì số liệu sai, sapo không dùng lại được. G10 Chưa đạt một câu (dòng 152); các câu dẫn "Phần dưới...", "phần tiếp theo", "Hai phần sau..." là câu dẫn chuyển mục được phép (file 1 dòng 117, 162), không tính.

## 1. Lỗi bắt buộc sửa

- [D4, sapo dòng 17 và H3 "Tiết diện dây và khoảng cách tối đa" dòng 76] Ví dụ 20 m LED dây có tải 288W, tức dòng thực 288 / 12 = 24A (bài tự ghi ở dòng 48), nhưng sụt áp lại tính ở dòng định mức 30A của nguồn. Dây chỉ mang dòng tải: 30A x 5 m x 6 mm² ra 0,875V (7,3%) là sai cho ví dụ này; đúng là 2 x 24 x 0,0175 x 5 / 6 = 0,70V, tức 5,8%. Nửa tải 10 m là 144W, dòng 12A: 0,21V, tức 1,75% (bài ghi 0,26V, 2,2% theo 15A). Ở 24A, dây 6 mm² đi tối đa 2,57 m để giữ 3%, nên câu sapo "Ở 30A, dây đồng 6 mm² dài hơn 2 m" làm người đọc hiểu nhầm là áp cho tải 288W vừa nêu. Đã tính lại bằng Python. Sửa:
  - Sapo câu 2 thay bằng: "Tải 24A này đi dây đồng 6 mm² dài hơn khoảng 2,5 m đã sụt quá 3% điện áp, nên đèn cuối tuyến tối đi."
  - Dòng 76 thay hai câu đầu bằng: "Quay lại ví dụ 20 m LED dây: tải thực 24A, nguồn đặt cách tải 5 m bằng dây 6 mm² sụt 0,7V, tức 5,8%, quá mức. Chia thành hai nguồn 12V 15A, mỗi nguồn cấp 10 m dải (12A) và đặt cách tải 3 m bằng dây 6 mm², sụt khoảng 0,21V, tức 1,75%."
  - Dòng 65 thêm rõ cột là dòng tải: "Bảng dưới tính chiều dài một chiều tối đa (m) của dây đồng theo dòng tải thực chạy trên dây và tiết diện." Câu ở dòng 82 (so 12V 30A với 24V 15A cùng 360W) giữ được vì là so cùng công suất; sửa số 2,1 m theo mục làm tròn ở phần 2.
  - Cập nhật dòng "Phép tính (Python)" ở phần C cho khớp số mới.
- [G10, H2 "Lỗi hay gặp khi chọn và lắp nguồn 12V", dòng 152] Câu "Bốn lỗi dưới đây chưa nằm ở các phần trên và thường gặp khi kiểm tra hệ thống 12V trong xưởng." có vế "chưa nằm ở các phần trên" nói về chính bài viết (phép thử a), chép lại ghi chú của outline. Sửa: "Bốn lỗi dưới đây thường gặp khi kiểm tra hệ thống 12V trong xưởng, và đều làm nguồn hỏng sớm hoặc gây mất an toàn."

## 2. Nên sửa để bài tốt hơn (agent chính tự sửa)

- [D4, bảng dòng 67-72, dòng 82, bảng dòng 116-123] Làm tròn chưa đúng hướng. Bảng chiều dài tối đa làm tròn đến gần nhất nên nhiều ô vượt 3% (30A, 6 mm²: 2,06 m ghi 2,1 m, ra 3,06%). Bảng mét LED ghi "(làm tròn xuống)" nhưng 6,67 ghi 6,7 và 26,67 ghi 26,7. Gợi ý: bảng dây làm tròn xuống một chữ số: 5A: 3,0 / 5,1 / 8,2 / 12,3; 10A: 1,5 / 2,5 / 4,1 / 6,1; 20A: 0,7 / 1,2 / 2,0 / 3,0; 30A: 0,5 / 0,8 / 1,3 / 2,0. Dòng 82 sửa "đi được 2,1 m" thành "đi được 2,0 m" (24V 15A vẫn 8,2 m, vẫn gấp khoảng bốn lần). Bảng mét LED sửa 6,7 thành 6,6 và 26,7 thành 26,6. (-1 ở tiêu chí Dữ liệu)
- [D3, H2 "Giá nguồn LED 12V tham khảo năm 2026", dòng 133 và dòng 142] Giá LRS-350-12 chỉ lấy giá gốc 617.000 đồng; cùng trang gialuctech.com đang ghi giá hiện tại 590.000 đồng và một mục "Nguồn 12V 30A Meanwell LRS 350 12" giá 550.000 đồng (đọc 23/12/2026). Gợi ý: bảng ghi "550.000-617.000", câu dòng 133 ghi "khoảng 0,6 triệu đồng" giữ được; dòng 146 "cao gần gấp đôi" sửa thành "cao hơn khoảng 1,7-1,9 lần nguồn tổ ong phổ thông 30A" (550/320 = 1,7; 617/320 = 1,9). Phần C mục 2 ghi đủ hai mức. (-1 ở tiêu chí Dữ liệu)
- [D1, H3 "Nguồn siêu mỏng cho hộp đèn, tủ máy", dòng 98] "tổ ong dày 30 mm" lấy từ kích thước LRS-350 (215 x 115 x 30 mm theo datasheet) nhưng viết như độ dày chung của mọi nguồn tổ ong. Gợi ý: "...mà nguồn tổ ong như LRS-350-12 dày 30 mm không vừa." và thêm kích thước vào dòng nguồn LRS-350 ở phần C. (-1 ở tiêu chí Dữ liệu)
- [D13, H3 "Hệ số dự phòng và giới hạn 80% tải" dòng 36 và H3 "Nguồn tổ ong có quạt..." dòng 94] Trùng ý với `Bai_nguon-meanwell.md`: câu "Quy ước thiết kế hay dùng là tải thực không quá 80% công suất nguồn, tức công suất nguồn bằng công suất tải chia 0,8" gần như trùng dòng 65 bài Meanwell ("Quy ước thiết kế hay dùng là cho nguồn chạy không quá 80% công suất định mức, tức công suất nguồn tối thiểu bằng công suất đèn chia 0,8"); đoạn quạt tổ ong hút bụi, "xưởng gỗ, dệt, xi măng" trùng dòng 51 bài Meanwell. Gợi ý ý thay thế, không đổi từ đồng nghĩa: dòng 36 mở bằng con số riêng của nguồn 12V ("Với nguồn 12V, số A trên nhãn trừ 20% là dòng nên chạy liên tục: nguồn 30A chỉ nên gánh 24A, nguồn 10A gánh 8A."), giữ phần lý do nhiệt 61W/49W vì đó là phần riêng của bài; dòng 94 bỏ danh sách "xưởng gỗ, dệt, xi măng", thay bằng chỗ đặt cụ thể cho tải 12V (ví dụ nguồn cấp LED dây lối đi hay camera thì đặt trong tủ điện có cấp IP hợp xưởng, không treo hở trên trần cạnh dải đèn), rồi dẫn sang nguồn kín. (-1 ở tiêu chí Dữ liệu)
- [S12, cuối H2 "Sụt áp trên dây 12V..." (dòng 82, hết H3 24V) và cuối H2 "Chọn loại nguồn 12V theo môi trường xưởng" (dòng 110)] Hai H2 không có câu kết chốt ý và dẫn sang H2 sau. Gợi ý: sau dòng 82 thêm "Đã chốt dòng và dây, việc còn lại là chọn vỏ nguồn chịu được bụi, ẩm ở chỗ đặt." Sau dòng 110 thêm "Biết loại vỏ rồi, bảng dưới quy mỗi mức A ra tải nên dùng và số mét LED dây để chọn nhanh." (-1 ở tiêu chí Cấu trúc)
- [S5, FAQ "Đèn highbay nhà xưởng có cần nguồn 12V không?", dòng 171] Anchor "đèn LED nhà xưởng 100W" (trang danh mục 100W) đặt trong câu "xem các mức công suất tại", câu hứa nhiều mức nhưng trang chỉ một mức. Gợi ý: "Cần chọn đèn cho xưởng thì có thể xem mẫu [đèn LED nhà xưởng 100W], mức công suất hay dùng làm điểm bắt đầu khi so phương án." hoặc ngắn hơn: "Cần chọn đèn cho xưởng thì xem các mẫu [đèn LED nhà xưởng 100W]." (-1 ở tiêu chí Cấu trúc)
- [S7, ảnh dòng 106] Nội dung và alt ghi "dùng cho nguồn LED 12V ngoài trời", "Nguồn LED 12V ngoài trời" trong khi ảnh là sản phẩm HLG-120H trên trang hãng, không thấy cảnh ngoài trời. Gợi ý: "[ẢNH: Nguồn Meanwell HLG-120H vỏ kim loại kín, dây ra hai đầu | alt: Nguồn LED 12V vỏ kín Meanwell HLG-120H | tên file: nguon-meanwell-hlg-120h-vo-kin-12v.jpg]". (-1 ở tiêu chí Cấu trúc)

## 2b. Cần người dùng quyết định (không tự sửa)

- [S13, phần A, SEO title "Nguồn LED 12V cho xưởng: tính công suất, sụt áp và cấp IP" (phương án 1 outline đã duyệt)] Title là ba nhãn mục lục ghép lại; đổi từ khóa sang "nguồn LED 24V" thì title vẫn đúng nguyên, nên chưa có chi tiết riêng của bài. Các phương án: (a) dùng title 3 của outline "Nguồn LED 12V quá nóng, LED cuối dây tối: chọn lại thế nào?" (59 ký tự, nỗi lo khi mua cụ thể); (b) "Nguồn LED 12V cho xưởng: vì sao chỉ nên chạy 80% công suất?" (59 ký tự, con số riêng của bài); (c) giữ title hiện tại. (-1, đã tính vào điểm chờ người dùng)
- [Phần C mục 8.1, câu hỏi outline mục 4.1] HLB có cung cấp nguồn 12V không (hãng, dòng, giá)? Bài đang chọn phương án an toàn: CTA chỉ mời gửi thông tin tải để tư vấn, không nêu HLB bán nguồn nào. Các phương án: (a) HLB không bán, giữ nguyên; (b) HLB có bán, cho tên dòng và giá để thêm gợi ý mua ở H2 giá và CTA. (Không trừ điểm, chỉ để người dùng trả lời.)

## 3. Kết quả kiểm tra cơ học

`kiem_tra_bai.py --gon`: 0 lỗi, 22 cảnh báo, đều bỏ qua:
- 13 cảnh báo thuật ngữ "nguồn led" nên là "driver (bộ nguồn)": dương tính giả. Bài viết về nguồn 12V rời cho tải phụ, "nguồn led 12v" là từ khóa chính; với đèn highbay bài đã dùng đúng "driver (bộ nguồn)" (FAQ dòng 171).
- 8 cảnh báo LRS-350, LRS-200, LRS-100 không có trong CSV: dương tính giả. Đây là nguồn Meanwell rời, không phải sản phẩm HLB; thông số đã đối chiếu datasheet hãng (xem mục 4 và phần 1, 2).
- 1 cảnh báo định dạng "0,875" (dòng 76): dương tính giả, là số thập phân; số này vẫn phải đổi theo lỗi D4 ở phần 1.

Đã đối chiếu datasheet Meanwell (PDF đọc 23/12/2026): LRS-350-12 29A, 348W, hiệu suất 85%, quạt bật từ 50 độ C và tắt dưới 40 độ C, làm việc -25 đến +70 độ C, 20-90% RH, dung sai ±1,5%, quá tải 110-140%, kích thước 215 x 115 x 30 mm; LRS-200-12 17A 204W; LRS-100-12 8,5A 102W; HLG-120H-12 10A, hiệu suất 92%, Tcase -40 đến +80 độ C; HLG-240H-12 16A, hiệu suất 90%, Tcase -40 đến +90 độ C; cả hai 90-305VAC, IP65 hoặc IP67. Khớp bài. Ghi chú ở phần C về ngưỡng quạt 50/40 độ C đã được xác nhận, Agent Blog có thể bỏ câu "người duyệt đối chiếu lại PDF nếu cần".

Giá đã đối chiếu: athaco.vn tổ ong 5A 110.000, 10A 155.000, 15A 175.000, 20A 240W 275.000, 30A 320.000, 40A 450.000, siêu mỏng 60W 80.000, 200W 190.000, 300W 220.000 (chưa VAT); dailydenled.vn siêu mỏng 100W 120.000, 150W 150.000, 200W 195.000, 300W 235.000, dày 22 mm. Khớp bảng giá trừ dòng LRS-350-12 (phần 2).

Phép tính đã chạy lại bằng Python: 288W, 360W, 30A, 24A, 18,3 lần, 1,64A, hao nhiệt 61,4W và 49,1W, bảng chiều dài dây, hệ số 1,67 lần ở mức 5%, 24V 15A 8,23 m so với 2,06 m, bảng mét LED. Sai ở ví dụ dòng 76 và làm tròn (phần 1, 2).

Link nội bộ 5, đều trả về 200: bao-gia-bo-nguon-meanwell, nguon-led-12v-30a, nguon-led-12v-40a, cach-dau-led-nguon-12v, den-led-nha-xuong-100w.

## 4. Chưa kiểm tra được

- Không có mục nào chưa kiểm tra. Giá gialuctech.com đọc qua trang tìm kiếm của cửa hàng, giá có thể đổi theo khuyến mãi; khoảng 550.000-617.000 gợi ý ở phần 2 lấy từ lần đọc 23/12/2026.

## 5. Điểm làm tốt

- Bảng chiều dài dây tối đa theo dòng và tiết diện, kèm so 12V với 24V bằng số cụ thể: phần bài top không có, giữ lại (chỉ sửa làm tròn).
- Thông số Meanwell đều khớp datasheet, có ước tính ghi rõ "ước tính, coi hiệu suất không đổi"; lỗi "ghi sai dòng A" lấy từ chênh lệch thật trên trang bán hàng mà không nêu tên nhà bán.
- Lưu ý an toàn đặt đúng bước (tiếp địa, ngắt aptomat, thợ điện có chuyên môn) và nói rõ khi nào một loại nguồn không hợp.
