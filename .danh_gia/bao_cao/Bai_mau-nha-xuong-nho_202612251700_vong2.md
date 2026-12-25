# ĐÁNH GIÁ: bai_viet/Bai_mau-nha-xuong-nho.md

Kết luận: ĐẠT về điểm (100/100), nhưng CHƯA GHI ĐƯỢC PHIẾU. Tổng điểm: 100/100. Điểm chờ người dùng: 0. Điểm tính ngưỡng: 100/100 (cần từ 95). Vòng: 2
CHƯA GHI ĐƯỢC PHIẾU: `phieu_duyet.py ghi` trả "Chưa ghi phiếu: tools/kiem_tra_bai.py còn 1 LỖI trên bản này" vì vẫn còn LỖI "Trùng câu chữ 42% với Bai_mau-nha-xuong-200m2" (file tiền nhiệm, theo lời giao thì không tính điểm). Phải xử lý file `bai_viet/Bai_mau-nha-xuong-200m2.md` (xem 2b) rồi mới ghi được phiếu. Không có phiếu thì hook chặn đăng nháp.

Lệnh ghi phiếu sẽ chạy (sau khi hết LỖI, chạy lại `kiem_tra_bai.py` trên đúng bản này, không đổi nội dung bài):
`python tools/phieu_duyet.py ghi bai_viet/Bai_mau-nha-xuong-nho.md --che-do du --diem 100 --diem-cho 0 --loi-bat-buoc 0 --vong 2 --tieu-chi "intent=15,du_lieu=25,eeat=15,thuong_hieu=15,giong_van=15,cau_truc=15"`
(Nếu file tiền nhiệm đã chuyển đi thì không còn vấn đề 2b, không cần `--van-de`.)

Ghi chú chế độ chấm: `phieu_duyet.py lan-truoc` báo "Chưa có lần chấm nào" và `khac` báo "Chưa có bản lúc chấm... Chấm đủ" (vòng 1 không ghi được phiếu). Vì vậy vòng này đọc lại cả bài, đối chiếu với báo cáo vòng 1 `.danh_gia/bao_cao/Bai_mau-nha-xuong-nho_202612251553_vong1.md`.

| Tiêu chí | Điểm | Nhận xét ngắn |
|---|---|---|
| Đáp ứng search intent | 15/15 | Giữ như vòng 1: sapo trả lời thẳng, đoạn trả lời nhanh có số đèn kèm điều kiện, giờ in đậm số đèn |
| Chính xác dữ liệu và nguồn | 25/25 | Định nghĩa chỉ số phòng đã sửa đúng; lý do giữ UF 0,6 cho bảng 100-500m2 đã viết lại hợp lý; BUFO2-50 khớp CSV |
| Chuyên môn và EEAT | 15/15 | Trường hợp 1 đã chọn góc 120 độ kèm lý do, khớp lỗi 1 "quên ghi góc chiếu" |
| Thương hiệu và tuân thủ | 15/15 | Không còn tính B2-50 (IP40) cho xưởng bụi; đổi sang BUFO2-50 IP54 và IP65 cho xưởng nhiều bụi |
| Giọng văn | 15/15 | Hai câu nối sai logic đã sửa, ý lặp đã bỏ, con số chính đã in đậm |
| Cấu trúc và SEO | 15/15 | Phần C đã có mục 3 link chưa xác minh; heading khớp outline |

## Checklist (mục đạt / mục áp dụng)
- Intent: 6/6
- Dữ liệu: 11/11 (D6, D7, D12 không áp dụng; D13 trùng file tiền nhiệm không tính theo lời giao)
- EEAT: 4/4
- Thương hiệu: 5/5 (T4, T6, T9 không áp dụng)
- Giọng văn: 12/12 (G6 không áp dụng)
- Cấu trúc và SEO: 13/13 (S11 không áp dụng)

## Vấn đề lần trước
- dien-dat-ky-thuat-chua-chat/D9 (dòng 231, định nghĩa chỉ số phòng): đã sửa, đúng câu gợi ý.
- mau-thuan-giua-cac-muc/D4 (dòng 267, lý do UF 0,6 cho bảng 100-500m2): đã sửa. Câu mới "UF vẫn giữ 0,6 để ước lượng thiên về đủ sáng, vì trần 6-8 m còn cao so với chiều rộng 12-20 m" đúng hướng (UF thấp thì ra nhiều đèn hơn); phép tính bảng giữ nguyên, kiểm lại 9,62; 14,42; 24,04.
- E1 (dòng 239, góc chiếu trường hợp 1): đã sửa, chọn 120 độ kèm lý do.
- muc-ip-chua-theo-moi-truong/T8 (dòng 243, 275): đã sửa. BUFO2-50 tra CSV 25/12/2026: 50W, 6.500 lm, IP54, đúng URL ở phần C; 60.000 / (6.500 x 0,6 x 0,7) = 21,98, làm tròn lên 22 đèn, đúng.
- G12/G13 (dòng 27, 176): đã sửa, đúng câu gợi ý.
- y-lap-giua-cac-phan/G2 (dòng 42, 114, 279, bảng ý): đã sửa đủ bốn chỗ, bảng ý phần C có dòng "Tính chiếu sáng từ lúc thiết kế".
- y-chinh-chua-in-dam/G8: đã sửa, in đậm đúng 5 chỗ gợi ý (dòng 19 hai chỗ, 233, 243, 255), không in đậm tràn lan.
- phan-c-thieu-chi-tiet/S10: đã sửa, thêm mục 3 ở dòng 331.
- 2b file tiền nhiệm: chưa xử lý (việc của người dùng), vẫn chặn phiếu.

So với lần trước: 92 -> 100, lý do chính: sửa đủ và đúng 8 mục nên sửa của vòng 1, không phát sinh lỗi mới ở các chỗ đã sửa.

## 1. Lỗi bắt buộc sửa
- Không có (LỖI trùng 42% với file tiền nhiệm không tính theo lời giao, xem 2b).

## 2. Nên sửa để bài tốt hơn (agent chính tự sửa)
- Không có.

## 2b. Cần người dùng quyết định (không tự sửa)
- [file `bai_viet/Bai_mau-nha-xuong-200m2.md`] Bài mới trùng 42% câu chữ với file tiền nhiệm (cùng bài 3603, cùng URL). `kiem_tra_bai.py` báo LỖI nên `phieu_duyet.py` không cho ghi phiếu dù bài đạt 100/100, và hook sẽ chặn đăng nháp. Các phương án: a) xóa hoặc chuyển file tiền nhiệm ra khỏi `bai_viet/` vì bài mới thay thế nó, rồi chạy lại `kiem_tra_bai.py` và gọi agent chấm ghi phiếu theo lệnh ở đầu báo cáo (hạn chế: mất bản cũ trong thư mục bài, nhưng vẫn còn trong lịch sử git); b) giữ file và viết lại phần trùng của bài mới (hạn chế: tốn công, có thể làm yếu các đoạn đã đạt, trong khi hai file là cùng một bài). (-0, không trừ điểm theo lời giao)

## 3. Kết quả kiểm tra cơ học
- 1 LỖI: trùng 42% với Bai_mau-nha-xuong-200m2 (file tiền nhiệm, không tính theo lời giao, xem 2b).
- 1 CẢNH BÁO: câu giá dòng 261 giống bài khác: câu theo nguyên văn Knowledge 3.2, bỏ qua, dương tính giả.
- Tự đọc: title (S13) đạt (title đã duyệt ở outline, có 100-500m2 và số đèn); sapo (I6) đạt; G10 đạt, không có câu lộ hậu trường ("Khi tư vấn cho các xưởng 200-300m2, chúng tôi hay gặp bốn lỗi dưới đây" là kinh nghiệm tư vấn).

## 4. Chưa kiểm tra được
- Luật Xây dựng 135/2025/QH15 (FAQ 3): như vòng 1, bài chỉ nêu chung, chưa mở bản gốc, không bắt lỗi.

## 5. Điểm làm tốt
- Sửa bám đúng từng gợi ý, không thêm câu thừa hay con số mới thiếu nguồn.
- Đoạn đổi đèn cho xưởng bụi chỉ nêu tên mẫu có trong CSV (BUFO2-50), không bịa mẫu 50W IP65.
- Giữ nguyên các lưu ý chiếu sáng riêng cho từng kiểu nhà và ví dụ tính đủ giả định.
