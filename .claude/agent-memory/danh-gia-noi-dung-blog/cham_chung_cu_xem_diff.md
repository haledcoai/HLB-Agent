---
name: cham-chung-cu-xem-diff
description: Khi kiem_tra_bai báo cham_chung.md cũ, xem git diff commit gần nhất của file 1/Knowledge trước khi đọc cả file gốc; lỗi hay gặp bài cầu trục
metadata:
  type: feedback
---

Cảnh báo "cham_chung.md làm từ bản quy tắc cũ": chạy `git log -3 -- 1_Project_Instructions_HLB.md 2_Knowledge... cham_chung.md` rồi `git show <commit>` xem đổi gì; nếu thay đổi đã chép vào cham_chung.md cùng commit (ví dụ a8343c8, 28/12/2026, chỉ đánh số heading danh mục) thì đọc cham_chung.md là đủ, ghi lý do vào mục 3 báo cáo.
**Why:** đọc lại hai file gốc tốn token; lần 29/12/2026 thay đổi không liên quan blog.
**How to apply:** thay đổi chạm quy tắc blog mà chưa có trong cham_chung.md thì vẫn đọc mục gốc liên quan bằng Grep.

Bài cầu trục (29/12/2026): sapo hay có hai câu mục lục ("Bài viết này hướng dẫn... Bạn cũng biết..."); tài liệu hãng Mỹ hi-hyperlite (WebFetch đọc được) ghi đèn MH có "filament", bài chép thành "sợi đốt" cho đèn cao áp.
