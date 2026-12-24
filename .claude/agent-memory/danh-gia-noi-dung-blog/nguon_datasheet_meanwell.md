---
name: nguon-datasheet-meanwell
description: Cách đọc datasheet PDF Mean Well khi Read/WebFetch không đọc được PDF; lỗi hay gặp ở bài nguồn (driver)
metadata:
  type: reference
---

- WebFetch PDF meanwell.com/Upload/PDF/<model>/<model>-SPEC.PDF trả binary nhưng lưu file vào tool-results; Read PDF lỗi (không có pdftoppm). Dùng `python -I -c "import pypdf..."` trích text ra .txt (đặt PYTHONIOENCODING=utf-8), rồi Grep "%" để lấy hàng hiệu suất.
- Hàng hiệu suất trong text trích ra theo thứ tự cột model (12, 15, 20, 24...), ví dụ HLG-240H-24 92,5%, ELG-240-24 92%, XLG-240 91-93%.
- Lỗi hay gặp (bài nguồn Meanwell 22/12/2026): lấy hiệu suất "up to" của cả dòng (trang series) hoặc bản 54V so với model 24V cụ thể, rồi tính chênh nhiệt sai. Luôn mở datasheet đúng model, đúng điện áp.
- curl -A "Mozilla/5.0" tải thẳng PDF được. `python -I` bỏ qua PYTHONIOENCODING: ghi text ra file bằng open(...,encoding='utf-8') thay vì print.
- Thứ tự cột không cố định: ELG-240 in cột 54,48,36,24,42V; luôn grep dòng tên model ngay trên hàng % để ghép cột.
- HLG, ELG, XLG đều phải giảm tải khi điện áp vào thấp (note 5 datasheet); lập luận "chọn HLG vì nhận từ 90VAC" cho lưới 220V là yếu.
- pypdf `extract_text(extraction_mode='layout')` giữ cột thẳng hàng theo model, hết phải đoán thứ tự cột.
- Bản có biến trở khác nhau giữa các dòng: ELG, HLG-185H A/AB; HLG-240H A/AB/C; HLG-320H chỉnh áp A/C. Câu gộp "ELG, HLG bản A, AB" là sai.
- Giá Gia Lực: `curl -L "gialuctech.com/?s=<mã>&post_type=product"` tự chuyển trang sản phẩm, lấy `"price":` trong JSON.
- Trang series i=519 (LED driver) đọc được bằng WebFetch: dải W, dải điện áp vào, bảo hành từng dòng.
