# ĐÁNH GIÁ DANH MỤC: danh_muc/DM_den-led-nha-xuong-240w.md

Kết luận: ĐẠT. Tổng điểm: 99/100. Điểm chờ người dùng: 0. Điểm tính ngưỡng: 99/100 (cần từ 95). Vòng: 7 (chỉ chấm phần đã sửa)
Kết luận: DAT (điểm 99/100, điểm tính ngưỡng 99/100, cần từ 95; lỗi bắt buộc 0; vòng 7)

So với lần trước: 97 -> 99, lý do chính: 3 vấn đề nên sửa của vòng 6 đã sửa đủ (+3); tách đoạn FAQ mét vuông làm đoạn đầu chỉ còn 1 câu (-1).

| Tiêu chí | Điểm | Nhận xét ngắn |
|---|---|---|
| Chính xác dữ liệu và kỹ thuật | 25/25 | Độ rọi có cả xưởng sạch và bụi vừa, tính lại đúng; ẩm cao có lý do và bị loại ở phần kết |
| Giúp chọn mua | 20/20 | Giữ điểm vòng 6 |
| SEO và technical | 15/15 | Heading, link không đổi |
| Gọn, đúng phạm vi | 9/10 | Đoạn 1 câu ở FAQ mét vuông |
| Thương hiệu, giọng văn | 15/15 | Giữ điểm vòng 6 |
| Mời mua hàng (CTA) | 15/15 | Giữ điểm vòng 6 |

## Checklist (mục đạt / mục áp dụng)
Mục không liên quan tới phần đã sửa giữ kết quả vòng 6.
- Dữ liệu và kỹ thuật: 12/12
- Giúp chọn mua: 6/6
- SEO và technical: 8/8
- Gọn: 6/7, chưa đạt G4
- Thương hiệu, giọng văn: 5/5 (T3 không áp dụng, danh mục có một model)
- Mời mua hàng: 4/4

## Trạng thái vấn đề vòng trước
- he-so-tinh-chua-hop-ly: đã sửa, phép tính đã ghi ở phần C.
- muc-ip-chua-theo-moi-truong: đã sửa ở cả H2 IP54 và câu tóm H2 kết.
- cau-ket-h2-rong: đã sửa, H2 IP54 có câu dẫn sang bảo hành và giao hàng.
- danh-muc-mot-model: chưa có trả lời (mục 2b).
- thong-so-trang-hang-mau-thuan: trang sản phẩm chưa sửa hết (mục 2b).

## 1. Lỗi bắt buộc sửa
Không có.

## 2. Nên sửa (agent chính tự sửa)
- [FAQ "Một đèn 240w chiếu được bao nhiêu mét vuông", G4] Đoạn đầu chỉ có 1 câu, quy tắc là 2-4 câu. Câu "Diện tích thực tế phụ thuộc..." nói về diện tích nhưng đang nằm ở đoạn độ rọi. Gợi ý: chuyển câu đó lên đoạn đầu, mỗi đoạn còn 2 câu. (-1 ở gon)
  Đoạn 1: "Ước tính theo khoảng cách lắp 8-10 m giữa hai đèn, mỗi đèn phụ trách khoảng 64-100 m2 (8 x 8 đến 10 x 10). Diện tích thực tế phụ thuộc chiều cao trần, góc chiếu và độ rọi cần đạt của xưởng."
  Đoạn 2: "Với hệ số sử dụng 0,8, độ rọi trung bình ước tính khoảng 200-310 lux ở xưởng sạch (hệ số bảo trì 0,8). Xưởng bụi vừa lấy hệ số bảo trì 0,7, độ rọi còn khoảng 175-270 lux."

## 2b. Cần người dùng quyết định
1. [Trang sản phẩm BUFO1-240 trên website] Bảng thông số đã ghi IP54, nhưng phần mô tả còn ghi "tiêu chuẩn IP40" và "không có khả năng chống nước". Khách bấm từ danh mục sang sẽ thấy khác nhau. Phương án: (a) sửa phần mô tả thành IP54 trước hoặc cùng lúc chép nội dung danh mục; (b) chép danh mục trước, sửa trang sản phẩm sau. (0 điểm)
2. [Toàn trang] Danh mục chỉ có 1 model (BUFO1-240), câu hỏi outline mục 6 chưa có trả lời. Phương án: (a) đồng ý trang viết cho một model như hiện tại; (b) chờ thêm model 240W rồi viết lại phần so sánh. (0 điểm)

## 3. Kết quả kiểm tra cơ học
`kiem_tra_bai.py --gon`: 0 lỗi, 4 cảnh báo, đều là dương tính giả.
- Ba H3 FAQ "không có trong outline": outline ghi dạng gạch đầu dòng.
- "Giá 124.800 đồng": tiền điện ước tính, 62,4 kWh x 2.000 = 124.800, đúng.
- Tính lại độ rọi: hệ số bảo trì 0,8 cho 199,7 và 312 lux; 0,7 cho 174,7 và 273 lux. Khớp bài sau làm tròn.
- 5 link nội bộ và trang Liên hệ trả mã 200. API cửa hàng: 1 sản phẩm, 3.328.600 đồng, còn hàng, khớp bài.

## 4. Chưa kiểm tra được
- Không có mục nào chặn kết luận.
- Ghi chú không trừ điểm, phần C dòng "Lưu ý dữ liệu": còn viết trang sản phẩm ghi IP40 "ở ô Tiêu chuẩn và mô tả". Trang mở lại lúc chấm có ô Tiêu chuẩn là IP54, chỉ còn phần mô tả ghi IP40. Nên bỏ "ở ô Tiêu chuẩn và".

## 5. Điểm làm tốt
- FAQ độ rọi cho khách xưởng bụi vừa con số sát thực tế hơn.
- Phần kết loại đúng xưởng ẩm cao, khách chỉ đọc kết vẫn không chọn nhầm.
