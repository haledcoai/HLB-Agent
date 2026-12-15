<!-- Lưu 2026-12-15T14:31; lý do: Tách ghi chú trong ngoặc của H3 xuống dòng riêng (chữ heading không đổi); bỏ FAQ bảo hành vì thân bài đã nêu, theo ghi chú outline (15/12/2026). Sửa outline đã chốt thì lưu lại bằng tools/nghien_cuu.py luu-outline --ly-do -->

**Bước 2: Outline** (15/12/2026; viết lại bài cũ ID 3865, đăng bằng `--update 3865`, giữ URL; mặc định VIET_BLOG theo giao việc)

**1. Loại bài:** hướng dẫn chọn kèm so sánh ba nhóm hàng (Philips ATEX chính hãng, bộ đèn hãng khác dùng linh kiện Philips, hàng ghi "OEM Philips"). Không toplist chấm điểm, không "bán chạy nhất". Intent theo hãng.

**2. Phân tích bài đang xếp hạng:**
- Ý bắt buộc (rút từ 8 trang sản phẩm top, 0 bài blog): công suất, quang thông, nhóm khí IIA, IIB, IIC, cấp nhiệt T, Zone 1 và 2, IP, vật liệu vỏ, dạng đèn (tuýp 1,2 m, đèn pha, highbay), khu dùng (trạm xăng, kho hóa chất, nhà máy gỗ), bảo hành, giá.
- Góc khác biệt: (1) phân biệt ba nhóm "Philips chống nổ": Philips (Signify) chỉ làm ATEX cho Zone 2 và 22, nên khu Zone 1 phải dùng hãng khác, còn bộ đèn "dùng bóng Philips" thì nhãn Ex là của bộ đèn, không phải của Philips; (2) bảng thông số mẫu Philips ATEX có nguồn Signify, ví dụ tính số bộ cho một kho cụ thể (Python, MF theo môi trường); (3) cách kiểm hàng: mã đặt hàng tra trên trang Signify, nhãn Ex trên thân, hồ sơ chứng nhận.
- Giới hạn: SERP không có bài blog đối thủ; giá trị bài là phân loại đã kiểm nguồn và hướng dẫn chọn theo khu.

**3. Từ khóa phụ:**
- Giữ trong bài (tối đa 5, cùng SERP): "đèn chống nổ philips", "đèn led chống cháy nổ philips", "bộ đèn chống nổ philips", "philips atex".
- Tách bài riêng: "giá đèn chống cháy nổ" (bài 3979), "đèn highbay philips" (bài 5858), "bóng đèn cao áp philips" (loại bóng khác).
- Bỏ: "đèn pha oem philips" (không có thông số xác minh).

**4. Outline**
- H1: Đèn chống cháy nổ Philips: loại chính hãng, OEM và cách chọn (60 ký tự)
  - SEO title đề xuất: Đèn chống cháy nổ Philips: phân biệt hàng chính hãng và OEM (59 ký tự)
  - Mở bài: câu đầu có "đèn chống cháy nổ philips"; trả lời nhanh: Philips làm ATEX cho Zone 2 và 22, phần lớn hàng trên thị trường là bộ đèn hãng khác dùng bóng hoặc chip Philips; chọn theo nhãn Ex và khu lắp, không theo chữ Philips trên tên.
  - H2: Bảng so sánh nhanh ba nhóm đèn chống cháy nổ Philips
    - Bảng tối đa 5 cột: nhóm, ai làm nhãn Ex, Zone dùng được, hồ sơ cần xin, ví dụ model. Ô thiếu để "-".
  - H2: Philips ATEX chính hãng của Signify
    - H3: Pacific LED gen5 WT492C: dạng máng dài (48,5 W, 8.000 lm, 165 lm/W, IP66, IK08, Zone 2 và 22, -25 đến +45 độ C, 1.810 mm, bảo hành 5 năm, DALI); hợp phòng pin, kho bột, hành lang; 2-3 câu điểm khác biệt, lưu ý UV và ánh nắng.
    - H3: Pacific LED gen4 và GentleSpace ATEX 2/22
      - gen4 dải 2.300-8.000 lm, L70B50 70.000 h; GentleSpace dạng highbay 13-34 klm thay HPI 250 và 400 W; ghi rõ số liệu lấy từ brochure ATEX của Philips, kiểm lại bản gen4 khi viết
    - H3: Giới hạn: Philips ATEX chỉ Zone 2 và 22
      - Zone 1 không có; chuyển sang nhóm Ex d hoặc Ex e hãng khác; nhắc tiêu chuẩn ở link nội bộ, không giải thích lại
  - H2: Bộ đèn chống nổ hãng khác dùng bóng, chip Philips
    - H3: Bộ tuýp 1,2 m dùng bóng LED Philips
      - ví dụ HTExd120 với bóng 20W, nhóm IIA, IIB; nhãn Ex thuộc vỏ bộ đèn, bóng Philips chỉ là nguồn sáng; không nêu giá cửa hàng
    - H3: Đèn pha, highbay ghi "chip Philips"
      - ví dụ Zalaa 250W Exd IIC T6, IP66; chip không làm đèn thành hàng Philips; hỏi hồ sơ chứng nhận của đèn, không chỉ của chip; liên quan ý "chip Philips" ở bài nội bộ 2015
    - H3: Hàng ghi "OEM Philips"
      - nêu cách nhận biết: không có model Signify, thông số thiếu, không có tem; cách xử lý khi nhận báo giá
  - H2: Chọn đèn chống cháy nổ Philips theo khu lắp
    - H3: Khu Zone 2 và 22
      - kho bột, phòng pin, hành lang, trạm bơm ít rò rỉ): Philips ATEX; ví dụ tính số bộ WT492C cho kho 10 x 6 m (ước tính, Python, TCVN 7114-1:2008, MF theo Knowledge 8.2, ghi lý do
    - H3: Khu Zone 1 (phòng sơn, bồn chứa, trạm nạp): chọn đèn Ex d hoặc Ex e của hãng có hồ sơ cho Zone 1; bộ đèn "dùng bóng Philips" chỉ chọn khi hồ sơ ghi đúng Zone
    - H3: Trần cao và chiếu điểm
      - GentleSpace ATEX thay đèn cao áp 250-400 W; dạng pha hãng khác khi Zone 1
  - H2: Cách kiểm đèn Philips chống nổ trước khi mua
    - H3: Kiểm mã đặt hàng và hồ sơ
      - mã đặt hàng 12 chữ số tra trên trang Signify, tem, chứng nhận ATEX hoặc IECEx, CO, CQ; IP không thay cho chống nổ
    - H3: Lỗi hay gặp khi mua
      - chỉ lỗi chưa nói ở heading khác: tin bảng "chip Philips, IECEx" không model, bóng LED thay được vào chụp chống nổ, lắp Philips ATEX ngoài nắng, bỏ qua T cấp nhiệt
  - H2: Chọn đèn chống cháy nổ Philips theo từng trường hợp
    - Kết bài "chọn A khi..., chọn B khi...", HLB nói đúng vai trò (phân phối đèn nhà xưởng Philips thường, tư vấn chọn), CTA.
  - H2: Câu hỏi thường gặp (FAQ)
    - H3: Đèn chống cháy nổ Philips giá bao nhiêu?
      - giá Philips ATEX không công khai tại Việt Nam, xin báo giá dự án; tách bài báo giá
    - H3: Đèn LED nhà xưởng Philips thường lắp được ở nhà máy hóa chất không?
      - Không: thiếu nhãn Ex; chỉ dùng ở khu không có khí, hơi, bụi cháy nổ

**5. Dữ liệu cần dùng và nguồn** (đã mở 15/12/2026, URL ghi ở phần C, không link trong bài):
- Signify trang sản phẩm Pacific LED Gen5 910925868707 (signify.com/global/prof/indoor-luminaires/waterproof-and-cleanroom/waterproof-luminaires/philips-pacific-led-gen5/910925868707_EU/product): thông số WT492C 80S ở mục 4.
- Brochure Philips ATEX 2/22 (assets.signify.com .../20200318-philips-industry-lighting-atex-sv.pdf, tiếng Thụy Điển): hai họ GentleSpace gen3 và Pacific LED gen4 ATEX 2/22; kiểm lại bản gen4 hiện hành trước khi viết.
- Nhóm linh kiện Philips: bongdenphilips.net (HTExd120), denchieusangled.vn (Zalaa 250W), elmall.vn (OEM) làm ví dụ phân loại, không nêu giá cửa hàng, không link.
- Giá: Philips ATEX chưa có giá công khai; không đưa giá, trừ khi người dùng cung cấp.
- Đối chiếu HLB: `loc_san_pham.py "chống cháy nổ philips"` 15/12/2026: CSV chỉ có Philips BNX-100 (đèn nhà xưởng thường, IP40), không có đèn chống cháy nổ.
- Tiêu chuẩn: độ rọi TCVN 7114-1:2008, QCVN 22:2016/BYT (đã kiểm trong `tieu_chuan_da_kiem.csv`); mã IEC 60079 chỉ nêu nếu tra được từ nguồn.

**6. Câu hỏi cho người dùng:**
1. HLB có nhập hoặc báo giá được đèn Philips ATEX (Pacific LED gen5 WT492C, GentleSpace ATEX) qua Signify Việt Nam không? Có thì CTA báo giá model cụ thể; không thì CTA chỉ mời tư vấn chọn loại và hồ sơ.
2. Bài cũ 3865 đang ghi giá 2023 và hotline cũ: đồng ý thay toàn bộ bằng nội dung mới như outline này (không giữ bảng 30W-200W)?

**7. Gợi ý link:**
- Link nội bộ trong bài mới:
  - "đèn chống cháy nổ là gì" -> /tu-van/den-chong-chay-no-la-gi/ (mở bài hoặc H3 kiểm hồ sơ)
  - "tiêu chuẩn đèn chống cháy nổ" -> /tu-van/tieu-chuan-den-chong-chay-no/ (H3 giới hạn Zone 2 và 22)
  - "chip LED Philips" -> /tu-van/chip-led-philips-chinh-hang/ (H3 đèn pha ghi chip Philips)
  - "đèn LED nhà xưởng Philips" -> /tu-van/den-led-nha-xuong-philips/ (FAQ về đèn Philips thường)
  - Danh mục: "đèn LED nhà xưởng 100W" -> https://denlednhaxuongcaocap.com/den-led-nha-xuong-100w/ (khu không có khí, bụi cháy nổ). Website chưa có danh mục chống cháy nổ nên chỉ 1 link danh mục.
- Link ngoài: 0.
- Link từ bài cũ về bài mới (phần C khi viết):
  - /tu-van/den-chong-chay-no-la-gi/ (phần cách chọn, anchor "đèn chống cháy nổ Philips")
  - /tu-van/den-led-nha-xuong-philips/ (đoạn đèn dùng ở khu nguy hiểm, anchor "đèn chống cháy nổ Philips")
  - /tu-van/den-chong-chay-no-40w/ (đoạn so sánh hãng, anchor "đèn chống cháy nổ Philips")
  - /tu-van/den-led-highbay-chong-chay-no/ (đoạn trần cao, anchor "Philips GentleSpace ATEX")

**8. CTA:** bạn gửi loại khu vực (khí, hơi dung môi hay bụi), Zone nếu đã phân loại, kích thước, chiều cao lắp; chúng tôi gợi ý nhóm đèn, số lượng và hồ sơ cần xin. Chỉ nhắc báo giá model Philips ATEX khi người dùng xác nhận câu hỏi 1.

**9. Chủ đề nên viết bài riêng:** "giá đèn chống cháy nổ Philips" (khi có giá Signify hoặc nhà phân phối); "đèn chống cháy nổ Zone 1 và Zone 2" (so sánh theo vùng); trang danh mục đèn chống cháy nổ khi website có sản phẩm.

**10. Ảnh:** (15/12/2026)
- **Ảnh bài cũ** (ID 3865, đã tải về `anh/Bai_den-chong-chay-no-philips/_goc/` và xem từng ảnh; ảnh đều có chữ mờ denlednhaxuongcaocap, không thấy logo hay tem Philips trên thân đèn nên alt chỉ tả hình dạng):

| Media ID | Link xem ảnh | Ảnh cho thấy gì | Dùng ở heading hoặc bỏ |
|---|---|---|---|
| 3867 | https://denlednhaxuongcaocap.com/?attachment_id=3867 | Đèn pha tròn thân vàng, một nguồn sáng ở giữa, có giá treo chữ U, dây điện | Bỏ: trùng dạng với 3868, ảnh cũ gắn nhãn "50w" theo bảng giá 2023 đã bỏ |
| 3868 | https://denlednhaxuongcaocap.com/?attachment_id=3868 | Đèn pha tròn thân vàng, nhìn nghiêng, một nguồn sáng ở giữa, vỏ tản nhiệt hình nan | Dùng: H3 "Đèn pha, highbay ghi 'chip Philips'" (alt: Đèn pha chống nổ thân vàng dạng tròn, một nguồn sáng ở giữa) |
| 3869 | https://denlednhaxuongcaocap.com/?attachment_id=3869 | Mặt trước đèn tròn thân vàng, ba nguồn sáng | Bỏ: trùng dạng với 3870, ảnh cũ gắn nhãn "150w" theo bảng giá cũ |
| 3870 | https://denlednhaxuongcaocap.com/?attachment_id=3870 | Đèn tròn thân vàng nhìn nghiêng, bốn nguồn sáng có mặt kính | Dùng: H3 "Trần cao và chiếu điểm" (alt: Đèn dạng highbay tròn thân vàng bốn nguồn sáng, lắp trần cao) |
| 3871 | https://denlednhaxuongcaocap.com/?attachment_id=3871 | Bộ đèn tuýp dài thân xanh lục, lồng bảo vệ, hai đầu hộp nối | Bỏ: trùng dạng với 3872, ảnh nền trắng kém rõ hơn |
| 3872 | https://denlednhaxuongcaocap.com/?attachment_id=3872 | Bộ đèn tuýp dài, lồng bảo vệ bằng dây thép, hộp nối ở hai đầu | Dùng: H3 "Bộ tuýp 1,2 m dùng bóng LED Philips" (alt: Bộ đèn chống nổ dạng tuýp dài có lồng bảo vệ, hộp nối hai đầu) |

  Tổng: dùng 3 ảnh (3868, 3870, 3872), bỏ 3 ảnh (3867, 3869, 3871). Ảnh đại diện lấy ảnh mới (không dùng 3869 như bài cũ vì là ảnh pha vàng không xác nhận được hãng).

- **Chỗ ảnh mới:**

| Heading | Ảnh cần cho thấy gì | Nguồn dự kiến |
|---|---|---|
| Ảnh đại diện (đầu bài) | Máng Pacific LED gen5 WT492C nhìn tổng thể | ảnh trang hãng Philips (Signify, WT492C) |
| H2 Bảng so sánh nhanh ba nhóm đèn chống cháy nổ Philips | Sơ đồ ba nhóm hàng đặt cạnh Zone 1, 2, 22 mà mỗi nhóm dùng được | sơ đồ Python |
| H3 Pacific LED gen5 WT492C | Máng WT492C ở góc nhìn khác (đầu đèn, nắp, phụ kiện treo) | ảnh trang hãng Philips (Signify, WT492C) |
| H3 Pacific LED gen4 và GentleSpace ATEX 2/22 | Đèn GentleSpace ATEX dạng highbay | ảnh trang hãng Philips (brochure ATEX 2/22, GentleSpace) |
| H3 Giới hạn: Philips ATEX chỉ Zone 2 và 22 | Sơ đồ Zone 1, 2, 22 với phần Philips ATEX phủ | sơ đồ Python |
| H3 Bộ tuýp 1,2 m dùng bóng LED Philips | Ảnh bài cũ 3872 (xem bảng trên) | ảnh bài cũ media 3872 |
| H3 Đèn pha, highbay ghi "chip Philips" | Ảnh bài cũ 3868 (xem bảng trên) | ảnh bài cũ media 3868 |
| H3 Hàng ghi "OEM Philips" | Không đặt ảnh | khó có ảnh thật: không có sản phẩm cụ thể để chụp, chỉ chụp màn hình báo giá của cửa hàng khác thì không đưa lên bài |
| H3 Khu Zone 2 và 22 | Sơ đồ mặt bằng kho 10 x 6 m với vị trí các bộ WT492C theo kết quả tính | sơ đồ Python |
| H3 Khu Zone 1 | Phòng sơn, bồn chứa hoặc trạm nạp lắp đèn Ex d, Ex e | khó có ảnh thật: HLB chưa có ảnh công trình Zone 1, ảnh trang hãng khác dễ lẫn nhãn Ex không kiểm được |
| H3 Trần cao và chiếu điểm | Ảnh bài cũ 3870 (xem bảng trên) | ảnh bài cũ media 3870 |
| H3 Kiểm mã đặt hàng và hồ sơ | Tem hoặc nhãn Ex trên thân đèn, mã đặt hàng | khó có ảnh thật: tem Philips ATEX thật cần mẫu hàng; có ảnh nhãn trên trang Signify thì dùng, không thì bỏ chỗ này |
| H3 Lỗi hay gặp khi mua | Không đặt ảnh | khó có ảnh thật: lỗi mua hàng không có cảnh để chụp |
| H2 Chọn đèn chống cháy nổ Philips theo từng trường hợp, FAQ | Không cần ảnh (kết bài, FAQ) | - |

  Tổng: 13 chỗ ảnh mới liệt kê, gồm 3 chỗ dùng ảnh bài cũ, 4 chỗ ảnh trang hãng Philips (kể cả ảnh đại diện), 3 sơ đồ Python, 0 chỗ hãng khác, 4 chỗ khó có ảnh thật (OEM, Zone 1, kiểm mã, lỗi hay gặp).
