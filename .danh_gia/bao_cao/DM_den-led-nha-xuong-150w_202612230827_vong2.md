# ĐÁNH GIÁ DANH MỤC: danh_muc/DM_den-led-nha-xuong-150w.md

Kết luận: ĐẠT. Tổng điểm: 99/100. Điểm chờ người dùng: 0. Điểm tính ngưỡng: 99/100 (cần từ 95). Vòng: 2
Kết luận: DAT (điểm 99/100, điểm tính ngưỡng 99/100, cần từ 95; lỗi bắt buộc 0; vòng 2)

So với lần trước: 88 -> 99, lý do chính: sửa đủ 3 lỗi bắt buộc (lý do chọn hãng, cơ chế hỏng của IP40, câu nói về chính trang) và 5 mục nên sửa; còn một chỗ khối trên gộp "nhiều bụi" vào IP54.

Chế độ: kiểm lại (vòng 2). `khac` báo 17/162 dòng đổi, heading không đổi, nên chỉ chấm phần đã sửa; `kiem_tra_bai.py` chạy cả file. Đã đọc lại H2 kết dù có trong danh sách sửa.

| Tiêu chí | Điểm | Nhận xét ngắn |
|---|---|---|
| Chính xác dữ liệu và kỹ thuật | 24/25 | K1 (IP40), K2 (mốc trần) đã sửa đúng; khối trên còn gộp "nhiều bụi hoặc ẩm" vào IP54, IP65 |
| Giúp chọn mua | 20/20 | Đoạn màu ánh sáng đã nói màu nào hợp xưởng nào; kết thêm trường hợp trần 8-10 m |
| SEO và technical | 15/15 | Giữ điểm vòng 1; thêm link 120w trả 200, tổng 6 link nội bộ, trong 2-6 |
| Gọn, đúng phạm vi | 10/10 | Bỏ câu nói về trang, giá trong câu đã viết triệu đồng 1 số lẻ, FAQ hết lặp |
| Thương hiệu, giọng văn | 15/15 | Lý do chọn từng hãng khớp giá, IP, Ra, góc chiếu; nêu rõ giới hạn dòng HLB |
| Mời mua hàng (CTA) | 15/15 | CTA DIALux đã xin kích thước nhà xưởng và độ rọi mong muốn |

## Checklist (mục đạt / mục áp dụng)
- Dữ liệu và kỹ thuật: 10/11, chưa đạt K1 (khối trên, mức nên sửa) (D7 không áp dụng)
- Giúp chọn mua: 6/6
- SEO và technical: 8/8
- Gọn: 7/7
- Thương hiệu, giọng văn: 6/6
- Mời mua hàng: 4/4

## Kiểm từng vấn đề vòng 1

| Vấn đề vòng 1 | Mức | Trạng thái |
|---|---|---|
| chon-hang-thieu-can-cu (dòng 70-72) | BB | Đã sửa. Đối chiếu san_pham.md: BY239P 3.299.000 đồng là IP65 rẻ nhất; Philips, Rạng Đông Ra 80 (BY239P >80); HLB Ra >70; BUFO 60/90/120 độ; HLB không có IP65 ở 150W. Đoạn tách 2 câu + 2 câu, đúng độ dài |
| kien-thuc-chung-chua-chinh-xac (dòng 102) | BB | Đã sửa đúng câu thay thế, không còn gán bụi bám ngoài vỏ cho riêng IP40 |
| cau-noi-ve-chinh-trang (khối trên dòng 18) | BB | Đã sửa, câu "để bạn lọc" đã bỏ. Khối trên 100 từ. Còn một điểm nhỏ ở câu thay thế, xem mục 2 |
| mau-thuan-giua-cac-muc (mốc trần) | NS | Đã sửa đủ 3 ý: đoạn mở "tới 12 m khi chọn góc 60 độ", ô 10-12 m có điều kiện tính độ rọi và trỏ 200W, ô dưới 6 m link 120w (200), kết thêm bullet 8-10 m (B-series, BNX-150, HB02L 430 đều 90 độ, IP40) |
| dinh-dang-so-khong-nhat-quan | NS | Đã sửa. Tính lại: 4.998.000/1.510.277 = 3,31 ("khoảng 3,3 lần" đúng); B-series 1.510.277-4.930.000 = 1,5-4,9 triệu; 3.570.000 = 3,6; 3.299.000 = 3,3; 3.819.000 = 3,8 triệu |
| faq-lap-than-bai | NS | Đã sửa, câu chip, driver chỉ còn ở H2 giá |
| mau-anh-sang-chua-goi-y-chon | NS | Đã sửa, đoạn có gợi ý trắng cho xưởng sản xuất, kho; vàng cho chỗ cần dịu mắt |
| cta-thieu-dieu-kien-dialux | NS | Đã sửa, CTA xin kích thước nhà xưởng, chiều cao trần, độ rọi mong muốn |

## 1. Lỗi bắt buộc sửa

Không có.

## 2. Nên sửa (agent chính tự sửa)

- **[Khối trên, đoạn 2, câu 1, dòng 18] (K1, -1 du_lieu)** Câu "Xưởng khô, sạch dùng được các model IP40, còn xưởng nhiều bụi hoặc ẩm nên chọn model IP54, IP65 (cấp bảo vệ chống bụi, chống nước) theo bảng chọn ở phần dưới." gộp "nhiều bụi hoặc ẩm" vào cả IP54 và IP65. Thân bài (dòng 97-98) lại xếp IP54 cho bụi vừa, nước bắn, còn bụi nhiều, bụi mịn, ẩm cao cần IP65. Khách đọc khối trên có thể chọn BUFO IP54 cho xưởng bụi mịn. Câu này do báo cáo vòng 1 gợi ý; tự nhận chưa chặt, nên sửa ở vòng này. Gợi ý thay câu đó bằng (33 từ, khối trên thành khoảng 101 từ, trong 80-150):
  "Xưởng khô, sạch dùng được các model IP40 (cấp bảo vệ chống bụi, chống nước), xưởng bụi vừa chọn IP54, còn xưởng bụi nhiều, ẩm cao hoặc rửa nền bằng vòi chọn IP65."
  Giữ nguyên câu sau ("Cần báo giá theo số lượng...").

## 2b. Cần người dùng quyết định

Không có.

## 3. Kết quả kiểm tra cơ học

`python tools/kiem_tra_bai.py danh_muc/DM_den-led-nha-xuong-150w.md --gon`: 0 lỗi, 5 cảnh báo. Khối trên 100 từ, khối dưới 1971 từ, 6 link nội bộ, 1 link Liên hệ, đã so 5 bài top SERP.
- 3 cảnh báo "H3 không có trong outline" (dòng 133, 137, 143): dương tính giả như vòng 1, ba câu FAQ trùng nguyên văn outline (ghi dạng gạch đầu dòng).
- 2 cảnh báo "Giá 78.000, 216.000 đồng không khớp sản phẩm" (dòng 135): dương tính giả, là tiền điện ví dụ, phần FAQ không đổi; tính lại vẫn đúng (39 kWh x 2.000 = 78.000; 108 kWh x 2.000 = 216.000).
- Link mới https://denlednhaxuongcaocap.com/den-led-nha-xuong-120w/ trả 200, không redirect.

## 4. Chưa kiểm tra được

- Không có. Các tiêu chí không bị ảnh hưởng (SEO phần A, bảo hành, FAQ tiền điện, FAQ cao áp, phần C) giữ đánh giá vòng 1.
- Ghi để biết, không trừ điểm: SEO title vẫn ghi "từ 1,51 triệu" trong khi thân bài ghi "1,5 triệu"; số 1,51 đúng nguồn (1.510.277 đồng), phần A không phải câu văn, vòng 1 đã chấm đạt.

## 5. Điểm làm tốt

- Sửa đúng và đủ mọi vị trí của từng vấn đề, kể cả các chỗ giá rải ở dòng 97-98 và bullet kết.
- Đoạn chọn hãng giờ công bằng: mỗi hãng có lý do riêng khớp dữ liệu, dòng HLB nêu rõ giới hạn Ra và IP65.
- Bảng chọn theo trần và kết khớp nhau từ dưới 6 m đến trên 12 m, có link sang 120w và 200W ở hai đầu.
