---
name: loi-hay-gap-bai-nguon
description: Lỗi hay gặp ở bài nguồn LED rời (12V, 24V) và mẹo chạy phieu_duyet
metadata:
  type: feedback
---

- Ví dụ sụt áp hay tính theo dòng định mức của nguồn (30A) thay cho dòng tải thực (24A): tính lại bằng dòng tải.
- Bảng chiều dài dây tối đa phải làm tròn xuống, làm tròn gần nhất là vượt mức %.
- Câu dẫn "phần tiếp theo", "phần dưới" là câu chuyển mục được phép (file 1 dòng 117, 162), không bắt G10; vế "chưa nêu ở các phần trên" thì bắt.
- Bài nguồn dễ trùng ý `Bai_nguon-meanwell.md` (quy ước 80%, quạt tổ ong hút bụi).
- `phieu_duyet.py ghi --van-de`: trường thứ 3 là khóa tiêu chí (du_lieu, cau_truc...), không phải mã D4.
- Datasheet Meanwell LRS/HLG tải bằng curl rồi pypdf (xem [[nguon-datasheet-meanwell]]).

**Why:** rút từ lần chấm Bai_nguon-led-12v 23/12/2026.
**How to apply:** khi chấm bài về nguồn, driver rời.
