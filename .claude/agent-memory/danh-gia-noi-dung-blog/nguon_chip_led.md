---
name: nguon-chip-led
description: Khi chấm bài chip LED (Samsung, Cree...): nguồn hãng bị chặn, lỗi hay gặp về công suất danh định và so sánh hãng chip
metadata:
  type: reference
---

Bài chip LED Samsung (17/12/2026): web.archive.org bị chặn với WebFetch, semiconductor.samsung.com trả 404 nên số liệu chip ghi "chưa kiểm tra được". Trang sản phẩm HLB đọc được (B5-100, BUFO, Rạng Đông HB0xL ghi hãng chip ở mục "Xuất xứ chip LED").
Lỗi hay gặp: cột công suất chip ghi loại danh định (0,2W, 0,5W) nên chia quang thông không ra lm/W công bố; câu "chip hãng khác vẫn đủ dùng" ngầm hạ hãng khác (T4); câu CRI áp cho cả bảng dù chỉ vài dòng có CRI.
**How to apply:** tính lại lm/W từng dòng bảng chip bằng Python; đối chiếu giá model hãng khác được đặt vào nhóm "ngân sách hạn chế".
