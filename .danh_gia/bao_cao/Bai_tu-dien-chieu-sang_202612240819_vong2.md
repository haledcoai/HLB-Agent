# ĐÁNH GIÁ: bai_viet/Bai_tu-dien-chieu-sang.md

Kết luận: ĐẠT. Tổng điểm: 99/100. Điểm chờ người dùng: 0. Điểm tính ngưỡng: 99/100 (cần từ 95). Vòng: 2
Kết luận: DAT (điểm 99/100, điểm tính ngưỡng 99/100, cần từ 95; lỗi bắt buộc 0; vòng 2)

Chế độ kiểm lại: chỉ chấm 8 mục `phieu_duyet.py khac` báo đã đổi (25/257 dòng; heading không đổi).

| Tiêu chí | Điểm | Nhận xét ngắn |
|---|---|---|
| Đáp ứng search intent | 15/15 | Giữ nguyên; sapo nay có đủ điều kiện PF 0,8 và giới hạn driver |
| Chính xác dữ liệu và nguồn | 25/25 | Đã sửa dòng làm việc 0,75 A, loại tủ trong bảng giá, giả định ví dụ, câu IEC 61439 |
| Chuyên môn và EEAT | 15/15 | Giữ nguyên |
| Thương hiệu và tuân thủ | 15/15 | Giữ nguyên |
| Giọng văn | 14/15 | PF và chủ thể tên hãng đã sửa; dòng 76-77 dính hai đoạn |
| Cấu trúc và SEO | 15/15 | Câu kết H2 có thông tin; sơ đồ 4 nhánh đã có câu dẫn |

## Checklist (mục đạt / mục áp dụng)
- Intent: 7/7
- Dữ liệu: 10/10 (D6, D7 không áp dụng)
- EEAT: 4/4
- Thương hiệu: 6/6
- Giọng văn: 10/11, chưa đạt G5 (dòng 76-77)
- Cấu trúc và SEO: 12/12

I6 sapo (đã đổi) Đạt: câu đầu vào thẳng quyết định, câu 2 có số và điều kiện, 60 từ, không mục lục. G10 phần đã sửa Đạt: không câu lộ hậu trường. S13 title không đổi, giữ Đạt.

## Vấn đề lần trước
- thong-so-trang-hang-mau-thuan (D1, dòng 121): đã sửa, "khoảng 0,75 A" khớp datasheet HLG-150H ở 230 VAC; phần C đã bổ sung.
- mo-ta-nguon-mau-thuan (D9, bảng giá, dòng 76): đã sửa. Bảng ghi đúng "ngoài trời", "công cộng" theo tên trên saphaco; câu dưới bảng bỏ suy luận lý do chênh giá, chỉ nêu khác biệt hai mẫu 100A; câu mẫu PLC 63A (tudiensaigon) đã bỏ khỏi bài và phần C.
- vi-du-thieu-gia-dinh (D4, sapo, dòng 139): đã sửa, sapo nêu PF 0,8 và điều kiện 7 bộ trên C 16A; dòng 139 mở bằng "Giả sử driver trong đèn cũng cho phép...".
- dien-dat-ky-thuat-chua-chat (D5, dòng 153): đã sửa theo câu gợi ý.
- dien-dat-ky-thuat-chua-chat (G3, dòng 87): đã sửa, PF giải thích đúng bản chất.
- ten-hang-lam-chu-the (G11, dòng 128): đã sửa, chủ thể là HLG-150H.
- cau-ket-h2-rong (S12, dòng 117, 143, 157): đã sửa, ba câu kết có thông tin và dẫn đúng sang H2 sau.
- anh-khong-khop-doan (S7, dòng 135): đã sửa, câu "Sơ đồ dưới minh họa một tủ chia 4 nhánh..." và phần C mục ảnh đã khớp.

So với lần trước: 89 -> 99, lý do chính: sửa hết 2 lỗi bắt buộc và 6 mục nên sửa; còn 1 lỗi định dạng đoạn mới phát sinh khi sửa.

## 1. Lỗi bắt buộc sửa
Không có.

## 2. Nên sửa để bài tốt hơn (agent chính tự sửa)
- [G5, dòng 76-77, H3 Tủ PLC và điều khiển từ xa] Khi bỏ câu mẫu PLC 63A, dòng trống giữa hai đoạn bị mất: câu định nghĩa tủ PLC và đoạn "Chọn timer khi... Chọn PLC khi..." (cách chọn cả ba loại tủ) dính thành một đoạn khi hiển thị. Gợi ý: thêm một dòng trống giữa dòng 76 và dòng 77, không đổi câu chữ. (-1 ở tiêu chí Giọng văn)

## 2b. Cần người dùng quyết định (không tự sửa)
Không có.

## 3. Kết quả kiểm tra cơ học
`kiem_tra_bai.py --gon` cả bài: 0 lỗi, 0 cảnh báo. Không có dương tính giả.
Phép tính phần đã sửa: 12,5 / 5,72 = 2,19 lần ("gấp hơn hai lần" đúng); 12,87 - 7,5 = 5,37 triệu ("gần 5,4 triệu" đúng); 80 / 7 làm tròn lên 12 nhánh; 12.000 / (√3 x 380 x 0,8) x 1,25 = 28,5 A -> 32A (đã tính vòng 1, không đổi).

## 4. Chưa kiểm tra được
- Không có mục mới. Câu "Tủ đặt ngoài trời có vỏ kín hơn tủ đặt trong xưởng" (dòng 171) là câu gợi ý của vòng 1, kiến thức chung, không trừ điểm.

## 5. Điểm làm tốt
- Sửa đúng nguyên văn câu gợi ý, không thêm điều kiện mới; phần C cập nhật đồng bộ (dòng vào HLG-150H, tên mẫu tủ theo nguồn, ghi chú ảnh).
- Bảng giá giờ ghi rõ mẫu ngoài trời, công cộng và hướng dẫn coi là mức trên, người đọc lập ngân sách không bị lệch.
