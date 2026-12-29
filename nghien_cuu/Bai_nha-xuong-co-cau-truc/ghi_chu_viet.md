## Dữ liệu cần dùng

| Số liệu | Nguồn | Đúng cho |
|---|---|---|
| Khoảng hở tối thiểu 3-4 ft (khoảng 0,9-1,2 m) giữa điểm cao nhất của móc hoặc hàng nâng và đáy đèn; 5-6 ft khi nâng nặng thường xuyên hoặc cầu trục chạy nhanh; cộng cả chiều cao hàng cao nhất | https://hi-hyperlite.com/blogs/comprehensive-guides/ufo-lights-crane-clearance-safety (tài liệu bán hàng của hãng đèn UFO Mỹ, đã đọc 29/12/2026) | Đèn UFO nói chung, không phải đèn HLB; chỉ nêu như nguyên tắc, số khoảng hở dẫn "nên hỏi kỹ sư cầu trục" |
| Rung từ khởi động, dừng, tải tối đa là nguyên nhân chính làm đèn hỏng sớm; keo khóa ren độ bền trung bình cho mọi mối ren; mỗi đèn một cáp phụ neo vào cấu kiện khác điểm treo chính; LED chịu rung tốt hơn bóng truyền thống | cùng nguồn trên | Nguyên tắc chung; chờ kỹ sư Quốc Việt xác nhận ý cáp phụ (câu hỏi 3) |
| Đèn nên treo thấp hơn cầu trục nhưng tránh vùng hoạt động, chóa góc rộng chiếu chéo vào vùng dưới thân cầu trục, đèn chịu rung gắn trên cầu trục | https://ktgindustrial.com/vi/new/cau-truc-trong-nha-xuong/ (đã lưu trong serp/02), Dialight https://www.dialight.com/about/news-item/dialight-introduces-dc-crane-vigilant-high-bay-fixture-for-overhead-crane-applications/ (tài liệu bán hàng, chưa mở lại) | Nguyên tắc chung |
| Cầu trục dầm đơn tải 0,5-10 tấn, dầm đôi tải lớn, dầm đơn nhỏ gọn hơn | https://congnghiepnangvietduong.com.vn/nha-xuong-co-cau-truc/ (serp/04) và bài cũ ID 3660 | Phân loại chung |
| B7-200 và BUFO3-200: công suất, quang thông, IP, góc chiếu, chiều cao lắp, giá hai mức, bảo hành | https://denlednhaxuongcaocap.com/den-led-nha-xuong-200w/cao-cap-200w/b7-200/ và .../bufo3-200/ (mở trang sản phẩm khi viết; từ `loc_san_pham.py`: 200W, 26.000 lm, B7 IP40 90/120 độ giá 2.295.000, BUFO3 IP54 60/90/120 độ giá 6.800.000, bảo hành 24 tháng) | Từng model, bắt buộc mở trang khi viết |
| Độ rọi yêu cầu xưởng cơ khí, lắp ráp | Chưa tra: quét TCVN 7114-1 hoặc QCVN 09 khi viết; không ra mã đúng thì ghi giả định "giả sử 200 lux" | Theo Knowledge mục 8.2 |

Chưa đọc được: vietmysteel.com (trang chỉ lưu được 38 từ, kết cấu dầm, không cần cho bài). Dialight chưa mở lại.

## Link

- Link nội bộ trong bài mới (5):
  - https://denlednhaxuongcaocap.com/den-led-nha-xuong-200w/ (danh mục), anchor "đèn LED nhà xưởng 200W", đặt ở Gợi ý model.
  - https://denlednhaxuongcaocap.com/den-led-nha-xuong/ (danh mục), anchor "đèn LED nhà xưởng", đặt ở CTA.
  - https://denlednhaxuongcaocap.com/tu-van/choa-den-nha-xuong/, anchor "chóa đèn nhà xưởng 90 hay 120 độ", đặt ở Chóa 90 hay 120 độ.
  - https://denlednhaxuongcaocap.com/tu-van/cach-chon-den-led-nha-xuong/, anchor "cách tính số đèn nhà xưởng", đặt ở Ví dụ tính số đèn.
  - https://denlednhaxuongcaocap.com/tu-van/moc-treo-den-nha-xuong/, anchor "móc treo đèn nhà xưởng", đặt ở Cáp an toàn, keo khóa ren, móc chịu lực.
- Link ngoài trong bài mới: 0 (không link website hãng đèn).
- Link từ bài cũ về bài mới (3): `/tu-van/nha-xuong-la-gi/` (mục "Ánh sáng tự nhiên, cầu trục và màu tường sàn", anchor "nhà xưởng có cầu trục"), `/tu-van/moc-treo-den-nha-xuong/` (dòng điểm treo vùng cầu trục, anchor "treo đèn trong nhà xưởng có cầu trục"), `/tu-van/cach-chon-den-led-nha-xuong/` (lỗi 3 treo dưới dầm cầu trục, anchor "đèn cho nhà xưởng có cầu trục").

## Lưu ý khi viết

- Cập nhật bài cũ ID 3660, giữ URL `/tu-van/nha-xuong-co-cau-truc/`, đăng bằng `--update 3660`.
- Bài có nhiều yếu tố kỹ thuật: khoảng hở và cáp phụ chỉ nêu dạng nguyên tắc, câu gắn tên kỹ sư Quốc Việt chờ trả lời câu 3. Nguồn là tài liệu bán hàng của hãng ngoài, không nêu tên hãng, không chép câu.
- H3 Ví dụ tính: xưởng 24 x 60 m, giả định độ cao treo, độ rọi, UF 0,8, MF 0,7 (bụi trung bình, Knowledge 8.2); tính bằng Python; thêm hệ số bù vùng bị che chỉ khi có căn cứ, không thì chỉ nói bằng lời. Công thức theo Knowledge mục 8.
- Model chọn theo luân phiên (B7-200 và BUFO3-200); mở trang sản phẩm lấy chiều cao lắp và góc chiếu thật; không nêu Graphene, TCPlus, số hiệu quả tản nhiệt.
- Mục Bảo trì chỉ ghi nguyên tắc an toàn chung (ngắt, khóa cầu trục, dùng sàn nâng), không dẫn quy định nếu không quét được.
- Không nhắc HLB sản xuất; không ghi "an toàn tuyệt đối", "vượt trội".

## Bài cũ (ID 3660)

- Ý bỏ (19): "an toàn tuyệt đối", "ưu điểm vượt trội của cầu trục", khấu hao nhà xưởng, "tiết kiệm chi phí nhân công", "nâng cao năng suất" (ngoài phạm vi, lời quảng cáo); định nghĩa cần trục, cầu trục chữ A, cấu tạo khung thép tiền chế, ví dụ Q = 25 tấn khẩu độ 15 m không nguồn, nguyên tắc hoạt động, cách lắp cầu trục 12 bước, bản vẽ autocad (link tải), báo giá, 3 công ty lắp cầu trục (Thái Long, Nam Việt, Nhà Việt), link "chi phí xây nhà xưởng 500m2 2020", số điện thoại cũ 0967569588, các câu "dầm đôi giá thành khá cao", "không chiếm diện tích nhà xưởng" (không nguồn).
- Ảnh cũ bỏ: 3662 (sơ đồ cấu tạo cầu trục, nói kết cấu, không liên quan chiếu sáng), 3663 (công nhân sơn dầm thép, ngoài phạm vi), 3666 (cận cảnh dầm đôi có chữ safety first, không rõ đèn). Ảnh dùng đều có watermark denlednhaxuongcaocap, đã tải ở `anh/Bai_nha-xuong-co-cau-truc/_goc/`.

## Chủ đề nên viết bài riêng

- Không có cụm nào đủ giá trị cho HLB: các cụm cầu trục 1, 3, 5 tấn, cổng trục, dầm cầu trục là thiết bị, kết cấu, ngoài phạm vi chiếu sáng.
