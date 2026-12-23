# ĐÁNH GIÁ: bai_viet/Bai_nguon-led-12v.md

Kết luận: ĐẠT. Tổng điểm: 98/100. Điểm chờ người dùng: 1. Điểm tính ngưỡng: 99/100 (cần từ 95). Vòng: 2
Kết luận: DAT (điểm 98/100, điểm tính ngưỡng 99/100, cần từ 95; lỗi bắt buộc 0; vòng 2)

| Tiêu chí | Điểm | Nhận xét ngắn |
|---|---|---|
| Đáp ứng search intent | 15/15 | Giữ điểm vòng 1 |
| Chính xác dữ liệu và nguồn | 24/25 | Ví dụ sụt áp đã tính theo dòng tải 24A/12A; làm tròn xuống nhất quán; giá LRS-350 đủ khoảng; còn ngưỡng 2,5 m ở sapo hơi lệch |
| Chuyên môn và EEAT | 15/15 | Giữ điểm vòng 1 |
| Thương hiệu và tuân thủ | 15/15 | Giữ điểm vòng 1 |
| Giọng văn | 15/15 | Câu nói về chính bài viết đã bỏ |
| Cấu trúc và SEO | 14/15 | Đã thêm câu kết 2 H2, sửa anchor và mô tả ảnh; chỉ còn title (2b) |

## Checklist (mục đạt / mục áp dụng, chỉ chấm lại phần đã sửa)
- Intent: 7/7 (giữ vòng 1; I6 sapo sửa câu 2 vẫn Đạt: câu đầu là quy tắc 80% kèm số, có điều kiện dây 6 mm² và 3%, không câu mục lục)
- Dữ liệu: 10/11, chưa đạt D4 (một điểm nhỏ ở sapo)
- EEAT: 4/4
- Thương hiệu: 5/5
- Giọng văn: 11/11 (G10 Đạt: câu dòng 158 đã bỏ vế "chưa nằm ở các phần trên"; các câu mới dòng 84, 98, 116 là câu dẫn chuyển mục, không nói về bài viết)
- Cấu trúc và SEO: 12/13, chưa đạt S13 (2b)

## Vấn đề lần trước
- he-so-tinh-chua-hop-ly (D4, bắt buộc): đã sửa. Dòng 76 tính 24A, 5 m, 6 mm² = 0,70V (5,8%); 12A, 3 m = 0,21V (1,75%); dòng 65 ghi rõ dòng tải. Phần C cập nhật.
- ghi-chu-noi-bo-trong-than-bai (G10, bắt buộc): đã sửa (dòng 158).
- vi-du-lam-tron-sai (D4): đã sửa bảng dây, dòng 82 (2,0 m), bảng mét LED (6,6 và 26,6). Riêng sapo phát sinh ngưỡng mới "quá 2,5 m" chưa chính xác (phần 2).
- gia-thieu-khoang-thi-truong (D3): đã sửa (dòng 148 550.000-617.000, dòng 152 1,7-1,9 lần, phần C đủ mức).
- thong-so-ap-chung-ca-dong (D1): đã sửa (dòng 102 "nguồn tổ ong như LRS-350-12 dày 30 mm", phần C có kích thước).
- trung-y-bai-cung-loat (D13): đã sửa (dòng 36 mở bằng quy đổi A riêng cho 12V; dòng 96-98 bỏ danh sách xưởng gỗ, dệt, xi măng, thêm chỗ đặt nguồn trong tủ điện).
- cau-ket-h2-rong (S12): đã sửa (dòng 84, 116).
- link-sai-ngu-canh (S5): đã sửa (dòng 177 "xem các mẫu").
- mo-ta-anh-ghi-dieu-khong-thay (S7): đã sửa (dòng 110).
- title-nhan-muc-luc (S13, 2b): chờ người dùng, không sửa đúng như yêu cầu.

So với lần trước: 88/100 (tính ngưỡng 89) -> 98/100 (tính ngưỡng 99), lý do chính: sửa đủ 2 lỗi bắt buộc và 7 mục nên sửa; còn -1 Dữ liệu vì ngưỡng 2,5 m ở sapo, -1 chờ người dùng ở title.

## 1. Lỗi bắt buộc sửa
- Không còn.

## 2. Nên sửa để bài tốt hơn (agent chính tự sửa)
- [D4, sapo dòng 17] "Tải 24A này đi dây 6 mm² quá 2,5 m đã sụt trên 3% điện áp": ngưỡng thật là 2,57 m (0,36 x 6 / (2 x 24 x 0,0175)); ở 2,5 m sụt 0,35V, tức 2,92%, chưa tới 3%, nên câu sai cho đoạn 2,5-2,57 m. Tính lại bằng Python. Gợi ý: "Tải 24A này đi dây 6 mm² quá 2,6 m đã sụt trên 3% điện áp, nên đèn cuối tuyến tối đi." (ở 2,6 m sụt 3,03%). Phần C giữ dòng "tối đa 3% ở 24A, 6 mm²: 2,57 m". (-1 ở tiêu chí Dữ liệu)
- [dòng 96, không trừ điểm] Cuối dòng còn một dấu cách thừa sau "kho thành phẩm." Xóa dấu cách.

## 2b. Cần người dùng quyết định (không tự sửa)
- [S13, phần A, SEO title "Nguồn LED 12V cho xưởng: tính công suất, sụt áp và cấp IP" (phương án 1 outline đã duyệt)] Title là ba nhãn mục lục ghép lại; đổi từ khóa sang "nguồn LED 24V" thì title vẫn đúng nguyên. Các phương án: (a) dùng title 3 của outline "Nguồn LED 12V quá nóng, LED cuối dây tối: chọn lại thế nào?" (59 ký tự); (b) "Nguồn LED 12V cho xưởng: vì sao chỉ nên chạy 80% công suất?" (59 ký tự); (c) giữ title hiện tại. (-1, đã tính vào điểm chờ người dùng)
- [Phần C mục 8.1, câu hỏi outline mục 4.1] HLB có cung cấp nguồn 12V không (hãng, dòng, giá)? Bài đang chọn phương án an toàn: CTA chỉ mời gửi thông tin tải để tư vấn. Các phương án: (a) HLB không bán, giữ nguyên; (b) HLB có bán, cho tên dòng và giá để thêm gợi ý mua ở H2 giá và CTA. (Không trừ điểm.)

## 3. Kết quả kiểm tra cơ học
`kiem_tra_bai.py --gon`: 0 lỗi, 22 cảnh báo, đều dương tính giả như vòng 1: 13 cảnh báo thuật ngữ "nguồn led" (từ khóa chính là nguồn 12V rời cho tải phụ; đèn highbay đã dùng "driver (bộ nguồn)" ở FAQ dòng 177), 9 cảnh báo LRS-350/200/100 không có trong CSV (nguồn Meanwell rời, không phải sản phẩm HLB, đã đối chiếu datasheet ở vòng 1).

Phép tính phần sửa đã chạy lại bằng Python: bảng dây làm tròn xuống khớp từng ô; 24A 5 m 6 mm² = 0,70V (5,83%); 12A 3 m = 0,21V (1,75%); ngưỡng 3% ở 24A = 2,57 m; 12V 30A 2,06 m ghi 2,0 m, 24V 15A 8,23 m, gấp khoảng 4 lần; bảng mét LED 3,3 / 6,6 / 10 / 13,3 / 20 / 26,6; 550/320 = 1,72 và 617/320 = 1,93 lần. Khớp bài, trừ ngưỡng 2,5 m ở sapo.

## 4. Chưa kiểm tra được
- Không có. Giá gialuctech.com dùng kết quả đọc 23/12/2026 ở vòng 1, không mở lại.

## 5. Điểm làm tốt
- Ví dụ sụt áp giờ tách rõ dòng nguồn và dòng tải, chia hai nguồn có số cụ thể: giữ lại.
- Đoạn chống trùng bài Meanwell thay bằng ý riêng của tải 12V (quy đổi A, chỗ đặt nguồn cạnh dải đèn), không chỉ đổi từ.
