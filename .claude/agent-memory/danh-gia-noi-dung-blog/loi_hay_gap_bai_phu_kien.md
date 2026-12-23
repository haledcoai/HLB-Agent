---
name: loi-hay-gap-bai-phu-kien
description: Lỗi hay gặp ở bài phụ kiện treo đèn (xích, móc) và cách tra nhanh cân nặng, độ cao lắp trên trang sản phẩm
metadata:
  type: project
---

- CSV không có cân nặng, kích thước, độ cao lắp: curl trang sản phẩm rồi regex "Cân nặng", "Kích thước", "độ cao" (cắt trước "Sản phẩm liên quan").
- Trang ghi "không gian nhà xưởng với độ cao khoảng X-Y m" là độ cao xưởng, không phải độ cao đáy đèn; cùng công suất khác model thì khác (B3-100 5-6 m, B7-100 6-8 m). Bắt lỗi áp theo công suất.
- Bài xích highbay và bài xích exit cùng loạt: so chéo số cỡ xích và trùng ý (chất liệu, móc, lỗi hay gặp, FAQ cáp) bằng `trung_noi_bo.py --cung-loat`.
- Ngưỡng cỡ xích theo kg mà phần C ghi "kinh nghiệm người viết" là khẳng định không nguồn (BB); gợi ý thay bằng cột tải ước tính x hệ số.
- Báo câu khái quát mâu thuẫn (vd chóa nhựa "công suất nhỏ" vs chao UFO 200W): grep cả bài, nhất là kết bài, liệt kê đủ vị trí ở vòng 1 (bài chóa đèn vòng 2 còn sót kết bài).

**Why:** chấm bài xích treo đèn 23/12/2026 gặp đủ 4 điểm này.
**How to apply:** bài phụ kiện, lắp đặt có số tải, độ cao, cỡ.
