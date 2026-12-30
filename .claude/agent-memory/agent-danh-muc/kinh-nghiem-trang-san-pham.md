---
name: kinh-nghiem-trang-san-pham
description: Cách đọc khác biệt giữa các model trong danh mục công suất (trang sản phẩm, in tiếng Việt trên Windows)
metadata:
  type: project
---

- `san_pham.md` thiếu cân nặng, kích thước, điện áp, góc chiếu, độ cao treo, loại chip COB/SMD: phải tải từng trang sản phẩm mới so được model. Giá gạch ngang (giá cao nhất) cũng nằm ở dòng sau "Giá:".
- Python in tiếng Việt ra stdout lỗi cp1252: đặt `PYTHONIOENCODING=utf-8`.
- Sản phẩm mới chưa có trong CSV (`thong_so` null sau `doc`): tải HTML trang sản phẩm, tách các thẻ <table> là có đủ bảng thông số.
