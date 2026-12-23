# ĐÁNH GIÁ DANH MỤC: DM_den-led-nha-xuong-80w.md

Kết luận: ĐẠT. Tổng điểm: 97/100. Điểm chờ người dùng: 0. Điểm tính ngưỡng: 97/100 (cần từ 95). Vòng: 6
Kết luận: DAT (điểm 97/100, điểm tính ngưỡng 97/100, cần từ 95; lỗi bắt buộc 0; vòng 6)

So với lần trước: 98 -> 97, lý do chính: title mới là câu hỏi tính số đèn, chưa sát intent mua hàng (-1).

Phạm vi: chỉ kiểm phần đã đổi (1 dòng, SEO title ở phần A). Phần B, meta, heading không đổi, các tiêu chí còn lại giữ điểm vòng 5.

| Tiêu chí | Điểm | Nhận xét ngắn |
|---|---|---|
| Chính xác dữ liệu và kỹ thuật | 25/25 | Giữ điểm vòng 5 |
| Giúp chọn mua | 20/20 | Giữ điểm vòng 5 |
| SEO và technical | 14/15 | Title đúng số liệu nhưng nghiêng về hỏi cách tính |
| Gọn, đúng phạm vi | 9/10 | Đoạn tính diện tích vẫn 5 câu |
| Thương hiệu, giọng văn | 14/15 | Hai hệ số tính đèn chưa giải thích |
| Mời mua hàng (CTA) | 15/15 | Giữ điểm vòng 5 |

## Checklist
Chỉ chấm lại S2, S5, S8 (liên quan tới title); các mục khác giữ kết quả vòng 5.

Kiểm vấn đề vòng 5:
- doan-qua-dai: chưa sửa (dòng 39).
- thuat-ngu-chua-giai-thich: chưa sửa (dòng 39).

## 1. Lỗi bắt buộc sửa

Không có.

## 2. Nên sửa (agent chính tự sửa)

- [Phần A, SEO title] (S2) "xưởng 200-500 m² cần lắp bao nhiêu bộ?" có đáp án trong bài (7-18 bộ ở 200 lux, 11-26 bộ ở 300 lux), nên không hứa sai. Tuy vậy đây là câu hỏi cách tính, giống tên bài tư vấn hơn tên trang bán hàng; đáp án nằm giữa đoạn văn, chưa in đậm, khối trên và meta không nhắc. (-1 ở seo) Sửa một trong hai cách, ưu tiên cách 1:
  1. Đổi title: "Đèn LED nhà xưởng 80w 10.400 lm cho xưởng khô 200-500 m²" (56 ký tự, không trùng khuôn; 10.400 lm đúng cho cả 6 model).
  2. Giữ title và in đậm "khoảng 7-18 bộ" ở đoạn diện tích để khách bấm vào tìm thấy đáp án ngay.
- [H2 "Cách chọn đèn LED nhà xưởng 80w...", dòng 39] (G4, T6) Đoạn 5 câu (-1 ở gon); "hệ số sử dụng", "hệ số duy trì" chưa giải thích (-1 ở thuong_hieu). Thay cả đoạn bằng hai đoạn, số giữ nguyên:

  "Về diện tích, B2-80 và B4-80 hợp xưởng khoảng 200-500 m². Ước tính với độ rọi 200 lux, mỗi bộ phụ trách khoảng 29 m² sàn, nên xưởng cỡ này cần **khoảng 7-18 bộ**. Ở 300 lux, mỗi bộ còn khoảng 19 m², tức khoảng 11-26 bộ."

  "Phép tính dùng hệ số sử dụng 0,8, tức phần ánh sáng đèn tới được mặt cần chiếu. Hệ số duy trì là 0,7, tức phần độ sáng còn giữ được khi đèn bám bụi và dùng lâu ngày, ở mức của xưởng lắp ráp, kho hàng thông thường." 

## 2b. Cần người dùng quyết định

Không có.

## 3. Kết quả kiểm tra cơ học

- `kiem_tra_bai.py --gon`: 0 lỗi, 5 cảnh báo, đều nằm ở phần không đổi so với vòng 5 hoặc là nhắc cập nhật bản quy tắc rút gọn.
- Title 61 ký tự.
- Tính lại bằng Python: 200/29,12 = 6,9; 500/29,12 = 17,2, khớp 7-18 bộ.
- Hàm so khuôn title (`tools/tieu_de.py`) không báo trùng khuôn với danh mục nào.
- Title không có giá cụ thể, có từ khóa chính ở đầu.

## 4. Chưa kiểm tra được

- Không mở lại link nội bộ, ảnh, trang sản phẩm và giá trên website: phần này không đổi, dùng kết quả vòng trước.

## 5. Điểm làm tốt

- Title lấy điểm riêng thật của danh mục (diện tích xưởng), không lặp cụm "bảng giá" của bài blog 80W.
