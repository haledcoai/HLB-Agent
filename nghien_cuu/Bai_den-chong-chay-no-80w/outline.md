<!-- Lưu 2026-12-15T14:28; lý do: Tách ghi chú trong ngoặc của H3 xuống dòng riêng (chữ heading không đổi); FAQ 3 thay bằng câu nhiệt độ môi trường theo ghi chú outline (15/12/2026). Sửa outline đã chốt thì lưu lại bằng tools/nghien_cuu.py luu-outline --ly-do -->

**Bước 2: Outline** (15/12/2026: bài TOPLIST các mẫu đang lên Google, nhà sản xuất kiểm ở website hãng; viết lại bài cũ ID 3935, đăng bằng `--update 3935`; mặc định VIET_BLOG theo giao việc trong chat)

**1. Loại bài:** toplist mẫu đang lên Google (kèm hướng dẫn chọn ngắn ở cuối). 4 mẫu qua kiểm nhà sản xuất. Không chấm điểm, không "tốt nhất", "bán chạy nhất". Số thứ tự chỉ để đánh mục và không giải thích trong bài; cách chọn mẫu ghi ở phần C.

**2. Phân tích bài đang xếp hạng:**
- Ý bắt buộc (rút từ các trang sản phẩm top, 0 bài blog): công suất 80W, điện áp, quang thông (9.600-10.400 lm), nhiệt độ màu, cấp bảo vệ IP66, kích thước, trọng lượng, vật liệu vỏ, dạng đèn (highbay tròn), nhãn Ex (Ex d, Ex de, Ex db), nơi dùng (kho xăng dầu, hóa chất, trạm bơm, nhà máy điện), bảo hành, giá lẻ đề xuất.
- Góc khác biệt: (1) bảng so sánh 4 model cùng bộ tiêu chí, chỉ ra điểm hay bị nhầm khi đọc nhãn: Ex d, Ex de, Ex db khác nhau ở cách bảo vệ khoang đấu dây và khoang nguồn; một mẫu có thêm nhãn bụi (Ex tb); quang thông, điện áp, bảo hành mỗi nơi ghi một kiểu; (2) ví dụ tính số bộ cho kho 10 x 15 m trần 6 m (ước tính, tính bằng Python, ghi lý do hệ số bù MF) và khi nào 80W không đủ; (3) mục lỗi hay gặp chỉ gồm lỗi chưa nói ở heading khác: dùng đèn nhà xưởng thường có IP66 ở khu có hơi dung môi, bỏ qua hồ sơ chứng nhận, đấu nối sai khoang, tự mở khoang nguồn.
- Giới hạn: SERP 100% trang sản phẩm nên bài không có "bài blog đối thủ" để vượt; giá trị bài là bảng đối chiếu đã kiểm hãng và hướng dẫn chọn theo khu lắp.

**3. Từ khóa phụ** (tự chọn ở bước SERP):
- Giữ trong bài (tối đa 5, cùng SERP): "đèn chống cháy nổ 80w" (mở bài, bảng), "đèn chống nổ 80w" (bảng và đoạn model), "đèn highbay chống cháy nổ 80w" (H3 Potech, HALEDCO), "bộ đèn chống nổ 80w" (H3 chọn dạng đèn).
- Tách bài riêng: "giá đèn chống cháy nổ 80w" (intent báo giá; chỉ nêu khoảng giá lẻ đề xuất trong đoạn model); "đèn chống cháy nổ Philips" (theo hãng).
- Bỏ: "đèn led nhà xưởng 80w", "đèn pha chống cháy nổ 80w" lẻ (lệch intent).

**4. Outline**
- H1: Đèn LED chống cháy nổ 80W: so sánh 4 mẫu, nhãn Ex và cách chọn (62 ký tự)
  - SEO title đề xuất: Top 4 đèn LED chống cháy nổ 80W: so sánh thông số, cách chọn (60 ký tự)
  - Mở bài: câu đầu có "đèn led chống cháy nổ 80w"; trả lời nhanh: 80W (khoảng 10.000 lm) hợp kho, xưởng sơn, trạm bơm có trần 4-8 m; điểm cần đọc trước là nhãn Ex và cấp bảo vệ; bài so sánh 4 model. Không tả cách lập danh sách.
  - H2: Bảng so sánh nhanh 4 đèn chống cháy nổ 80W
    - Bảng tối đa 5 cột: model, quang thông, cấp bảo vệ, nhãn Ex, kích thước. Ô thiếu để "-". Giá lẻ đề xuất (HALEDCO) viết trong đoạn H3 theo triệu đồng, không thêm cột.
  - H2: Chi tiết 4 mẫu đèn chống cháy nổ 80W
    - H3: 1. HALEDCO HLEP1-80w: Ex de II CT6 Gb, IP66
      - 10.400 lm, D290 x H130 mm, 165-265 VAC, Ra 85, bảo hành 2 năm, khoảng giá lẻ đề xuất 2,5-4,5 triệu đồng; HLB phân phối thương hiệu này, đặt ở mục 1 và nói đúng vai trò, không link
    - H3: 2. HALEDCO HLEP2-80: Ex de II CT6 Gb, IP66
      - 10.400 lm, Dia 270 x H 170 mm, 85-265 VAC, Ra > 70, khác HLEP1 ở dải điện áp rộng hơn và Ra thấp hơn, khoảng giá lẻ đề xuất 2,3-4,1 triệu đồng
    - H3: 3. Potech OHBF8231-80: Ex d IIC T6, IP66, WF2
      - highbay 9.600 lm, Ø230 x 314 mm, 6,4 kg, 100-305 V, nhiệt độ môi trường -30 đến +50 độ C; hợp trần cao, điện lưới dao động; không nêu giá vì trang niêm yết placeholder
    - H3: 4. Paragon BZD130-80: Ex db IIC T5/T6 Gb và Ex tb IIIC T95°C Db, IP66
      - 260 x 250 mm, CRI > 75, 5500K; có nhãn cho cả khí và bụi nên hợp kho bột, xưởng bụi cháy; trang hãng không ghi quang thông, giá: không nêu
    - Mỗi H3 2-3 câu: điểm khác biệt, hợp khu nào vì sao, lưu ý khi chọn; thông số dồn bảng, không chuỗi thông số mở đoạn.
  - H2: Các mẫu đèn chống cháy nổ 80W khác trên thị trường
    - Một đoạn ngắn nêu loại: mẫu của Hasoco (HSEP), MPE LEPL-80, TKD EXP 80W và mẫu bán qua đại lý chưa kiểm được trang nhà sản xuất; khi nhận báo giá loại này cần xin hồ sơ hãng và chứng nhận. Không nêu tên cửa hàng cụ thể.
  - H2: Chọn đèn chống cháy nổ 80W theo khu lắp và nhu cầu
    - H3: Chọn dạng đèn và linh kiện theo khu lắp
      - highbay tròn cho trần cao, đèn dạng thẳng cho hành lang; chip Cree, Nichia, Osram, Bridgelux so với Epistar, nguồn Meanwell hoặc Done ảnh hưởng giá và độ bền: ý Giữ của bài 3935
    - H3: Đọc nhãn Ex, IP và hồ sơ chứng nhận
      - Ex d, Ex de, Ex db, Ex tb cho bụi, nhóm IIC, cấp T6; Zone 1 và 2; IP không thay cho chống nổ; giấy tờ cần xin: chứng nhận chống nổ, CO, CQ
    - H3: Ví dụ tính số bộ cho kho 10 x 15 m, trần 6 m
      - ước tính, tính bằng Python; độ rọi theo TCVN 7114-1:2008; MF theo môi trường; khi nào 80W không đủ, lên đèn công suất lớn hơn
    - H3: Lỗi hay gặp khi mua và lắp
      - chỉ lỗi chưa nói ở heading khác: mua theo tên "chống nổ", đấu nối sai khoang, tự mở khoang nguồn, trọng lượng lớn cần giá treo đủ chịu tải và thợ có kinh nghiệm: ý Giữ của bài 3935
  - H2: Chọn đèn chống cháy nổ 80W theo từng trường hợp
    - Kết bài "chọn A khi..., chọn B khi...": trần cao và điện áp dao động chọn dải 100-305 V; cần nhãn bụi chọn mẫu có Ex tb; ưu tiên mẫu có giá lẻ tham khảo thì chọn HALEDCO; cần công suất lớn hơn; CTA.
  - H2: Câu hỏi thường gặp (FAQ)
    - H3: Đèn chống cháy nổ 80W thay được đèn chống nổ cao áp 150W không?
    - H3: Đèn chống cháy nổ 80W chạy 10 giờ mỗi ngày tốn bao nhiêu điện một tháng?
      - tính: 80W x 10 giờ x 30 ngày
    - H3: Đèn chống cháy nổ 80W lắp ở nơi nhiệt độ môi trường trên 50 độ C được không?
      - thay câu nhãn bụi vì thân bài đã nói Ex tb, theo ghi chú outline
      - chỉ giữ nếu thân bài chưa nói nhãn bụi; nếu trùng thì thay bằng câu về nhiệt độ môi trường

**5. Dữ liệu cần dùng và nguồn** (đã mở 15/12/2026, URL ghi ở phần C của bài, không đưa link vào bài):
- HALEDCO HLEP1-80w: haledco.com/den-led/den-led-chong-chay-no/hlep1-80w.html (10.400 lm, IP66, Ex de II CT6 Gb, D290 x H130, 165-265 VAC, Ra 85, bảo hành 2 năm, giá lẻ đề xuất 2.455.860-4.465.200 đ). Không link sang trang này.
- HALEDCO HLEP2-80: haledco.com/den-led/den-led-chong-chay-no/hlep2-80.html (10.400 lm, IP66, Ex de II CT6 Gb, Dia 270 x H 170, 85-265 VAC, Ra > 70, bảo hành 2 năm, giá lẻ đề xuất 2.264.625-4.117.500 đ).
- Potech OHBF8231-80: potech.com.vn/san-pham/den-led-chong-chay-no-80w/ (9.600 lm, Ex d IIC T6, IP66, WF2, Ø230 x 314, 6,4 kg, 100-305 V, GB3836.1, GB3836.2).
- Paragon BZD130-80: paragon.com.vn/shop/den-phong-chong-no-hieu-eew-kieu-hibay-80w/ (IP66, CRI > 75, 5500K, 260 x 250 mm, Ex db IIC T5 Gb, Ex tb IIIC T95°C Db; điện áp hai dải khác nhau trên trang nên không nêu; không quang thông, giá).
- Giá: chỉ giá lẻ đề xuất ghi trên trang hãng, kèm ngày kiểm tra ở phần C; không giá cửa hàng. HLB không có giá niêm yết chống cháy nổ (CSV không có dòng đèn chống cháy nổ, `loc_san_pham.py "chống cháy nổ 80w"` 15/12/2026 chỉ ra đèn nhà xưởng thường B3-80, B4-80, B5-80).
- Tiêu chuẩn: độ rọi TCVN 7114-1:2008, QCVN 22:2016/BYT (đã kiểm trong `tieu_chuan_da_kiem.csv`); mã Ex IEC 60079 chưa có trong CSV, chỉ nêu nhãn Ex đúng như ghi trên trang hãng, không nêu số hiệu IEC nếu chưa tra được.

**6. Câu hỏi cho người dùng:**
1. HLB có bán hoặc nhận cung cấp HALEDCO HLEP1-80w, HLEP2-80 (và model chống nổ nào khác) không? Nếu có, mục 1 và 2 ghi "HLB phân phối" và CTA báo giá; không có thì toplist là tổng hợp thị trường, CTA chỉ mời tư vấn.
2. Website và CSV chưa có sản phẩm chống cháy nổ: có bổ sung giá, mã, nhãn Ex cho HLEP1-80w, HLEP2-80 vào CSV trước khi viết không? Chưa có thì bài chỉ dùng giá lẻ đề xuất trên trang hãng.
3. Bài chỉ có 4 model qua kiểm hãng (Hasoco HSEP và MPE LEPL-80 chưa kiểm được nhà sản xuất): chấp nhận "Top 4", hay muốn đưa Hasoco HSEP (trang Hasoco ghi đủ thông số, bảo hành 3 năm, nhưng không ghi nhà sản xuất) làm mẫu thứ 5?

**7. Gợi ý link:**
- Link nội bộ trong bài mới:
  - "đèn chống cháy nổ là gì" -> /tu-van/den-chong-chay-no-la-gi/ (H3 đọc nhãn Ex)
  - "tiêu chuẩn đèn chống cháy nổ" -> /tu-van/tieu-chuan-den-chong-chay-no/ (H3 đọc nhãn Ex và IP)
  - "đèn LED highbay chống cháy nổ" -> /tu-van/den-led-highbay-chong-chay-no/ (H3 chọn dạng đèn)
  - Danh mục: "đèn LED nhà xưởng 80W" -> https://denlednhaxuongcaocap.com/den-led-nha-xuong-80w/ (khu thường không có khí hoặc bụi cháy nổ). Website chưa có danh mục chống cháy nổ nên chỉ 1 link danh mục.
- Link ngoài: 0 (chỉ khi dẫn tiêu chuẩn cần nguồn).
- Link từ bài cũ về bài mới (phần C khi viết):
  - /tu-van/den-chong-chay-no-40w/ (4077): đoạn so sánh công suất lân cận, anchor "đèn chống cháy nổ 80W"
  - /tu-van/den-tuyp-led-chong-chay-no/ (7308): mục ứng dụng, anchor "top đèn chống cháy nổ 80W"
  - /tu-van/den-led-highbay-chong-chay-no/ (3821): phần chọn công suất, anchor "đèn LED chống cháy nổ 80W"
  - /tu-van/den-chong-chay-no-la-gi/ (3509): phần cách chọn, anchor "đèn chống cháy nổ 80W dùng cho khu nào"

**8. CTA:** bạn gửi loại khu vực (khí, hơi dung môi hay bụi), kích thước phòng, chiều cao lắp; chúng tôi gợi ý dạng đèn, số lượng và cách bố trí. Chỉ nhắc báo giá, cung cấp model cụ thể khi người dùng xác nhận câu hỏi 1.

**9. Chủ đề nên viết bài riêng:** "giá đèn chống cháy nổ 80w" (khi có sản phẩm và giá niêm yết); "đèn chống cháy nổ Philips" (so sánh theo hãng); trang danh mục đèn chống cháy nổ khi website có sản phẩm.

**10. Ảnh:**
- **Ảnh bài cũ (ID 3935, 3 ảnh, đã tải về `anh/Bai_den-chong-chay-no-80w/_goc/` và xem):**

| Media ID | Link xem ảnh | Ảnh cho thấy | Dùng ở / Bỏ |
|---|---|---|---|
| 3936 | https://denlednhaxuongcaocap.com/?attachment_id=3936 | Đèn highbay tròn vỏ vàng, nhìn nghiêng, có giá treo chữ L, dây cáp ra từ thân, bóng đèn ở tâm | Dùng: mở bài (ảnh đại diện, ảnh sản phẩm thật) |
| 3937 | https://denlednhaxuongcaocap.com/?attachment_id=3937 | Đèn highbay tròn vỏ vàng, nhìn chính diện, quai treo chữ U, mặt kính mờ phía dưới | Dùng: H3 "Chọn dạng đèn và linh kiện theo khu lắp" (minh họa dạng highbay tròn) |
| 3938 | https://denlednhaxuongcaocap.com/?attachment_id=3938 | Đèn dạng thẳng (ống) có lồng bảo vệ, hộp đấu dây hai đầu | Dùng: H3 "Chọn dạng đèn và linh kiện theo khu lắp" (minh họa dạng thẳng cho hành lang, đặt cạnh 3937) |

  Không bỏ ảnh nào: cả ba là ảnh sản phẩm thật, đúng dạng đèn bài mới nói. Không gán ảnh nào làm ảnh của model cụ thể (HLEP1, HLEP2, Potech, Paragon) vì ảnh cũ không xác định được model.
- **Chỗ ảnh mới:**
  - Mở bài (H1): đã dùng ảnh cũ 3936 làm ảnh đại diện.
  - H2 Bảng so sánh nhanh 4 đèn chống cháy nổ 80W: không đặt ảnh riêng, ảnh 4 model nằm ở các H3 bên dưới; người dùng quyết nếu muốn thêm ảnh ghép 4 đèn cạnh nhau (khó có ảnh thật: 4 hãng khác nhau, ảnh ghép lấy từ 4 trang hãng).
  - H3 1. HALEDCO HLEP1-80w: ảnh sản phẩm HLEP1-80w, nhìn chính diện hoặc nghiêng; nguồn dự kiến: ảnh trang hãng HALEDCO (HLB phân phối thương hiệu này).
  - H3 2. HALEDCO HLEP2-80: ảnh sản phẩm HLEP2-80; nguồn dự kiến: ảnh trang hãng HALEDCO (HLB phân phối).
  - H3 3. Potech OHBF8231-80: ảnh đèn highbay Potech; nguồn dự kiến: ảnh trang hãng Potech, hãng khác (HLB không bán).
  - H3 4. Paragon BZD130-80: ảnh đèn Paragon; nguồn dự kiến: ảnh trang hãng Paragon, hãng khác (HLB không bán).
  - H2 Các mẫu đèn chống cháy nổ 80W khác trên thị trường: không đặt ảnh (khó có ảnh thật: đoạn ngắn nêu loại, không gắn một sản phẩm cụ thể, ảnh cửa hàng không dùng được).
  - H3 Chọn dạng đèn và linh kiện theo khu lắp: ảnh cũ 3937 và 3938 (xem bảng trên).
  - H3 Đọc nhãn Ex, IP và hồ sơ chứng nhận: ảnh cận nhãn thông số trên thân đèn (khó có ảnh thật: cần nhãn đọc rõ mã Ex và IP; có thể lấy từ ảnh trang hãng HALEDCO nếu hiện nhãn, nếu không thì bỏ chỗ này).
  - H3 Ví dụ tính số bộ cho kho 10 x 15 m, trần 6 m: sơ đồ Python mặt bằng 10 x 15 m với vị trí các bộ đèn, ghi số bộ và khoảng cách (sơ đồ có số trong bài).
  - H3 Lỗi hay gặp khi mua và lắp: không đặt ảnh (khó có ảnh thật: ảnh lỗi đấu nối sai khoang hoặc mở khoang nguồn không có nguồn thật, không vẽ thay).
  - Kết bài và FAQ: không cần ảnh.
