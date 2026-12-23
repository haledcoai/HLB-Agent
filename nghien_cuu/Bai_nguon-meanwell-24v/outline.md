<!-- Lưu 2026-12-23T16:31+07:00. Sửa outline đã chốt thì lưu lại bằng tools/nghien_cuu.py luu-outline --ly-do -->

**Bước 2: Outline** (23/12/2026; viết lại bài cũ ID 5802; từ khóa chính "nguồn meanwell 24v")

**1. Loại bài và góc khác biệt:** toplist 7 mã kèm hướng dẫn chọn, hẹp trong nguồn 24V điện áp không đổi cho tải LED trong xưởng. Góc khác biệt: (1) bảng 7 mã xếp theo dòng ra từ 3,15A đến 14,6A, kèm bảo hành, PFC, cấp IP và nói rõ mã nào là nguồn tổ ong chỉ để trong tủ; (2) ví dụ tính tổng tải và sụt áp dây 24V, điều bài bán hàng ở top bỏ trống, và cảnh báo nguồn 24V không thay được driver dòng không đổi của đèn highbay. `Khác bài HLB cùng loạt:` bài "Nguồn Meanwell cho đèn LED nhà xưởng" (ID 6049, bản nháp) trả lời chọn driver theo công suất đèn nhà xưởng và hàng thật; bài này trả lời chọn nguồn 24V cho tải điện áp không đổi và đi dây, dựa trên datasheet các mã 24V và phép tính dây; số liệu cùng mã (công suất, giá) được lặp.

**2. Từ khóa phụ:**
- Giữ trong bài (4): "nguồn meanwell 24v 10a", "nguồn meanwell 24v 15a", "nguồn meanwell 24v 350w", "nguồn meanwell 24v 150w" (cùng danh sách mã 24V, trùng top).
- Tách bài riêng: "nguồn meanwell 24v 5a", "24v 20a", "24v 30a" (nguồn DIN, nguồn 480-720W cho tủ điều khiển, ngoài phạm vi chiếu sáng); "nguồn meanwell 48v" (đã có ở bài nguồn Meanwell).
- Bỏ: "nguồn meanwell 24v 1a", "3a" (adapter nhỏ, không dùng cho LED nhà xưởng).

**3. Outline**
- H1: Nguồn Meanwell 24V cho đèn LED: 7 mã từ 75W đến 350W theo dòng ra (65 ký tự)
  - SEO title 1: Nguồn Meanwell 24V cho đèn LED: 7 mã từ 75W đến 350W theo dòng ra (65 ký tự)
  - SEO title 2: Nguồn Meanwell 24V 10A hay 15A: mã nào hợp tải LED trong xưởng (62 ký tự)
  - SEO title 3: Nguồn Meanwell 24V cho LED xưởng: tính dòng tải và sụt áp dây (61 ký tự)
  - Mở bài: câu đầu có "nguồn Meanwell 24V"; nguồn 24V chỉ cấp cho tải điện áp không đổi, chọn theo dòng ra và đi dây.
- H2: Nguồn Meanwell 24V dùng cho tải LED nào
  - Phân biệt tải điện áp không đổi (thanh, module LED 24V) với đèn highbay dùng driver dòng không đổi; không thay nhau.
- H2: 7 nguồn Meanwell 24V cho đèn LED theo dòng ra
  - Bảng 7 mã: công suất, dòng ra, điện áp vào, cấp IP, PFC, bảo hành, giá.
  - H3: ELG-75-24 và ELG-150-24 cho tải nhỏ
    - Hai mã 75,6W và 150W, vỏ kín, hợp cụm thanh LED một dãy kệ hoặc một máy.
  - H3: HLG-185H-24 cho tải gần 190W
    - Mã giữa ELG-150 và 240W, bảo hành 7 năm; hợp khi tải 150-187W và cần dự phòng.
  - H3: ELG-240-24 hay HLG-240H-24 cùng 10A
    - Cùng 240W, khác ở hiệu suất, dải nhiệt, thời hạn bảo hành và giá.
  - H3: HLG-320H-24 cho tải trên 13A
    - Một vỏ kín cho tải đến 320W, lưu ý dây ra 13A.
  - H3: LRS-350-24 nguồn tổ ong 14,6A
    - Giá thấp trong bảng nhưng không PFC, có quạt, vỏ hở; chỉ hợp tủ điện sạch.
- H2: Chọn nguồn 24V theo tổng công suất tải
  - Cộng công suất tải, chia 0,8, đối chiếu dòng ra; ví dụ 8 thanh LED 20W.
- H2: Dây 24V dài: sụt áp và tiết diện dây
  - Cùng 240W, phía 24V dòng gấp khoảng 9,6 lần phía 230V; bảng sụt áp theo chiều dài và tiết diện.
- H2: Nhận báo giá nguồn Meanwell 24V cùng HLB
  - CTA gửi tổng công suất, loại tải, chiều dài dây; nhận mã nguồn đề xuất và báo giá đèn nhà xưởng.
- H2: Câu hỏi thường gặp về nguồn Meanwell 24V
  - H3: Hai nguồn 24V đấu song song để tăng dòng được không?
    - Theo datasheet từng mã; không có chức năng song song thì không đấu.
  - H3: Nguồn 24V chỉnh xuống 12V cho LED 12V được không?
    - Khoảng chỉnh của từng mã; nếu thấp hơn 12V thì phải mua bản 12V.
  - H3: Mua nguồn Meanwell 24V chính hãng ở đâu?
    - Dẫn về bài nhận biết nguồn chính hãng, một câu.

**4. Câu hỏi cho người dùng:**
1. Cập nhật bài ID 5802, đổi slug thành `nguon-meanwell-24v` (giữ chuyển hướng), hay giữ 5802 và đăng bài mới? Tôi đề xuất cập nhật, vì cùng ý định tìm kiếm nên hai bài sẽ tranh nhau; hạn chế: tiêu đề mất chữ "350W", chỉ còn ở H3 LRS-350-24.
2. Đồng ý giới hạn bài ở nguồn 24V cho LED chiếu sáng trong xưởng, bỏ nguồn cho CNC, PLC, tủ điều khiển, dù đó là phần lớn lượng tìm kiếm của từ khóa này?
3. Bảng giá lấy một nơi bán (Gia Lực, 23/12/2026); 4 trong 7 mã đã có giá ở bài "nguồn Meanwell". Giữ cột giá lặp lại, hay bỏ cột giá ở bài này?
4. HLB có bán thanh LED, module LED hay đèn 24V cần nguồn rời không? Nếu không, CTA chỉ nhận tư vấn đèn nhà xưởng, không nhận báo giá nguồn rời.

**5. CTA:** gửi tổng công suất tải 24V, loại tải (thanh, module hay đèn), chiều dài dây từ nguồn đến tải, môi trường xưởng; HLB trả mã nguồn đề xuất, kèm báo giá đèn LED nhà xưởng nếu bạn cần thay cả đèn.

**6. Ảnh:**
- **Ảnh bài cũ dùng lại:**

| Media ID | Link xem | Ảnh cho thấy | Heading dùng |
|---|---|---|---|
| 5808 | https://denlednhaxuongcaocap.com/?attachment_id=5808 | Nguồn tổ ong LRS-350 vỏ lưới kim loại có quạt và cổng đấu dây vít; có watermark tên website (đã xem ảnh) | LRS-350-24 nguồn tổ ong 14,6A |

  Bỏ 4 ảnh cũ.
- **Chỗ ảnh mới:**
  - ELG-150-24: ảnh trang hãng Mean Well, hãng khác (H3 "ELG-75-24 và ELG-150-24 cho tải nhỏ"); cần bạn đồng ý dùng ảnh hãng.
  - HLG-240H-24: ảnh trang hãng Mean Well, hãng khác (H3 "ELG-240-24 hay HLG-240H-24 cùng 10A").
  - Bảng sụt áp ở H2 "Dây 24V dài": bảng có số, không đặt ảnh. H3 HLG-185H và HLG-320H không đặt ảnh riêng (cùng kiểu vỏ HLG với ảnh ở H3 HLG-240H).
