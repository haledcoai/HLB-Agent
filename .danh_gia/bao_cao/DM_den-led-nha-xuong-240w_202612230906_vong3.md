# ĐÁNH GIÁ DANH MỤC: danh_muc/DM_den-led-nha-xuong-240w.md

Kết luận: ĐẠT. Tổng điểm: 97/100. Điểm chờ người dùng: 2. Điểm tính ngưỡng: 99/100 (cần từ 95). Vòng: 3 (chấm lại sau quy tắc mới 23/12/2026, chế độ kiem-lai)
Kết luận: DAT (điểm 97/100, điểm tính ngưỡng 99/100, cần từ 95; lỗi bắt buộc 0; vòng 3)

So với lần trước: 97 -> 97, lý do chính: hai chỗ sửa (bỏ ngày gắn với giá) đúng quy tắc mới 23/12/2026, không phát sinh lỗi; vấn đề nên sửa và 2b của vòng 2 không thuộc phần đã đổi nên giữ nguyên.

| Tiêu chí | Điểm | Nhận xét ngắn |
|---|---|---|
| Chính xác dữ liệu và kỹ thuật | 23/25 | Giá 3.328.600 đồng khớp san_pham.json/san_pham.md; không còn ngày gắn với giá ở phần A, B. -2 chờ người dùng (IP40/IP54) |
| Giúp chọn mua | 20/20 | Giữ điểm vòng 2 |
| SEO và technical | 15/15 | Giữ điểm vòng 2 |
| Gọn, đúng phạm vi | 10/10 | Giữ điểm vòng 2 |
| Thương hiệu, giọng văn | 14/15 | Câu dẫn bảo hành dòng 97 chưa sửa (-1) |
| Mời mua hàng (CTA) | 15/15 | Giữ điểm vòng 2 |

## Checklist (mục đạt / mục áp dụng)
Chỉ chấm lại phần đã đổi (`phieu_duyet.py khac`: 2 dòng / 146, heading không đổi):
- Dữ liệu và kỹ thuật: mục giá không gắn ngày (cham_danh_muc.md dòng 26, cham_chung.md mục 4, file 1 dòng 47): Đạt. Dòng 55 "Giá niêm yết | 3.328.600 đồng" và dòng 71 "Giá niêm yết của BUFO1-240 khoảng 3,3 triệu đồng... Giá thay đổi theo số lượng và thời điểm, cũng như hãng chip, hãng nguồn bạn chọn" có nhắc giá đổi theo số lượng, thời điểm. Ngày đọc dữ liệu 23/12/2026 chỉ còn ở phần C (dòng 137): hợp lệ. Còn 1 mục chờ người dùng (IP).
- Thương hiệu, giọng văn: còn 1 mục nên sửa từ vòng 2 (bảo hành thêm điều kiện).
- Các tiêu chí khác: giữ kết quả vòng 2.

## Trạng thái vấn đề vòng trước
- bao-hanh-them-dieu-kien (nên sửa): chưa sửa (người giao việc ghi là để sau). Vẫn trừ 1 điểm thương hiệu.
- thong-so-trang-hang-mau-thuan (chờ người dùng): chưa có trả lời, giữ ở 2b.
- danh-muc-mot-model (chờ người dùng): chưa có trả lời, giữ ở 2b.

## 1. Lỗi bắt buộc sửa
Không có.

## 2. Nên sửa (agent chính tự sửa)
- [H2 "Bảo hành, đổi trả và giao hàng đèn nhà xưởng 240w", câu dẫn dòng 97] Câu dẫn gắn bảo hành với điều kiện "lắp đúng môi trường khô, mái kín", file 2 mục 1.1 không có điều kiện này (T2, NS); câu cũng lặp "cho driver và chip LED" với gạch thứ hai (dòng 100). Gợi ý: thay dòng 97 bằng "BUFO1-240 bảo hành 24 tháng, chính sách đổi mới, bảo hành và đổi trả tại HLB như sau." Giữ nguyên các gạch đầu dòng phía dưới. (-1 thuong_hieu)

## 2b. Cần người dùng quyết định
1. [Bảng thông số, H2 "Đèn nhà xưởng 240w IP40...", câu dòng 93 "bụi vừa cần từ IP54"] Cấp IP của BUFO1-240 là IP40 hay IP54. Trang sản phẩm ghi IP54 ở bảng thông số, IP40 ở khối đầu trang và phần mô tả (kèm câu "không có khả năng chống nước"); CSV 15/12/2026 ghi IP40. Phương án: (a) xác nhận IP40, giữ nội dung, nên sửa bảng thông số trên trang sản phẩm cho thống nhất; (b) xác nhận IP54, Agent Danh mục sửa bảng thông số, viết lại H2 IP theo IP54 (đổi heading cần lưu lại outline) và sửa vế "bụi vừa cần từ IP54" ở dòng 93. (-2 du_lieu, đã tính vào điểm chờ người dùng)
2. [Toàn trang] Danh mục chỉ có 1 model (BUFO1-240), câu hỏi outline mục 6 chưa có trả lời. Phương án: (a) đồng ý trang viết cho một model như hiện tại; (b) chờ thêm model 240W vào danh mục rồi viết lại phần so sánh. Cách viết hiện tại đúng với dữ liệu đang bán. (0 điểm, không trừ)

## 3. Kết quả kiểm tra cơ học
`python tools/kiem_tra_bai.py danh_muc/DM_den-led-nha-xuong-240w.md --gon`: 0 lỗi, 5 cảnh báo.
- "cham_danh_muc.md làm từ bản quy tắc cũ": đã Grep file gốc (file 1 dòng 47, cham_chung.md dòng 43, viet_danh_muc.md dòng 67) cho quy tắc giá không gắn ngày; cham_danh_muc.md dòng 26 đã có quy tắc này.
- Ba H3 FAQ "không có trong outline" (dòng 120, 124, 128): dương tính giả, như vòng 1, 2.
- Dòng 122 "Giá 124.800 đồng": dương tính giả, là tiền điện ước tính (0,24 x 10 x 26 x 2.000 = 124.800), không đổi.

## 4. Chưa kiểm tra được
- Không mở lại trang sản phẩm ở vòng này (chỉ đổi nhãn giá, số giá không đổi, đối chiếu với san_pham.json đọc 23/12/2026).

## 5. Điểm làm tốt
- Sửa đúng phạm vi, chỉ hai câu chứa ngày; câu dòng 71 vẫn giữ lưu ý giá đổi theo số lượng, thời điểm và tùy chọn hãng chip, hãng nguồn.
