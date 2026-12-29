---
name: nguon-van-ban-xay-dung
description: Cách đọc PDF văn bản pháp luật (Thông tư cấp công trình) và lỗi hay gặp ở bài kiến thức nhà xưởng
metadata:
  type: reference
---

- Thông tư 34/2026/TT-BXD (cấp công trình, thay 06/2021): PDF datafiles.chinhphu.vn/cpp/files/vbpq/2026/7/34-bxd.pdf tải bằng curl, đọc pypdf. Bảng 2 Phụ lục II mục 2.1.1 có 6 tiêu chí (cả độ sâu ngầm, tầng ngầm). luatvietnam.vn xác nhận số hiệu; thuvienphapluat 403.
- Python với `-I` bỏ qua PYTHONIOENCODING: dùng `sys.stdout.reconfigure(encoding='utf-8')`; pypdf cần đường dẫn Windows (`cygpath -w`) khi chạy từ Git Bash.
- Bài khấu hao (29/12/2026): TT 45/2013 gốc bị chặn, đối chiếu qua serp/06 amis (Điều 10 khoản 3). Lỗi gặp: điều kiện "kéo dài" áp cho mọi lần đổi, thiếu bước phê duyệt khi ngoài khung; "bốn điều kiện" thay vì ba tiêu chuẩn Điều 3. Cảnh báo giá của script với nguyên giá giả định là dương tính giả.
- Bài nhà xưởng là gì (25/12/2026): lỗi gặp là sapo hứa "đèn cách nhau bao xa" trong khi thân bài nói phải DIALux; khuyên bắt đèn vào dầm sau khi cảnh báo khoan dầm chịu lực; định nghĩa khẩu độ tự mâu thuẫn.
