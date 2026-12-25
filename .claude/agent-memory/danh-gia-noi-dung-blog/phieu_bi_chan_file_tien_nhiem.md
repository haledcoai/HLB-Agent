---
name: phieu-bi-chan-file-tien-nhiem
description: phieu_duyet.py ghi từ chối khi kiem_tra_bai.py còn LỖI trùng với file bài tiền nhiệm, kể cả khi trưởng phòng dặn không tính
metadata:
  type: project
---

25/12/2026, bài mẫu nhà xưởng nhỏ (viết lại 3603): file cũ Bai_mau-nha-xuong-200m2.md còn trong bai_viet/ nên script báo LỖI trùng 45%, phieu_duyet.py không cho ghi phiếu, không có cờ loại trừ.
**Why:** script tự so mọi file trong bai_viet/; agent chấm chỉ đọc, không được chuyển file.
**How to apply:** vẫn chấm đủ, lưu báo cáo tay vào .danh_gia/bao_cao/<bài>_<giờ>_vong<n>.md, ghi lệnh phiếu dự kiến và xếp việc xử lý file cũ vào 2b. Lần sau kiểm tra sớm file tiền nhiệm để báo ngay. Vòng 2 khi vòng 1 không có phiếu: `lan-truoc`, `khac` báo chưa có, nên chấm đủ (`--che-do du`), đối chiếu báo cáo vòng 1 lưu tay.
