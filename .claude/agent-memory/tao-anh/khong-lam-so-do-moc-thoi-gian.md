---
name: khong-lam-so-do-moc-thoi-gian
description: Người dùng loại bỏ sơ đồ mốc thời gian (timeline) của bài chip Samsung; không tự đề xuất làm sơ đồ dạng này
metadata:
  type: feedback
---

17/12/2026, bài chip LED Samsung: người dùng bấm "Loại bỏ ảnh" cho sơ đồ ba mốc thời gian Samsung ngừng dòng chiếu sáng, ghi chú "Không nên làm ảnh như vậy, lần sau không được làm".

**Why:** ảnh chỉ lặp ba ngày đã có trong chữ, không thêm thông tin.
**How to apply:** dòng `[ẢNH]` chỉ là mốc thời gian hoặc vài ngày liệt kê thì báo trong `ghi_chu_agent` đề nghị bỏ chỗ ảnh, không vẽ sơ đồ timeline. Sơ đồ Python chỉ làm khi có số hoặc quan hệ mà chữ khó diễn đạt (so sánh lm/W, bố trí đèn).
