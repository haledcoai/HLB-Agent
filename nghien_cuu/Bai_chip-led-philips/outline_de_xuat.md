**Bước 2: Outline** (21/12/2026; viết lại bài cũ ID 2015, đăng bằng `--update 2015`; từ khóa chính "chip led philips")

**1. Loại bài:** kiến thức kết hợp hướng dẫn chọn, giới hạn trong đèn nhà xưởng. Intent chính là tìm hiểu "chip Philips" là chip nào; góc nhà thầu, đại lý hỏi "chip Philips trong bộ đèn có thật không, kiểm thế nào" là chỗ bài top bỏ trống.

**2. Phân tích bài đang xếp hạng:**
- Ý bắt buộc: chip Philips là gì, của nước nào; liệt kê chip phổ biến (3030, 50W, COB 100W, Fortimo, CertaFlux, LumiLEDs); thông số lm/W, CRI, tuổi thọ; ứng dụng đèn nhà xưởng, đèn đường, đèn pha; so với hãng chip khác; chỗ mua.
- Góc khác biệt: (1) giải thích "chip Philips" gồm hai nhóm: mô-đun và chip Fortimo, CertaFlux của Signify (thương hiệu Philips), chip Lumileds (tên cũ Philips Lumileds, LUXEON); các bài top gộp thành một; (2) bảng ước tính số mắt chip theo công suất đèn và ví dụ tính từ lm/W chip đến lm/W bộ đèn, có MF theo môi trường; (3) cách kiểm đèn ghi "chip Philips": hồ sơ cần xin, vì sao mã trên đế khác nhãn ghi trên thân đèn.
- Giới hạn: 1/8 kết quả là bài blog, 5/8 là trang bán chip hoặc đèn; bài top giá chip rời năm cũ, thông số không rõ nguồn.

**3. Từ khóa phụ** (chọn theo SERP và tìm kiếm liên quan, chưa có lượng tìm kiếm):
- Giữ trong bài (5): "chip led philips lumileds" (H2 1), "chip led philips của nước nào" (H2 1), "chip led philips 50w" (H2 2 và H2 5), "chip led philips 3030" (H2 2), "đèn led nhà xưởng chip philips" (H2 6 và CTA).
- Tách bài riêng: chip LED Philips 100W, 150W, 200W (đã có bài chip LED 100W ID 4357, 150W ID 4374, 200W ID 4369); giá chip rời Philips (intent mua linh kiện, HLB không bán chip rời).
- Bỏ: chip Philips đèn ô tô, đèn pin, đèn đường năng lượng mặt trời (ngoài phạm vi).

**4. Outline**
- H1: Chip LED Philips cho đèn nhà xưởng: dòng chip và cách phân biệt (63 ký tự)
  - SEO title đề xuất: Chip LED Philips cho đèn nhà xưởng: dòng chip, cách kiểm - HLB (62 ký tự)
  - Mở bài: câu đầu có "chip LED Philips"; chip là nguồn sáng nhưng không quyết định cả bộ đèn; bài nói chip Philips gồm những gì, dòng nào hợp đèn nhà xưởng, cách kiểm đèn ghi "chip Philips". HLB phân phối đèn nhiều hãng và các dòng BUFO, B-series.
- H2: Chip LED Philips là chip của hãng nào
  - Câu trả lời "của nước nào": thương hiệu Philips (Hà Lan) cho sản phẩm chiếu sáng nay do Signify được cấp phép; Lumileds là công ty riêng từ 2016 (Apollo), từng tên Philips Lumileds, chip LUXEON.
  - H3: Hai nhóm sản phẩm thường bị gọi chung là chip Philips
    - Nhóm 1: mô-đun, chip Fortimo SLM, CertaFlux của Signify (thương hiệu Philips, bán cho nhà sản xuất đèn). Nhóm 2: chip Lumileds (LUXEON, tên ghi trên đế). Hệ quả cho người mua: hỏi rõ mã hãng chip, không chỉ chữ "Philips". (Cần datasheet đọc trực tiếp; nếu không mở được thì chỉ giữ phần tên hãng và mốc thời gian đã có nguồn.)
- H2: Các dòng chip LED Philips dùng cho đèn nhà xưởng
  - H3: Mô-đun Fortimo SLM và CertaFlux của Signify
    - Bảng theo datasheet: thế hệ (Gen 7, Gen 8), dòng chạy, lm/W, CRI, nhiệt độ Tc, kích thước; hợp đèn ghép ít mô-đun, chiều cao lắp; bỏ cột số không mở được datasheet.
  - H3: Chip 3030 và COB dòng Lumileds trong đèn highbay
    - Chip SMD 3030 ghép nhiều mắt, COB ghép ít mắt: số mối hàn, độ đều ánh sáng, thay thế; chỉ dùng số quét được.
  - H3: Bảng ước tính số mắt chip theo công suất đèn
    - 50W, 100W, 150W, 200W: số mắt tối thiểu cho từng loại chip theo công suất chip ở dòng chạy bin, driver 90%; tính bằng Python, ghi rõ là ước tính để so sánh, không phải thiết kế.
- H2: So sánh chip Philips với Cree, Samsung, Nichia, Bridgelux, Epistar
  - Bảng theo tiêu chí kiểm chứng được (nước xuất xứ, nhóm chip dùng cho đèn công nghiệp, nguồn thông số); kết luận dạng "Chọn Philips khi..., chọn hãng khác khi..."; dẫn ngắn về bài từng hãng đã có.
- H2: Chip Philips chỉ là một phần hiệu suất của bộ đèn nhà xưởng
  - H3: Từ lm/W của chip đến lm/W của bộ đèn
    - Ví dụ tính bằng Python: chip lm/W lấy từ datasheet, nhân hiệu suất driver, quang học; so với một model đèn Philips trên website HLB (lm, W trang sản phẩm); ghi giả định, không khẳng định model dùng chip nào nếu trang không rõ.
  - H3: Tản nhiệt, môi trường xưởng và hệ số bảo trì
    - MF 0,8, 0,7, 0,6 theo Knowledge 8.2; xưởng nóng, bụi; chip đúng nhưng tản nhiệt kém vẫn giảm sáng nhanh.
- H2: Cách kiểm đèn nhà xưởng ghi "chip Philips"
  - H3: Hồ sơ cần xin trước khi đặt hàng
    - Mã chip đầy đủ, datasheet bản hiện hành, báo cáo LM-80 nếu có, xác nhận của nhà sản xuất đèn; chứng nhận đèn tách riêng chứng nhận chip.
  - H3: Dấu hiệu chip Philips thật và chip OEM mang tên Philips
    - Chữ in trên đế (ảnh bài cũ 1, 2, 10), mã đặt hàng; sản phẩm bán "OEM Philips" không phải bản hãng; không nói xấu hàng OEM, chỉ nêu cách kiểm.
- H2: Lỗi hay gặp khi mua đèn ghi "chip Philips"
  - Chỉ lỗi chưa nằm ở các heading trên: đèn ghi "chip Philips" không kèm mã; lấy lm/W của chip ghi cho cả bộ đèn (dẫn ngắn về H3 tính); nhầm đèn Philips (thương hiệu Signify) với đèn lắp chip Philips; so giá đèn không cùng dòng chạy chip.
- H2: Mua chip Philips rời hay mua đèn dùng chip Philips
  - Bốn đường mua (hãng, nhà phân phối, nhà sản xuất đèn, sàn thương mại) rút gọn theo góc xưởng lắp ráp và nhà thầu; rủi ro hàng giả, không có hồ sơ; HLB phân phối đèn thành phẩm, không bán chip rời.
- H2: Chọn đèn nhà xưởng dùng chip Philips cùng HLB
  - CTA: gửi HLB diện tích xưởng, chiều cao lắp, hãng chip mong muốn; nhận báo giá và dòng đèn Philips, BUFO, B-series phù hợp; gắn link danh mục.
- H2: Câu hỏi thường gặp về chip LED Philips
  - H3: Có nên mua chip Philips rời để thay chip hỏng trong đèn nhà xưởng không?
    - Thay chip cần đúng mã, dòng chạy, mạch nhôm và hàn lại; khuyến nghị gửi hãng bảo hành.
  - H3: Đèn nhà xưởng Philips tại HLB bảo hành bao lâu?
    - Bảo hành Philips theo từng model (Knowledge 1.1), không ghi con số chung.
  - H3: Chip Philips có dùng được cho đèn IP65 ngoài trời không?
    - Chip không có cấp IP; IP thuộc thân đèn và gioăng.
  - H3: Chip Philips có đáng chọn cho xưởng chạy ít giờ không?
    - Chỉ đưa nếu có ví dụ tính theo giờ chạy và điện; không có thì bỏ câu này.

**5. Dữ liệu cần dùng:**
- Datasheet Signify: Fortimo SLM C Gen 8 (ví dụ C 9xx 1211 L22 2828 G8N, C UHE), design-in guide Fortimo SLM (signify.com); chưa đọc được vì môi trường chặn host, cần người dùng cho phép hoặc đưa file.
- Tài liệu Lumileds (lumileds.com): LUXEON 3030, COB; lịch sử công ty. Chưa đọc được (cùng lý do).
- Trang sản phẩm HLB: Philips BY239P LED180 PSU GM G2, BPLCE-200, BNX-150 (https://denlednhaxuongcaocap.com/den-led-nha-xuong-150w/philips-150w/by239p-led180-psu-gm-g2/ và các trang cùng nhóm), quang thông, công suất, ghi chú chip trên trang; chính sách bảo hành lấy ở Knowledge 1.1.
- Thông số chip hãng khác (Cree, Samsung, Nichia, Bridgelux, Epistar): lấy từ bài đã có trên website; chỉ đưa số quét được.
- Giá chip rời: không đưa.

**6. Câu hỏi cho người dùng:**
1. Trang sản phẩm Philips trên website ghi chip không thống nhất: BY239P "chip SMD hãng Philips", BNX-150 "3 chip COB Bridgelux", BPLCE-200 "SMD3030 hãng Philips hoặc Luxeon". HLB có hồ sơ chip (mã chip, datasheet) cho từng model Philips đang bán không? Thông tin này chỉ HLB biết, ảnh hưởng ví dụ tính và CTA.
2. Cho phép môi trường truy cập signify.com và lumileds.com (hoặc gửi datasheet Fortimo SLM, LUXEON 3030) để viết bảng thông số? Không có thì bảng chỉ giữ số đã đọc được.
3. Bài cũ ghi "denlednhaxuongcaocap.com nhập khẩu chip Philips chính hãng, có chứng từ" và "sản xuất đèn LED chip Philips": bài mới bỏ, nói HLB phân phối đèn, không nhập hay bán chip rời. Đồng ý không?
4. Đồng ý không nêu giá chip rời trong bài mới?

**7. Gợi ý link:**
- **Link nội bộ trong bài mới (5):**
  - "chip LED là gì" tới https://denlednhaxuongcaocap.com/tu-van/chip-led-la-gi/ (mở bài, giải thích chip).
  - "chip LED Luxeon" tới https://denlednhaxuongcaocap.com/tu-van/chip-led-luxeon-chinh-hang/ (H3 Hai nhóm, H2 So sánh).
  - "chip LED Samsung" tới https://denlednhaxuongcaocap.com/tu-van/chip-led-samsung/ (H2 So sánh).
  - "đèn LED nhà xưởng Philips" tới https://denlednhaxuongcaocap.com/tu-van/den-led-nha-xuong-philips/ (H2 Lỗi hay gặp, nói đèn thương hiệu Philips).
  - "đèn LED nhà xưởng 150W" tới https://denlednhaxuongcaocap.com/den-led-nha-xuong-150w/ (H2 Chọn đèn cùng HLB).
- **Link ngoài trong bài mới:** 0 (nguồn Signify, Lumileds ghi ở phần C, không link).
- **Link từ bài cũ về bài mới (4):**
  - chip-led-luxeon-chinh-hang (ID 2063): câu nói chip Luxeon thuộc Lumileds, anchor "chip LED Philips".
  - den-led-nha-xuong-philips (ID 2621): câu nói chip trong đèn Philips, anchor "chip LED Philips cho đèn nhà xưởng".
  - chip-led-la-gi (ID 1900): câu nói về hãng chip, anchor "chip LED Philips".
  - chip-led-100w (ID 4357): câu nói chip 100W ghép nhiều mắt, anchor "chip LED Philips cho đèn nhà xưởng".
  - Chọn câu cụ thể khi chèn.

**8. CTA:** khách gửi diện tích xưởng, chiều cao lắp, công suất hoặc số đèn muốn thay, hãng chip mong muốn; HLB trả báo giá, dòng đèn đề xuất (Philips, BUFO, B-series) và hồ sơ chip có thể cấp theo dự án. Số điện thoại và chính sách lấy ở Knowledge 1.1.

**9. Chủ đề nên viết bài riêng:** chip LED Philips 100W, 150W, 200W (đã có bài chip LED 100W, 150W, 200W); cách đọc datasheet Fortimo SLM cho đèn nhà xưởng; Signify và Lumileds: khác nhau thế nào khi chọn đèn.

**10. Ảnh:**
- **Ảnh bài cũ** (10 ảnh, đã xem từng ảnh; ảnh có chữ DENLEDNHAXUONGCAOCAP làm watermark; file gốc ở `anh/Bai_chip-led-philips/_goc/<số>.jpg`):

| Media ID | Link xem | Ảnh cho thấy | Quyết định |
|---|---|---|---|
| 2022 | https://denlednhaxuongcaocap.com/?attachment_id=2022 | COB vuông, in chữ PHILIPS LUMILEDS và mã 1211 trên đế | Dùng ở H3 "Dấu hiệu chip Philips thật và chip OEM mang tên Philips" (cho thấy chữ in trên đế); chú thích chip COB Lumileds, không nêu mã dòng |
| 2020 | https://denlednhaxuongcaocap.com/?attachment_id=2020 | COB vuông chữ PHILIPS trên đế | Dùng ở H3 "Hai nhóm sản phẩm thường bị gọi chung là chip Philips", chú thích trung tính, không nói đúng dòng Fortimo |
| 2019 | https://denlednhaxuongcaocap.com/?attachment_id=2019 | Đèn âm trần tròn | Bỏ: đèn dân dụng, ngoài phạm vi |
| 2025 | https://denlednhaxuongcaocap.com/?attachment_id=2025 | Văn phòng lắp đèn panel | Bỏ: ngoài phạm vi |
| 2016 | https://denlednhaxuongcaocap.com/?attachment_id=2016 | Tấm mạch nhôm trắng có nhiều vị trí chip, chưa gắn chip | Dùng ở H3 "Mô-đun Fortimo SLM và CertaFlux của Signify" nếu xác nhận là mô-đun Signify; chưa xác nhận thì bỏ (ảnh không có chữ nhận dạng) |
| 2018 | https://denlednhaxuongcaocap.com/?attachment_id=2018 | Mô-đun LED Line dạng thanh kèm hai driver, có chữ Philips | Dùng ở H3 "Mô-đun Fortimo SLM và CertaFlux của Signify" làm ảnh minh họa mô-đun Signify; thanh Line khác SLM, chú thích ghi "mô-đun dạng thanh", không ghi tên dòng |
| 2023 | https://denlednhaxuongcaocap.com/?attachment_id=2023 | Bóng compact và bóng bulb Philips, chữ "tiết kiệm 50%" | Bỏ: đèn dân dụng, số 50% không kiểm chứng |
| 2024 | https://denlednhaxuongcaocap.com/?attachment_id=2024 | Cửa hàng thời trang lắp đèn rọi ray | Bỏ: ngoài phạm vi |
| 2017 | https://denlednhaxuongcaocap.com/?attachment_id=2017 | Logo Lazada, Tiki, Sendo, Shopee | Bỏ: logo bên thứ ba, bài mới không nêu tên sàn |
| 2021 | https://denlednhaxuongcaocap.com/?attachment_id=2021 | Chip COB 7x7 mắt, chữ "PHILIPS-7S7P" in bên cạnh, mạch nhôm | Dùng ở H3 "Chip 3030 và COB dòng Lumileds trong đèn highbay" làm ví dụ chip công suất ghép nhiều mắt, chú thích không nêu đúng hãng sản xuất (chữ "PHILIPS-7S7P" là nhãn của người bán, không phải mã Lumileds); hoặc đưa vào H3 "Dấu hiệu chip thật và chip OEM" làm ví dụ nhãn do người bán đặt, tùy người dùng |
- **Chỗ ảnh mới:**
  - H2 "Chọn đèn nhà xưởng dùng chip Philips cùng HLB": ảnh một model Philips trên website HLB (ví dụ BY239P LED180 PSU GM G2, ảnh trang sản phẩm website HLB).
  - H3 "Bảng ước tính số mắt chip theo công suất đèn": bảng có số, không đặt ảnh.
  - H3 "Từ lm/W của chip đến lm/W của bộ đèn": sơ đồ Python chuỗi từ lm/W chip đến lm/W bộ đèn (sơ đồ có số trong bài).
  - H3 "Mô-đun Fortimo SLM và CertaFlux": ảnh mô-đun SLM từ trang hãng (khó có ảnh thật; là hãng khác, người dùng quyết dùng hay không; nếu không thì dùng ảnh 2018).
