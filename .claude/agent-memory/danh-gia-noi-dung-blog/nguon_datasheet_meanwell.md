---
name: nguon-datasheet-meanwell
description: Cách đọc datasheet PDF Mean Well khi Read/WebFetch không đọc được PDF; lỗi hay gặp ở bài nguồn (driver)
metadata:
  type: reference
---

- WebFetch PDF meanwell.com/Upload/PDF/<model>/<model>-SPEC.PDF trả binary nhưng lưu file vào tool-results; Read PDF lỗi (không có pdftoppm). Dùng `python -I -c "import pypdf..."` trích text ra .txt (đặt PYTHONIOENCODING=utf-8), rồi Grep "%" để lấy hàng hiệu suất.
- Hàng hiệu suất trong text trích ra theo thứ tự cột model (12, 15, 20, 24...), ví dụ HLG-240H-24 92,5%, ELG-240-24 92%, XLG-240 91-93%.
- Lỗi hay gặp (bài nguồn Meanwell 22/12/2026): lấy hiệu suất "up to" của cả dòng (trang series) hoặc bản 54V so với model 24V cụ thể, rồi tính chênh nhiệt sai. Luôn mở datasheet đúng model, đúng điện áp.
- Trang series i=519 (LED driver) đọc được bằng WebFetch: dải W, dải điện áp vào, bảo hành từng dòng.
