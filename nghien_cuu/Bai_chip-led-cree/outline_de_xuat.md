**Bước 2: Outline** (16/12/2026; viết lại bài cũ ID 1785, đăng bằng `--update 1785`; từ khóa chính "chip led cree")

**1. Loại bài:** kiến thức kết hợp hướng dẫn chọn, giới hạn trong đèn nhà xưởng. Intent chính là tìm hiểu dòng chip và đánh giá; phần nhà thầu, đại lý hỏi "chip Cree nằm ở đâu trong bộ đèn, kiểm thật giả thế nào" là góc các bài top bỏ trống.

**2. Phân tích bài đang xếp hạng:**
- Ý bắt buộc: Cree là hãng nào, nước nào; nền SiC; liệt kê dòng chip (XHP70, XHP50, XHP35, XM-L2, XP-G); ưu và nhược điểm; ứng dụng công nghiệp và đường phố; so sánh với hãng chip khác.
- Góc khác biệt: (1) bảng chọn nhanh dòng chip Cree theo kiểu đèn và công suất nhà xưởng, thông số lấy từ tài liệu Cree LED; (2) ví dụ tính từ lm/W của chip đến lm/W của bộ đèn bằng hiệu suất driver và quang học, kèm lý do; (3) cách kiểm chip Cree thật khi mua đèn (hồ sơ cần xin, lỗi hay gặp khi đèn ghi "chip Cree"); (4) kinh nghiệm xưởng nóng, bụi: dòng chạy chip và tản nhiệt quyết định độ bền hơn tên chip.
- Giới hạn: 3/7 kết quả đầu là blog, nội dung chung; bài top không có bảng thông số theo model.

**3. Từ khóa phụ** (chưa có lượng tìm kiếm; chọn theo gợi ý SERP và tìm kiếm liên quan):
- Giữ trong bài: "chip led cree là gì" (H2 1), "chip LED Cree của nước nào" (H2 1), "chip led cree xhp70" (H2 2), "chip cree xhp50" (H2 2), "đèn led nhà xưởng chip cree" (CTA và H2 4).
- Tách bài riêng (đã có bài, không lặp): chip LED Cree 1w (ID 6910), 3w (ID 6744), 10w (ID 7107).
- Bỏ: "Đèn LED XHP70 L7/L9" (đèn pin, ngoài phạm vi), "chip led cree 12v" (đèn hồ bơi).

**4. Outline**
- H1: Chip LED Cree trong đèn nhà xưởng: dòng chip và cách chọn (57 ký tự)
  - SEO title đề xuất: Chip LED Cree cho đèn nhà xưởng: dòng chip và cách chọn - HLB (61 ký tự)
  - Mở bài: câu đầu có "chip LED Cree"; chip là nguồn sáng nhưng không quyết định cả bộ đèn; bài nói dòng chip Cree dùng cho đèn nhà xưởng, cách kiểm chip thật và vai trò chip so với driver, tản nhiệt. HLB phân phối đèn nhiều hãng và các dòng BUFO, B-series.
- H2: Chip LED Cree là gì và hiện thuộc về ai
  - Cree là hãng Mỹ lập năm 1987, chip làm trên nền silicon carbide (SiC), dòng chính XLamp và J Series; gồm câu "của nước nào".
  - H3: Cree LED, Wolfspeed và Penguin Solutions
    - Cree Inc bán mảng LED cho SMART Global Holdings (nay Penguin Solutions) tháng 03/2021; Cree Inc sau đó là Wolfspeed; tin Penguin Solutions thỏa thuận bán Cree LED cho Transom Capital (04/11/2026, dự kiến đóng 1Q 2027). Chỉ đưa tin cuối khi mở được nguồn gốc; hệ quả cho người mua: kiểm hồ sơ chip còn hiệu lực theo hãng hiện hành.
- H2: Các dòng chip LED Cree dùng cho đèn nhà xưởng
  - H3: Chip SMD công suất cao XHP70.2, XHP50.2, XHP35.2
    - Bảng thông số (kích thước 7 x 7, 5 x 5, 3,45 x 3,45 mm; dòng tối đa, công suất, lm/W; CRI, CCT) lấy từ datasheet hiện hành; hợp đèn highbay, đèn đường ghép ít mắt chip; lưu ý chip nhỏ cần mạch nhôm chất lượng tản nhiệt.
  - H3: Chip XM-L2 và XP-G3 ghép nhiều mắt
    - Hợp đèn nhà xưởng công suất nhỏ và trung bình ghép hàng chục mắt; ưu và nhược so với chip công suất cao (số mối hàn, độ đều ánh sáng).
  - H3: Chip COB và J Series
    - COB CMA/CHA, J Series 2835, 5050, 7070 cho đèn UFO, highbay ghép nhiều mắt; khi nào chọn COB, khi nào SMD.
  - H3: Bảng chọn nhanh dòng chip theo công suất đèn
    - Bảng: công suất đèn (50W, 100W, 150W, 200W), kiểu ghép chip phổ biến, dòng chip Cree thường gặp, lưu ý. Chỉ dòng suy ra được từ datasheet.
- H2: So sánh chip Cree với Philips Lumileds, Samsung, Nichia, Bridgelux, Epistar
  - Bảng so sánh theo tiêu chí kiểm chứng được (xuất xứ hãng, dòng dùng cho đèn công nghiệp, mức giá tương đối nếu có nguồn); kết luận dạng "Chọn Cree khi..., chọn hãng khác khi..."; dẫn ngắn về các bài chip từng hãng.
- H2: Chip chỉ là một phần hiệu suất của bộ đèn nhà xưởng
  - H3: Từ lm/W của chip đến lm/W của bộ đèn
    - Ví dụ tính bằng Python: chip lm/W theo bin ở 85 độ C, nhân hiệu suất driver và quang học, so với bộ đèn BUFO4-50 (130 lm/W trên trang sản phẩm); ghi giả định.
  - H3: Dòng chạy chip, tản nhiệt và môi trường xưởng
    - Chạy chip ở dòng thấp hơn tối đa giữ sáng lâu hơn; xưởng nóng, bụi: MF 0,7 hoặc 0,6 (Knowledge 8.2); chip đúng nhưng tản nhiệt kém vẫn giảm sáng nhanh.
- H2: Cách kiểm chip Cree thật trên đèn bạn mua
  - H3: Hồ sơ cần xin trước khi đặt hàng
    - Model chip cụ thể (mã đầy đủ), datasheet chip, báo cáo LM-80 nếu có, chứng từ nhập chip hoặc xác nhận của nhà sản xuất đèn; chứng nhận đèn tách riêng chứng nhận chip.
  - H3: Cách đọc mã chip trên datasheet
    - Cách tách mã model, nhóm màu (bin) và flux; chỉ đưa phần quét được từ tài liệu Cree LED, không quét được thì bỏ H3 này.
- H2: Lỗi hay gặp khi mua đèn nhà xưởng ghi "chip Cree"
  - Chỉ lỗi chưa nằm ở heading trên: đèn ghi "chip Cree" không kèm model; lấy lm/W của chip ghi cho cả bộ đèn; nhầm chip đèn pin (XM-L2 T6) với chip đèn nhà xưởng; chip ghi trên bao bì nhưng đèn không có hồ sơ; so giá đèn không cùng dòng chạy chip.
- H2: Mua chip Cree rời hay mua đèn dùng chip Cree
  - Bốn đường mua (nhập hãng, qua nhà phân phối ủy quyền, từ nhà sản xuất đèn, sàn thương mại) rút gọn theo góc xưởng lắp ráp và nhà thầu; HLB phân phối đèn thành phẩm, không bán chip rời.
- H2: Chọn đèn nhà xưởng dùng chip Cree cùng HLB
  - CTA: gửi HLB diện tích xưởng, chiều cao lắp, hãng chip mong muốn; nhận báo giá và hồ sơ chip theo dòng đèn (BUFO, B-series); gắn link danh mục.
- H2: Câu hỏi thường gặp về chip LED Cree
  - H3: Có nên mua chip Cree rời để thay chip hỏng trong đèn nhà xưởng không?
    - Chỉ câu hỏi thân bài chưa trả lời: thay chip cần đúng model, dòng chạy, mạch nhôm và hàn lại; khuyến nghị gửi hãng bảo hành.
  - H3: Đèn dùng chip Cree bảo hành bao lâu tại HLB?
    - Lấy từ file 2 mục 1.1; ghi điều kiện.
  - H3: Chip Cree có dùng được cho đèn IP65 ngoài trời không?
    - Chip không có IP; IP là của thân đèn và gioăng; dẫn ngắn bảng IP chuẩn (đã giải thích ở thân bài chỉ một dòng).
  - H3: Chip Cree có nên chọn cho xưởng ít dùng không?
    - Quy đổi theo giờ chạy mỗi ngày và chi phí điện; chỉ đưa khi có ví dụ tính; không thì bỏ.

**5. Dữ liệu cần dùng:**
- Datasheet Cree LED (cree-led.com và kho tài liệu): XHP70.2 CLD-DS170, XHP50.2 CLD-DS150, XHP35.2, XM-L2, XP-G3, CMA/CHA COB, J Series (kích thước, dòng tối đa, flux và lm/W ở 85 độ C, CRI, CCT, nhiệt trở).
- Trang Cree LED về sở hữu: thông báo SMART Global Holdings mua mảng LED (01/03/2021, Business Wire); Penguin Solutions bán Cree LED cho Transom Capital (04/11/2026, iconnect007 và inside.lighting).
- Trang sản phẩm HLB: BUFO4-50 (https://denlednhaxuongcaocap.com/den-led-nha-xuong-50w/cao-cap-50w/bufo4-50/, 130 lm/W, khách chọn hãng chip); chính sách bảo hành lấy ở Knowledge 1.1.
- Thông số hãng chip khác (Philips Lumileds, Samsung, Nichia, Bridgelux, Epistar): lấy các bài đã có trên website và datasheet hãng, chỉ đưa số kiểm chứng được.
- Giá chip rời: không đưa (thông tin thị trường 2019 của bài cũ không kiểm chứng được).

**6. Câu hỏi cho người dùng:**
1. Dòng nào của HLB cho khách chọn chip Cree (trang BUFO4-50 ghi danh sách hãng chip, gồm Cree)? Chip Cree cụ thể là model nào (SMD hay COB)? Thông tin này chỉ HLB biết, ảnh hưởng đoạn CTA và phần "đèn dùng chip Cree tại HLB".
2. HLB có cấp được hồ sơ chip (datasheet, LM-80, chứng từ nhập chip hoặc xác nhận của HALEDCO) cho dự án khi khách chọn chip Cree không?
3. Bài cũ ghi "bảo hành 2 năm, chiết khấu 45% cho đơn hàng dự án" và "công ty phân phối chip Cree chính hãng": bài mới bỏ, chính sách chỉ lấy ở Knowledge 1.1, không nói HLB bán chip rời. Đồng ý không?
4. Đồng ý không nêu giá chip rời trong bài mới (bài cũ có khoảng giá 2019 không kiểm chứng được)?

**7. Gợi ý link:**
- **Link nội bộ trong bài mới (5):**
  - "chip LED là gì" tới https://denlednhaxuongcaocap.com/tu-van/chip-led-la-gi/ (mở bài, giải thích chip).
  - "chip LED Bridgelux" tới https://denlednhaxuongcaocap.com/tu-van/danh-gia-chip-led-bridgelux/ (H2 So sánh).
  - "chip LED Epistar" tới https://denlednhaxuongcaocap.com/tu-van/chip-led-epistar-chinh-hang/ (H2 So sánh).
  - "đèn LED nhà xưởng 100W" tới https://denlednhaxuongcaocap.com/den-led-nha-xuong-100w/ (H2 Chip chỉ là một phần hiệu suất, bảng chọn nhanh).
  - "đèn LED nhà xưởng 150W" tới https://denlednhaxuongcaocap.com/den-led-nha-xuong-150w/ (H2 Chọn đèn cùng HLB).
- **Link ngoài trong bài mới:** 0 (nguồn Cree LED và datasheet ghi ở phần C, không link).
- **Link từ bài cũ về bài mới (4):**
  - chip-led-cree-10w (ID 7107): câu nói chip 10W ghép nhiều mắt cho đèn nhà xưởng, anchor "chip LED Cree trong đèn nhà xưởng".
  - chip-led-cree-3w (ID 6744): câu nói chip 3W ghép mạch, anchor "chip LED Cree cho đèn nhà xưởng".
  - chip-led-la-gi (ID 1900): câu nói về hãng chip, anchor "chip LED Cree".
  - cau-tao-cua-chip-led (ID 7102): câu về COB và SMD, anchor "dòng chip LED Cree cho đèn nhà xưởng".
  - Chọn câu cụ thể khi chèn.

**8. CTA:** khách gửi diện tích xưởng, chiều cao lắp, công suất hoặc số đèn muốn thay, hãng chip mong muốn; HLB trả báo giá, dòng đèn đề xuất (BUFO, B-series) và hồ sơ chip có thể cấp theo dự án. Số điện thoại hotline và chính sách lấy ở Knowledge 1.1.

**9. Chủ đề nên viết bài riêng:** chip LED Cree 1w, 3w, 10w (đã có bài ID 6910, 6744, 7107); so sánh chip Cree và chip Samsung (đã có bài chip Samsung ID 1840, có thể làm bài so sánh hai hãng); cách đọc datasheet và báo cáo LM-80 cho đèn nhà xưởng.

**10. Ảnh:**
- **Ảnh bài cũ** (12 ảnh, đã xem; ảnh có chữ DENLEDNHAXUONGCAOCAP làm watermark):

| Media ID | Link xem | Ảnh cho thấy | Quyết định |
|---|---|---|---|
| 1786 | https://denlednhaxuongcaocap.com/?attachment_id=1786 | XP-G và XP-G2 trên đế | Bỏ: đời chip cũ, bài mới dùng XP-G3 |
| 1787 | https://denlednhaxuongcaocap.com/?attachment_id=1787 | Chip XHP70 gắn trên đế nhôm tròn (mặt chip 4 vùng) | Dùng ở H3 "Chip SMD công suất cao XHP70.2, XHP50.2, XHP35.2"; chú thích ghi là chip XHP70 gắn đế (ảnh không phải XHP70.2) |
| 1788 | https://denlednhaxuongcaocap.com/?attachment_id=1788 | Chip XHP50 12V trên đế | Dùng ở cùng H3 với 1787 (cạnh nhau hoặc chỉ một ảnh) |
| 1789 | https://denlednhaxuongcaocap.com/?attachment_id=1789 | XM-L trên đế, kèm ảnh nhỏ bật sáng | Bỏ: đời XM-L cũ, có ảnh nhỏ bật sáng làm rối |
| 1790 | https://denlednhaxuongcaocap.com/?attachment_id=1790 | XM-L2 U2 và U3, hai bin màu | Dùng ở H3 "Chip XM-L2 và XP-G3 ghép nhiều mắt" |
| 1791 | https://denlednhaxuongcaocap.com/?attachment_id=1791 | Hai chip SMD có lens, nền xanh | Bỏ: không rõ model (alt ghi XHP35), dễ nhầm với XM-L2 ở trên |
| 1792 | https://denlednhaxuongcaocap.com/?attachment_id=1792 | Chip cầm trước đầu đèn pin | Bỏ: đèn pin, ngoài phạm vi |
| 1793 | https://denlednhaxuongcaocap.com/?attachment_id=1793 | Đèn pin nhiều chip | Bỏ: ngoài phạm vi |
| 1794 | https://denlednhaxuongcaocap.com/?attachment_id=1794 | Đèn pha ô tô | Bỏ: ngoài phạm vi |
| 1795 | https://denlednhaxuongcaocap.com/?attachment_id=1795 | Bốn chip COB ghi "CREE" trên đế nhôm vuông | Dùng ở H3 "Chip COB và J Series" (alt cũ sai là "phân phối chip", viết lại là chip COB Cree) |
| 1797 | https://denlednhaxuongcaocap.com/?attachment_id=1797 | Sân golf ban đêm | Bỏ: ngoài phạm vi, không phải nhà xưởng |
| 1798 | https://denlednhaxuongcaocap.com/?attachment_id=1798 | Đèn highbay chóa phản quang nhiều mắt chip SMD | Dùng ở H3 "Từ lm/W của chip đến lm/W của bộ đèn", chú thích trung tính (không khẳng định hãng chip) |
- **Chỗ ảnh mới:**
  - H3 "Bảng chọn nhanh dòng chip theo công suất đèn" hoặc H2 "Chọn đèn cùng HLB": ảnh BUFO4-50 từ trang sản phẩm website HLB (model BUFO4-50), nguồn ảnh website HLB.
  - H3 "Cách đọc mã chip trên datasheet": ảnh nhãn mã chip (khó có ảnh thật: không có ảnh mã in trên chip của HLB; nếu cần dùng sơ đồ Python tách mã model thì ghi rõ là sơ đồ minh họa).
  - H2 "Chip chỉ là một phần hiệu suất": sơ đồ Python chuỗi từ lm/W chip đến lm/W bộ đèn (sơ đồ, đúng loại ảnh Python được vẽ).
  - H3 "Chip XM-L2 và XP-G3": không đặt thêm; dùng ảnh bài cũ 1790.
  - Ảnh sản phẩm hãng khác: không dùng.
