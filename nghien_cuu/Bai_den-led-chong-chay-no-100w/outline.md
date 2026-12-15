<!-- Lưu 2026-12-15T14:31; lý do: Tách ghi chú trong ngoặc của H3 xuống dòng riêng (chữ heading không đổi); FAQ 2 thay bằng câu bảo hành theo ghi chú outline (15/12/2026). Sửa outline đã chốt thì lưu lại bằng tools/nghien_cuu.py luu-outline --ly-do -->

**Bước 2: Outline** (15/12/2026: bài TOPLIST các mẫu đang lên Google, nhà sản xuất kiểm ở website hãng; viết lại bài cũ ID 3874, đăng bằng `--update 3874`; chưa có quyết định giữ viết blog từ người dùng ngoài việc giao trong chat, nên mặc định VIET_BLOG)

**1. Loại bài:** toplist mẫu đang lên Google (kèm hướng dẫn chọn ngắn ở cuối). 5 mẫu qua kiểm nhà sản xuất. Không chấm điểm, không "tốt nhất", "bán chạy nhất". Số thứ tự chỉ để đánh mục và không giải thích trong bài; cách chọn mẫu ghi ở phần C.

**2. Phân tích bài đang xếp hạng:**
- Ý bắt buộc (rút từ các trang sản phẩm top, 0 bài blog): công suất 100W, điện áp, quang thông (12.000-13.000 lm), nhiệt độ màu, cấp bảo vệ IP54, IP65 hoặc IP66, kích thước, trọng lượng, vật liệu vỏ, dạng đèn (đèn tròn highbay, đèn pha), nhãn Ex (Ex d, Ex de, Ex nA), nơi dùng (kho hóa chất, xăng dầu, nhà máy sơn), bảo hành, giá lẻ đề xuất.
- Góc khác biệt: (1) bảng so sánh 5 model cùng bộ tiêu chí; người đọc phân biệt các nhãn Ex (cấp bảo vệ thiết bị Gb và Gc, kiểu bảo vệ d, de, nA), thấy mẫu "chống nổ" mà chỉ dùng trong nhà hoặc IP54; (2) ví dụ tính số đèn 100W cho xưởng sơn có trần 5-6 m, tính bằng Python, ghi lý do hệ số bù (MF), kèm khi nào chọn công suất khác; (3) mục lỗi hay gặp: nhầm IP với chống nổ, dùng nhãn Gc ở khu cần Gb, chiều cao lắp vượt khuyến nghị hãng, thiếu hồ sơ chứng nhận.
- Giới hạn: SERP 100% trang sản phẩm nên bài không có "bài blog đối thủ" để vượt; giá trị bài là bảng đối chiếu đã kiểm hãng và hướng dẫn chọn theo khu lắp.

**3. Từ khóa phụ** (tự chọn ở bước SERP):
- Giữ trong bài (tối đa 5, cùng SERP): "đèn chống nổ 100w" (bảng và các H3), "đèn led chống cháy nổ 100w" (mở bài, H1), "đèn highbay chống cháy nổ 100w" (H3 Potech, Athaco), "đèn pha chống cháy nổ 100w" (H3 Paragon), "đèn chống cháy nổ 100w giá" chỉ ở mức khoảng giá lẻ đề xuất, không làm heading.
- Tách bài riêng: "giá đèn chống cháy nổ 100w" (intent báo giá, đã có bài 3979); "đèn chống cháy nổ Philips", "đèn chống cháy nổ Paragon" (theo hãng).
- Bỏ: "đèn pha 100w ngoài trời giá", "bóng đèn led tròn 100w giá", "giá đèn tuýp led 1m2 100w" (lệch sang đèn dân dụng).

**4. Outline**
- H1: Đèn LED chống cháy nổ 100W: so sánh 5 mẫu, nhãn Ex và cách chọn (63 ký tự)
  - SEO title đề xuất: Top 5 đèn LED chống cháy nổ 100W: so sánh thông số, cách chọn (61 ký tự)
  - Mở bài: câu đầu có "đèn led chống cháy nổ 100w"; trả lời nhanh: 100W hợp trần 5-6 m ở xưởng sơn, kho hóa chất, khu xăng dầu; hai dạng (tròn, pha); tên "chống nổ" chưa đủ, phải có nhãn Ex đúng khu. Không tả cách lập danh sách.
  - H2: Bảng so sánh nhanh 5 đèn LED chống cháy nổ 100W
    - Bảng tối đa 5 cột: model, dạng đèn, quang thông, cấp bảo vệ, nhãn Ex. Ô thiếu để "-". Giá viết trong đoạn H3 theo triệu đồng, không thêm cột.
  - H2: Chi tiết 5 mẫu đèn LED chống cháy nổ 100W
    - H3: 1. HALEDCO HLEP1-100w: Ex de II CT6 Gb, IP66
      - đèn tròn D290 x H130 mm, 13.000 lm, 165-265 VAC, chip COB, bảo hành 2 năm, giá lẻ đề xuất từ 2,6 đến 4,8 triệu đồng; HLB phân phối thương hiệu này, đặt ở mục 1 và nói đúng vai trò, không link
    - H3: 2. Potech OHBF8267-100: Ex demb IIC T6 Gb, IP66
      - highbay 12.000 lm, 5,2 kg, góc 90 độ, WF2, -30 đến +50 độ C; từ khóa phụ "đèn highbay chống cháy nổ 100w"; không nêu giá vì trang niêm yết placeholder
    - H3: 3. Paragon BZD129-100: Ex nA e mc IIC T6 Gc, IP66
      - đèn pha, CRI 75, 100-240 V; từ khóa phụ "đèn pha chống cháy nổ 100w"; nhãn Gc hợp Zone 2, không thay cho Gb; giá 14,4 triệu đồng gồm VAT trên trang hãng, ghi ngày
    - H3: 4. Athaco HBCN100W-SMD: Exd II BT4, IP54
      - đèn tròn D230 x H200 mm, hơn 130 lm/W, lắp cao dưới 5 m, bảo hành 24 tháng, giá 1,2 triệu đồng chưa VAT; giá thấp, IP54 thấp hơn: nhắc xin hồ sơ chứng nhận
    - H3: 5. Duhal DCN1002: 13.000 lm, IP65
      - Ø250 x H270 mm, CRI 83, 150-250 V, chỉ dùng trong nhà, không nhãn Ex trong thông số; hợp khu không có khí, bụi cháy
    - Mỗi H3 2-3 câu: điểm khác biệt, hợp khu nào vì sao, lưu ý khi chọn; thông số dồn bảng, không chuỗi thông số mở đoạn.
  - H2: Các mẫu đèn chống cháy nổ 100W khác trên thị trường
    - Một đoạn ngắn nêu loại: Renso REH-N100 (nhãn chỉ ghi "EX"), MPE LEPR-100 (13 đến 16 triệu ở đại lý, trang hãng không còn), Daxinco (ghi "không phát sinh tia lửa"), đèn bulb E40, đèn đường; khi nhận báo giá loại này cần xin hồ sơ hãng và chứng nhận. Không nêu tên cửa hàng cụ thể.
  - H2: Chọn đèn chống cháy nổ 100W theo khu lắp và nhu cầu
    - H3: Chọn dạng đèn theo khu lắp
      - đèn tròn cho trần 4-6 m, đèn pha cho chiếu hướng, cột, bồn; ảnh hưởng chip Cree, Nichia, COB, SMD tới giá: ý Giữ của bài 3874
    - H3: Đọc nhãn Ex, IP và hồ sơ chứng nhận
      - Ex d, de, demb, nA; Gb với Gc; nhóm IIC; cấp T6; Zone 1 và 2; IP không thay cho chống nổ; giấy tờ cần xin: chứng nhận chống nổ, CO, CQ; dẫn bài 3821 cho cấu tạo highbay
    - H3: Ví dụ tính số đèn 100W cho xưởng sơn
      - ước tính, tính bằng Python; mức độ rọi đúng TCVN 7114-1:2008; MF theo môi trường; khi nào chọn công suất khác
    - H3: Lỗi hay gặp khi mua và lắp
      - chỉ lỗi chưa nói ở heading khác: mua theo tên "chống nổ", lắp cao hơn khuyến nghị hãng, đấu nối sai khoang, tự mở khoang nguồn
  - H2: Chọn đèn chống cháy nổ 100W theo từng trường hợp
    - Kết bài "chọn A khi..., chọn B khi...": Zone 1 chọn nhãn Gb; Zone 2 có thể Gc; cần chiếu hướng chọn đèn pha; không có khí cháy thì không cần mẫu chống nổ; CTA.
  - H2: Câu hỏi thường gặp (FAQ)
    - H3: Đèn chống cháy nổ 100W chạy 10 giờ mỗi ngày tốn bao nhiêu điện một tháng?
      - tính: 100W x 10 giờ x 30 ngày
    - H3: Đèn chống cháy nổ 100W bảo hành bao lâu?
      - thay câu metal halide, sodium vì không có nguồn hãng, theo ghi chú outline
    - H3: Đèn chống cháy nổ 100W có lắp ngoài trời được không?
      - chỉ giữ nếu thân bài chưa nói IP và nơi lắp; nếu trùng thì bỏ

**5. Dữ liệu cần dùng và nguồn** (đã mở 15/12/2026, URL ghi ở phần C của bài, không đưa link vào bài):
- HALEDCO HLEP1-100w: haledco.com/den-led/den-led-chong-chay-no/hlep1-100w.html (13.000 lm, IP66, Ex de II CT6 Gb, D290 x H130, 165-265 VAC, PF >0,95, góc 120 độ, bảo hành 2 năm, giá lẻ đề xuất 2.626.965-4.776.300 đ; viết nhãn Ex đúng như trang). Không link sang trang này.
- Potech OHBF8267-100: potech.com.vn/san-pham/den-led-highbay-chong-chay-no-100w/ (12.000 lm, Ex demb IIC T6 Gb, IP66, WF2, góc 90 độ, Ø327,8 x 155,2 mm, 5,2 kg, PF >0,95, CRI >= 80, tiêu chuẩn GB3836.1, GB3836.2).
- Paragon BZD129-100: paragon.com.vn/shop/den-pha-phong-chong-no-eew-100w-bzd129-100/ (IP66, Ex nA e mc IIC T6 Gc, PF 0,95, CRI 75, 5700-6350 K, giá 14.399.000 đ gồm VAT ở trang danh mục hãng).
- Athaco HBCN100W-SMD: athaco.vn/den-chong-no-100w-led (Exd II BT4, SMD, D230 x H200, 85-265 V, IP54 theo thông số công bố, lắp cao dưới 5 m, bảo hành 24 tháng, giá 1.150.000 đ chưa VAT).
- Duhal DCN1002: duhal.com.vn/den-led-cong-nghiep-chong-no-100w-dcn1002 (13.000 lm, 150-250 V, CRI 83, IP65, Ø250 x H270, chỉ dùng trong nhà); giá 7.900.000 đ không khớp mặt bằng nên không dùng.
- Giá: chỉ giá lẻ đề xuất hoặc giá niêm yết trên trang hãng, kèm ngày kiểm tra ở phần C; không giá cửa hàng. HLB không có giá niêm yết chống nổ (CSV không có dòng đèn chống cháy nổ).
- Tiêu chuẩn: độ rọi TCVN 7114-1:2008, QCVN 22:2016/BYT (đã kiểm trong `tieu_chuan_da_kiem.csv`); mã Ex IEC 60079 chưa có trong CSV, chỉ nêu nhãn Ex đúng như trang hãng, không nêu số hiệu IEC nếu chưa tra được.

**6. Câu hỏi cho người dùng:**
1. HLB có bán hoặc nhận cung cấp HALEDCO HLEP1-100w (và model chống nổ nào khác) không? CSV HLB hiện không có dòng chống cháy nổ. Nếu có, mục 1 ghi "HLB phân phối" và CTA báo giá; không có thì toplist là tổng hợp thị trường, CTA chỉ mời tư vấn.
2. Có bổ sung giá, mã, nhãn Ex cho HLEP1-100w vào CSV trước khi viết không? Chưa có thì bài chỉ dùng giá lẻ đề xuất trên trang hãng.
3. Bài 3821 (highbay chống cháy nổ) đã có H2 100W cùng HLEP1-100w và Potech OHBF8267: giữ cả hai mẫu ở bài này (mặc định) hay thay Potech bằng mẫu khác để bớt trùng?

**7. Gợi ý link:**
- Link nội bộ trong bài mới:
  - "đèn chống cháy nổ là gì" -> /tu-van/den-chong-chay-no-la-gi/ (H3 đọc nhãn Ex)
  - "tiêu chuẩn đèn chống cháy nổ" -> /tu-van/tieu-chuan-den-chong-chay-no/ (H3 đọc nhãn Ex và IP)
  - "đèn LED highbay chống cháy nổ" -> /tu-van/den-led-highbay-chong-chay-no/ (H3 chọn dạng đèn, một câu dẫn cấu tạo highbay)
  - "đèn chống cháy nổ 50W" -> /tu-van/den-led-chong-chay-no-50w/ (H3 ví dụ tính khi cần công suất khác)
  - Danh mục: "đèn LED nhà xưởng 100W" -> https://denlednhaxuongcaocap.com/den-led-nha-xuong-100w/ (khu thường không có khí hoặc bụi cháy nổ). Website chưa có danh mục chống cháy nổ nên chỉ 1 link danh mục.
- Link ngoài: 0 (chỉ khi dẫn tiêu chuẩn cần nguồn).
- Link từ bài cũ về bài mới (phần C khi viết):
  - /tu-van/den-led-highbay-chong-chay-no/ (3821): đoạn mức 100W, anchor "đèn LED chống cháy nổ 100W"
  - /tu-van/den-led-chong-chay-no-50w/ và /tu-van/den-chong-chay-no-250w/: đoạn công suất lân cận, anchor "đèn LED chống cháy nổ 100W"
  - /tu-van/den-chong-chay-no-la-gi/: phần cách chọn, anchor "đèn chống cháy nổ 100W dùng cho khu nào"

**8. CTA:** bạn gửi loại khu vực (khí, hơi dung môi hay bụi), kích thước phòng, chiều cao lắp; chúng tôi gợi ý dạng đèn, số lượng và cách bố trí. Chỉ nhắc báo giá, cung cấp model cụ thể khi người dùng xác nhận câu hỏi 1.

**9. Chủ đề nên viết bài riêng:** "giá đèn chống cháy nổ 100w" (khi có sản phẩm và giá niêm yết; hiện có bài 3979); "đèn chống cháy nổ Philips", "đèn chống cháy nổ Paragon" (so sánh theo hãng); trang danh mục đèn chống cháy nổ khi website có sản phẩm.

**10. Ảnh:**

*Ảnh bài cũ (ID 3874, 8 ảnh, đã xem từng ảnh ở `anh/Bai_den-led-chong-chay-no-100w/_goc/`; mọi ảnh có watermark chữ "DENLEDNHAXUONGCAOCAP" trên ảnh, ảnh dùng lại thì cần lấy bản sạch hoặc chấp nhận watermark):*

| Media ID | Link xem ảnh | Ảnh cho thấy gì | Dùng ở heading / Bỏ |
|---|---|---|---|
| 3875 | https://denlednhaxuongcaocap.com/?attachment_id=3875 | Ảnh chụp thật đèn tròn vỏ vàng, nhìn nghiêng, có ty treo và dây | Dùng: H3 "1. HALEDCO HLEP1-100w" (đèn tròn chống nổ, chụp thật; người dùng xác nhận đúng model HLEP1-100w trước khi dùng, nếu không thì chuyển sang H3 "Chọn dạng đèn theo khu lắp") |
| 3876 | https://denlednhaxuongcaocap.com/?attachment_id=3876 | Highbay UFO màu đen, không có nhãn Ex | Bỏ: là highbay thường, không phải đèn chống nổ, dễ gây hiểu nhầm với nội dung bài |
| 3878 | https://denlednhaxuongcaocap.com/?attachment_id=3878 | Đèn tròn vỏ vàng nhìn mặt dưới, 3 chip COB | Bỏ: trùng dạng đèn tròn vỏ vàng với 3877, ảnh 3877 thấy rõ ty treo hơn (dự phòng: dùng 3878 nếu muốn minh họa chip COB ở H3 "Chọn dạng đèn theo khu lắp") |
| 3877 | https://denlednhaxuongcaocap.com/?attachment_id=3877 | Đèn tròn vỏ vàng, ty treo chữ U, mặt kính mờ | Dùng: H3 "Chọn dạng đèn theo khu lắp" (đèn tròn treo trần 4-6 m) |
| 3879 | https://denlednhaxuongcaocap.com/?attachment_id=3879 | Đèn tròn chống nổ vỏ xám, viền cam, hộp đấu nối phía trên | Dùng: H3 "Đọc nhãn Ex, IP và hồ sơ chứng nhận" (thấy hộp đấu nối, khoang nguồn); ảnh nền đen, cần xử lý nền khi dùng |
| 6232 | https://denlednhaxuongcaocap.com/?attachment_id=6232 | Đèn bulb chống nổ có lồng bảo vệ, vỏ xanh nhạt | Dùng: H2 "Các mẫu đèn chống cháy nổ 100W khác trên thị trường" (loại bulb E40) |
| 6231 | https://denlednhaxuongcaocap.com/?attachment_id=6231 | Đèn đường LED chống nổ vỏ vàng, 2 module | Bỏ: bài không có H3 về đèn đường; chỉ nhắc 1 loại ở H2 "Mẫu khác", đã có ảnh bulb, tránh dư |
| 6233 | https://denlednhaxuongcaocap.com/?attachment_id=6233 | Đèn pha LED chống nổ vỏ vàng, mặt phẳng nhiều LED SMD, ty xoay | Dùng: H3 "Chọn dạng đèn theo khu lắp" (đèn pha chiếu hướng) |

Tổng: dùng 5 ảnh (3875, 3877, 3879, 6232, 6233), bỏ 3 ảnh (3876, 3878, 6231).

*Chỗ ảnh mới (theo H2/H3 của mục 4; H2 không H3 có 1 ảnh, mỗi H3 ưu tiên 1 ảnh, FAQ và kết bài không cần):*
- H2 "Bảng so sánh nhanh 5 đèn LED chống cháy nổ 100W": khó có ảnh thật. Nội dung là bảng thông số, không có cảnh thật tương ứng; không đặt ảnh vẽ.
- H3 "1. HALEDCO HLEP1-100w": đèn tròn Ex de nhìn chính diện, thấy nhãn mác nếu có. Nguồn: ảnh sản phẩm trang HALEDCO HLEP1-100w (hãng HLB phân phối); phương án dự phòng là ảnh cũ 3875.
- H3 "2. Potech OHBF8267-100": highbay chống nổ nhìn toàn thân. Nguồn: ảnh trang hãng Potech (hãng khác).
- H3 "3. Paragon BZD129-100": đèn pha phòng nổ nhìn toàn thân. Nguồn: ảnh trang hãng Paragon (hãng khác).
- H3 "4. Athaco HBCN100W-SMD": đèn tròn Exd nhìn toàn thân. Nguồn: ảnh trang hãng Athaco (hãng khác).
- H3 "5. Duhal DCN1002": đèn tròn công nghiệp, dùng trong nhà. Nguồn: ảnh trang hãng Duhal (hãng khác).
- H2 "Các mẫu đèn chống cháy nổ 100W khác trên thị trường": đèn bulb E40 có lồng bảo vệ. Nguồn: ảnh cũ 6232 (website HLB).
- H3 "Chọn dạng đèn theo khu lắp": cặp đèn tròn treo trần (ảnh cũ 3877) và đèn pha chiếu hướng (ảnh cũ 6233). Nguồn: ảnh cũ website HLB.
- H3 "Đọc nhãn Ex, IP và hồ sơ chứng nhận": cận cảnh nhãn thông số Ex trên thân đèn hoặc hộp đấu nối. Nguồn: ảnh cũ 3879 (thấy hộp đấu nối) hoặc ảnh nhãn Ex trên trang hãng (hãng khác).
- H3 "Ví dụ tính số đèn 100W cho xưởng sơn": khó có ảnh thật. Cảnh xưởng sơn lắp đèn chống nổ không có ảnh thật nguồn rõ ràng; sơ đồ bố trí chỉ vẽ được nên không đặt chỗ ảnh.
- H3 "Lỗi hay gặp khi mua và lắp": khó có ảnh thật. Lỗi đấu nối, mở khoang nguồn không có ảnh thật được cấp phép; không đặt chỗ ảnh.
- H2 "Chọn đèn chống cháy nổ 100W theo từng trường hợp": đây là kết bài kèm CTA, không đặt ảnh.

Tóm tắt: ảnh cũ dùng 5, bỏ 3; chỗ ảnh mới 8 (5 ở toplist, 1 ở mục "Mẫu khác", 2 ở H3 chọn dạng đèn và đọc nhãn Ex), trong đó 4 chỗ "hãng khác" (Potech, Paragon, Athaco, Duhal) và 1 chỗ HALEDCO (HLB phân phối); khó có ảnh thật 3 chỗ (bảng so sánh, ví dụ tính, lỗi hay gặp).
