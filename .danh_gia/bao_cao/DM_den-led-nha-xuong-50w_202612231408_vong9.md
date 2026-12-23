# ĐÁNH GIÁ DANH MỤC: DM_den-led-nha-xuong-50w.md

Kết luận: ĐẠT. Tổng điểm: 98/100. Điểm chờ người dùng: 0. Điểm tính ngưỡng: 98/100 (cần từ 95). Vòng: 9 (chấm đủ cả bài vì heading đã đổi)
Kết luận: DAT (điểm 98/100, điểm tính ngưỡng 98/100, cần từ 95; lỗi bắt buộc 0; vòng 9)

So với lần trước: 98 -> 98, lý do chính: hai lỗi vòng 8 (đoạn FAQ 5 câu, ý giá lặp) đã sửa đủ; chấm đủ cả bài thấy hai câu ở H2 giá cần chỉnh.

| Tiêu chí | Điểm | Nhận xét ngắn |
|---|---|---|
| Chính xác dữ liệu và kỹ thuật | 25/25 | Giá 17/17 khớp CSV và API cửa hàng, số đếm và IP đúng |
| Giúp chọn mua | 19/20 | "Giá trong bảng" ở mục không có bảng |
| SEO và technical | 15/15 | Title 56, meta 154 ký tự, heading đúng outline, link mở được |
| Gọn, đúng phạm vi | 9/10 | Câu kết H2 giá còn dẫn theo heading cũ |
| Thương hiệu, giọng văn | 15/15 | So sánh hãng có điều kiện, bảo hành đúng |
| Mời mua hàng (CTA) | 15/15 | Đủ kênh, nói rõ gửi gì, nhận gì |

## Checklist (mục đạt / mục áp dụng)
- Dữ liệu và kỹ thuật: 13/13
- Giúp chọn mua: 5/6, chưa đạt C2
- SEO và technical: 8/8
- Gọn: 6/7, chưa đạt G5
- Thương hiệu, giọng văn: 6/6
- Mời mua hàng: 4/4

## 1. Lỗi bắt buộc sửa
Không có.

## 2. Nên sửa (agent chính tự sửa)
- [H2 Giá, dòng 73] (C2) "Giá trong bảng tính cho một bộ..." đứng ngay sau link "bảng giá đèn LED nhà xưởng 50W các thương hiệu", mục này không có bảng nên khách dễ hiểu là bảng ở bài blog. Thay câu: "Giá trong bảng so sánh ở trên tính cho một bộ, giá thực tế nằm giữa hai mức tùy số lượng và thời điểm đặt hàng." (-1 ở chon_mua)
- [H2 Giá, dòng 75] (G5) Câu kết "...cần biết khi nào phải chọn dòng IP54" còn theo heading cũ, lệch H2 kế tiếp "chọn cấp IP nào". Thay câu: "Giá còn phụ thuộc môi trường lắp, nên bạn cần xác định xưởng khô, bụi hay ẩm để chọn đúng cấp IP." (-1 ở gon)

## 2b. Cần người dùng quyết định
Không có.

## 3. Kết quả kiểm tra cơ học
- 0 lỗi, 6 cảnh báo, đều không phải lỗi: BNX-50 IP54/65.000 giờ là script gán nhầm vế nói về dòng HLB; "24 tháng" không gán cho Philips (bài ghi theo từng model); ba câu FAQ: hai câu có trong outline dạng gạch đầu dòng, câu "Đặt nhầm công suất" đã giải thích ở phần C.
- Script chưa mở được 3 link, kiểm lại bằng curl: cả 6 URL dùng trong bài trả mã 200, không chuyển hướng.
- Tính lại: 18 kWh, 4,6 năm, 11,4 năm đều đúng. Không đoạn nào quá 4 câu, không câu nào từ 35 từ.
- Lỗi vòng 8: đoạn FAQ đặt theo yêu cầu đã tách (đã sửa); ý giá tùy số lượng, thời điểm đã còn một chỗ (đã sửa).

## 4. Chưa kiểm tra được
- Mốc treo 3-5 m, lưới 4-5 m là kinh nghiệm, bài đã ghi ước tính; lần này không mở lại trang Rạng Đông HB02L.

## 5. Điểm làm tốt
- H2 cấp IP không gắn một mức, có lối ra cho khách cần IP65 mà không hứa có sẵn.
- Bảng năm cột so ba hãng với hai nhóm HLB cùng tiêu chí, đủ hai mức giá.
