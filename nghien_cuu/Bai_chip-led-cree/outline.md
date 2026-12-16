<!-- Lưu 2026-12-16T16:24. Sửa outline đã chốt thì lưu lại bằng tools/nghien_cuu.py luu-outline --ly-do -->

**Bước 2: Outline** (16/12/2026, làm lại lần 2; viết lại bài cũ ID 1785, đăng bằng `--update 1785`; từ khóa chính "chip led cree")

**1. Loại bài:** kiến thức kết hợp hướng dẫn chọn, giới hạn trong đèn nhà xưởng. Intent chính là tìm hiểu dòng chip và đánh giá; góc nhà thầu, đại lý hỏi "chip Cree nằm ở đâu trong bộ đèn, kiểm thật giả thế nào" là chỗ các bài top bỏ trống.

**2. Phân tích bài đang xếp hạng:**
- Ý bắt buộc: Cree là hãng nào, nước nào; nền SiC; liệt kê dòng chip (XHP70, XHP50, XHP35, XM-L2, XP-G); ưu và nhược điểm; ứng dụng công nghiệp, đường phố; so sánh với hãng chip khác.
- Góc khác biệt: (1) bảng thông số dòng chip theo tài liệu Cree LED hiện hành (3 dòng XHP, J Series 5050 và 7070, COB), kèm bảng ước tính số mắt chip theo công suất đèn; (2) ví dụ tính từ lm/W của chip đến lm/W của bộ đèn, kèm lý do; (3) cách kiểm chip Cree thật: hồ sơ cần xin, cách đọc mã đặt hàng trên datasheet; (4) tình trạng sở hữu Cree LED hiện nay, các bài top không nhắc.
- Giới hạn: 3/7 kết quả đầu là blog, nội dung chung; bài top không có bảng thông số theo model và nguồn thông số cũ.

**3. Từ khóa phụ** (chọn theo gợi ý SERP và tìm kiếm liên quan, chưa có lượng tìm kiếm):
- Giữ trong bài (5): "chip led cree là gì" (H2 1), "chip LED Cree của nước nào" (H2 1), "chip led cree xhp70" (H2 2), "chip cree xhp50" (H2 2), "đèn led nhà xưởng chip cree" (H2 7 và CTA).
- Tách bài riêng (đã có bài): chip LED Cree 1w (ID 6910), 3w (ID 6744), 10w (ID 7107).
- Bỏ: "Đèn LED XHP70 L7/L9" (đèn pin, ngoài phạm vi), "chip led cree 12v" (đèn hồ bơi).

**4. Outline**
- H1: Chip LED Cree cho đèn nhà xưởng: dòng chip và cách chọn (55 ký tự)
  - SEO title đề xuất: Chip LED Cree cho đèn nhà xưởng: dòng chip, cách chọn - HLB (59 ký tự)
  - Mở bài: câu đầu có "chip LED Cree"; chip là nguồn sáng nhưng không quyết định cả bộ đèn; bài nói dòng chip Cree dùng cho đèn nhà xưởng, cách kiểm chip thật và vai trò chip so với driver, tản nhiệt. HLB phân phối đèn nhiều hãng và các dòng BUFO, B-series.
- H2: Chip LED Cree là gì và hiện thuộc về ai
  - Cree LED (Durham, bang North Carolina, Mỹ) thành lập năm 1987, chip nền silicon carbide (SiC), dòng chính XLamp và J Series; gồm câu "của nước nào".
  - H3: Cree LED thuộc Penguin Solutions và thỏa thuận bán cho Transom Capital
    - Cree LED nay là thương hiệu của Penguin Solutions; thông cáo 04/11/2026: bán cho Transom Capital Group, tiền mặt toàn bộ, dự kiến đóng quý I/2027, Cree LED thành doanh nghiệp độc lập. Hệ quả cho người mua: hỏi hồ sơ chip còn hiệu lực theo pháp nhân hiện hành.
- H2: Các dòng chip LED Cree dùng cho đèn nhà xưởng
  - H3: Chip XHP70.2, XHP50.2 và XHP35.2 công suất cao
    - Bảng theo datasheet: kích thước 7,0, 5,0, 3,45 mm; dòng tối đa (3V, 6V, 12V); nhiệt trở 0,3, 0,6, 0,7 độ C/W; nhiệt độ mối nối tối đa 150 độ C; góc 125, 120 độ; lm/W tính từ flux bin tối thiểu và Vf tối đa. Hợp đèn ghép ít mắt; chip nhỏ cần mạch nhôm tản nhiệt tốt.
  - H3: Chip J Series 5050, 7070 và COB CMA, CHA ghép nhiều mắt
    - JR5050, JU7070B (ví dụ 12V 0,7A, 1.580 lm, 191 lm/W ở 4000K CRI 70 theo trang hãng); COB CMA (legacy), CHA (mới). Khi nào chọn SMD ghép nhiều mắt, khi nào COB (số mối hàn, độ đều ánh sáng, thay thế).
  - H3: Chip XM-L2, XM-L3 và XP-G3 công suất đơn lẻ nhỏ
    - Công suất tối đa 10W, 17W, 6W (trang hãng); nhóm này hãng xếp cho chiếu sáng ngoài trời và di động; vì sao đèn nhà xưởng cần ghép rất nhiều mắt nếu dùng nhóm này.
  - H3: Bảng ước tính số mắt chip theo công suất đèn
    - Bảng 50W, 100W, 150W, 200W: số mắt tối thiểu cho từng dòng (XHP70.2, JU7070B, JR5050) theo công suất chip ở dòng bin, giả định driver 90%; tính bằng Python, ghi rõ là ước tính để so sánh, không phải thiết kế.
- H2: So sánh chip Cree với Philips Lumileds, Samsung, Nichia, Bridgelux, Epistar
  - Bảng theo tiêu chí kiểm chứng được (nước xuất xứ, nhóm chip dùng cho đèn công nghiệp, nguồn thông số); kết luận dạng "Chọn Cree khi..., chọn hãng khác khi..."; dẫn ngắn về bài từng hãng đã có.
- H2: Chip chỉ là một phần hiệu suất của bộ đèn nhà xưởng
  - H3: Từ lm/W của chip đến lm/W của bộ đèn
    - Ví dụ tính bằng Python: chip 161 lm/W (XHP70.2, 2.100 lm, 12,4V, 1,05A ở 85 độ C) nhân hiệu suất driver và quang học, so với bộ đèn BUFO4-50 (6.500 lm, 50W, 130 lm/W trên trang sản phẩm); ghi giả định, nói rõ không khẳng định BUFO4-50 dùng chip này.
  - H3: Dòng chạy chip, tản nhiệt và môi trường xưởng
    - Chạy chip dưới dòng tối đa giữ sáng lâu hơn; xưởng nóng, bụi: MF 0,7 hoặc 0,6 (Knowledge 8.2); chip đúng nhưng tản nhiệt kém vẫn giảm sáng nhanh.
- H2: Cách kiểm chip Cree thật trên đèn bạn mua
  - H3: Hồ sơ cần xin trước khi đặt hàng
    - Mã chip đầy đủ, datasheet bản hiện hành, báo cáo LM-80 (Cree LED có tài liệu "IES LM-80 Testing Results" cho XLamp và J Series), chứng từ nhập chip hoặc xác nhận của nhà sản xuất đèn; chứng nhận đèn tách riêng chứng nhận chip.
  - H3: Cách đọc mã đặt hàng chip Cree trên datasheet
    - Ví dụ XHP70B-00-0000-0D0BQ250E: dòng XHP70.2, loại điện áp 6V/12V, CRI tối thiểu 70, nhóm flux Q2 (tối thiểu 2.100 lm ở 85 độ C), nhóm màu; mã đặt hàng chỉ ghi flux tối thiểu, hãng có thể giao nhóm cao hơn.
- H2: Lỗi hay gặp khi mua đèn nhà xưởng ghi "chip Cree"
  - Chỉ lỗi chưa nằm ở các heading trên: đèn ghi "chip Cree" không kèm mã; lấy lm/W của chip ghi cho cả bộ đèn (dẫn ngắn về H3 tính); nhầm chip đèn pin với chip đèn nhà xưởng; so giá đèn không cùng dòng chạy chip.
- H2: Mua chip Cree rời hay mua đèn dùng chip Cree
  - Bốn đường mua (nhập hãng, qua nhà phân phối, từ nhà sản xuất đèn, sàn thương mại) rút gọn theo góc xưởng lắp ráp và nhà thầu; HLB phân phối đèn thành phẩm, không bán chip rời.
- H2: Chọn đèn nhà xưởng dùng chip Cree cùng HLB
  - CTA: gửi HLB diện tích xưởng, chiều cao lắp, hãng chip mong muốn; nhận báo giá và hồ sơ chip theo dòng đèn (BUFO, B-series); gắn link danh mục.
- H2: Câu hỏi thường gặp về chip LED Cree
  - H3: Có nên mua chip Cree rời để thay chip hỏng trong đèn nhà xưởng không?
    - Thay chip cần đúng mã, dòng chạy, mạch nhôm và hàn lại; khuyến nghị gửi hãng bảo hành.
  - H3: Đèn dùng chip Cree bảo hành bao lâu tại HLB?
    - Lấy từ Knowledge mục 1.1, ghi điều kiện.
  - H3: Chip Cree có dùng được cho đèn IP65 ngoài trời không?
    - Chip không có cấp IP; IP thuộc thân đèn và gioăng.
  - H3: Chip Cree có đáng chọn cho xưởng chạy ít giờ không?
    - Chỉ đưa nếu có ví dụ tính theo giờ chạy và điện; không có thì bỏ câu này.

**5. Dữ liệu cần dùng:**
- Datasheet Cree LED (downloads.cree-led.com): XHP70.2 CLD-DS170 rev 8A, XHP50.2 CLD-DS150 rev 7B, XHP35.2 CLD-DS199 rev 14; đã đọc trực tiếp ngày 16/12/2026.
- Trang sản phẩm Cree LED (cree-led.com/products/leds): XM-L2, XM-L3, XP-G3, COB CMA và CHA, J Series 5050 và 7070 (công suất tối đa, lm/W tại điều kiện bin, tình trạng sản phẩm).
- Thông cáo Penguin Solutions 04/11/2026 (ir.penguinsolutions.com); chân trang cree-led.com "a Penguin Solutions brand".
- Trang sản phẩm HLB: BUFO4-50 (https://denlednhaxuongcaocap.com/den-led-nha-xuong-50w/cao-cap-50w/bufo4-50/, 6.500 lm, 50W, 130 lm/W, khách chọn hãng chip); chính sách bảo hành lấy ở Knowledge 1.1.
- Thông số chip hãng khác (Philips Lumileds, Samsung, Nichia, Bridgelux, Epistar): lấy từ bài đã có trên website và trang hãng; chỉ đưa số quét được, không quét được thì bỏ cột đó.
- Giá chip rời: không đưa.

**6. Câu hỏi cho người dùng:**
1. Dòng nào của HLB cho khách chọn chip Cree (trang BUFO4-50 ghi danh sách hãng chip, có Cree)? Chip Cree cụ thể là mã nào (SMD hay COB)? Thông tin này chỉ HLB biết, ảnh hưởng đoạn CTA.
2. HLB có cấp được hồ sơ chip (datasheet, LM-80, xác nhận của HALEDCO) cho dự án khi khách chọn chip Cree không?
3. Bài cũ ghi "bảo hành 2 năm, chiết khấu 45% đơn dự án" và "công ty phân phối chip Cree chính hãng": bài mới bỏ, chính sách chỉ lấy ở Knowledge 1.1, không nói HLB bán chip rời. Đồng ý không?
4. Đồng ý không nêu giá chip rời trong bài mới?
5. Tin Cree LED bán cho Transom Capital đã có nguồn gốc (thông cáo Penguin Solutions 04/11/2026), dự kiến đóng quý I/2027: đưa vào H3 của H2 1 theo hướng "tình trạng tại ngày viết". Đồng ý không, hay bỏ vì dễ cũ?

**7. Gợi ý link:**
- **Link nội bộ trong bài mới (5):**
  - "chip LED là gì" tới https://denlednhaxuongcaocap.com/tu-van/chip-led-la-gi/ (mở bài, giải thích chip).
  - "chip LED Bridgelux" tới https://denlednhaxuongcaocap.com/tu-van/danh-gia-chip-led-bridgelux/ (H2 So sánh).
  - "chip LED Epistar" tới https://denlednhaxuongcaocap.com/tu-van/chip-led-epistar-chinh-hang/ (H2 So sánh).
  - "đèn LED nhà xưởng 100W" tới https://denlednhaxuongcaocap.com/den-led-nha-xuong-100w/ (H3 Bảng ước tính số mắt chip).
  - "đèn LED nhà xưởng 150W" tới https://denlednhaxuongcaocap.com/den-led-nha-xuong-150w/ (H2 Chọn đèn cùng HLB).
- **Link ngoài trong bài mới:** 0 (nguồn Cree LED và Penguin Solutions ghi ở phần C, không link).
- **Link từ bài cũ về bài mới (4):**
  - chip-led-cree-10w (ID 7107): câu nói chip 10W ghép nhiều mắt cho đèn nhà xưởng, anchor "chip LED Cree cho đèn nhà xưởng".
  - chip-led-cree-3w (ID 6744): câu nói chip 3W ghép mạch, anchor "chip LED Cree trong đèn nhà xưởng".
  - chip-led-la-gi (ID 1900): câu nói về hãng chip, anchor "chip LED Cree".
  - cau-tao-cua-chip-led (ID 7102): câu về COB và SMD, anchor "dòng chip LED Cree cho đèn nhà xưởng".
  - Chọn câu cụ thể khi chèn.

**8. CTA:** khách gửi diện tích xưởng, chiều cao lắp, công suất hoặc số đèn muốn thay, hãng chip mong muốn; HLB trả báo giá, dòng đèn đề xuất (BUFO, B-series) và hồ sơ chip có thể cấp theo dự án. Số điện thoại và chính sách lấy ở Knowledge 1.1.

**9. Chủ đề nên viết bài riêng:** chip LED Cree 1w, 3w, 10w (đã có bài ID 6910, 6744, 7107); so sánh chip Cree và chip Samsung cho đèn nhà xưởng (đã có bài chip Samsung ID 1840); cách đọc datasheet và báo cáo LM-80 cho đèn nhà xưởng.

**10. Ảnh:**
- **Ảnh bài cũ** (12 ảnh, đã xem từng ảnh; ảnh có chữ DENLEDNHAXUONGCAOCAP làm watermark):

| Media ID | Link xem | Ảnh cho thấy | Quyết định |
|---|---|---|---|
| 1786 | https://denlednhaxuongcaocap.com/?attachment_id=1786 | XP-G và XP-G2 trên đế | Bỏ: đời chip cũ, bài mới nói XP-G3 |
| 1787 | https://denlednhaxuongcaocap.com/?attachment_id=1787 | Chip XHP70 gắn trên đế nhôm hình sao, có chữ CREE và XHP70 in trên đế | Dùng ở H3 "Chip XHP70.2, XHP50.2 và XHP35.2 công suất cao"; chú thích ghi chip XHP70 gắn đế, không ghi XHP70.2 |
| 1788 | https://denlednhaxuongcaocap.com/?attachment_id=1788 | Chip XHP50 12V trên đế hình sao, chữ CREE và XHP50 12V in trên đế | Dùng ở H3 "Cách đọc mã đặt hàng chip Cree trên datasheet" (ảnh cho thấy nhãn mã in trên đế) |
| 1789 | https://denlednhaxuongcaocap.com/?attachment_id=1789 | XM-L trên đế, kèm ảnh nhỏ bật sáng | Bỏ: đời XM-L cũ, ảnh nhỏ làm rối |
| 1790 | https://denlednhaxuongcaocap.com/?attachment_id=1790 | Chip XM-L2, ghi hai nhóm U2 và U3 | Dùng ở H3 "Chip XM-L2, XM-L3 và XP-G3 công suất đơn lẻ nhỏ" |
| 1791 | https://denlednhaxuongcaocap.com/?attachment_id=1791 | Hai chip SMD có lens, nền xanh, không thấy mã | Bỏ: không rõ model, dễ nhầm với XM-L2 |
| 1792 | https://denlednhaxuongcaocap.com/?attachment_id=1792 | Chip cầm trước đầu đèn pin | Bỏ: đèn pin, ngoài phạm vi |
| 1793 | https://denlednhaxuongcaocap.com/?attachment_id=1793 | Đèn pin nhiều chip | Bỏ: ngoài phạm vi |
| 1794 | https://denlednhaxuongcaocap.com/?attachment_id=1794 | Đèn pha ô tô | Bỏ: ngoài phạm vi |
| 1795 | https://denlednhaxuongcaocap.com/?attachment_id=1795 | Bốn chip COB tròn có chữ CREE trên đế vuông | Dùng ở H3 "Chip J Series 5050, 7070 và COB CMA, CHA ghép nhiều mắt"; chú thích ghi chip COB Cree, không nêu mã (ảnh không cho biết mã); alt cũ "phân phối chip" viết lại |
| 1797 | https://denlednhaxuongcaocap.com/?attachment_id=1797 | Sân golf ban đêm | Bỏ: ngoài phạm vi |
| 1798 | https://denlednhaxuongcaocap.com/?attachment_id=1798 | Đèn highbay chóa phản quang, mạch nhiều mắt chip nhỏ | Dùng ở H3 "Từ lm/W của chip đến lm/W của bộ đèn"; chú thích trung tính, không khẳng định hãng chip |
- **Chỗ ảnh mới:**
  - H3 "Chip J Series 5050, 7070 ...": thêm ảnh chip SMD J Series (khó có ảnh thật: HLB không có ảnh chip này; ảnh trang Cree LED là hãng khác, người dùng quyết dùng hay không; không dùng thì chỉ có ảnh COB 1795).
  - H2 "Chọn đèn nhà xưởng dùng chip Cree cùng HLB": ảnh BUFO4-50 từ trang sản phẩm website HLB (model BUFO4-50).
  - H3 "Bảng ước tính số mắt chip theo công suất đèn": bảng có số, không đặt ảnh.
  - H2 "Chip chỉ là một phần hiệu suất": sơ đồ Python chuỗi từ lm/W chip đến lm/W bộ đèn (sơ đồ có số trong bài).
  - H3 "Cách đọc mã đặt hàng": dùng ảnh bài cũ 1788; không thêm sơ đồ riêng.
