---
name: loi-hay-gap-bai-phu-kien
description: Lỗi hay gặp ở bài phụ kiện treo đèn (xích exit, xích highbay) và cách kiểm TCVN 13456 trên atld.vn
metadata:
  type: project
---

- Bài xích exit và bài xích highbay (`Bai_xich-treo-den.md`) cùng khuôn H2 (chất liệu, móc/xà gồ, giá, lỗi): luôn chạy `trung_noi_bo.py --cung-loat` và so mốc cỡ xích theo kg giữa hai bài (23/12/2026 lệch: exit 1-3 kg dùng 1,6-2 mm, highbay dưới 3 kg dùng 4 mm).
- Bảng cỡ xích theo kg không có nguồn tải, agent viết tự đề xuất "chúng tôi chọn dư tải": xếp 2b.
- Kết bài hay gộp khối lượng đèn vào lý do chọn inox, lệch bảng cỡ.
- Khi sửa câu chuyển H2, agent viết hay thay bằng câu khái quát sai ("cả bốn lỗi tránh được nếu..."): đối chiếu từng mục trong danh sách. `trung_noi_bo.py` không có cờ --cung-loat (chạy lỗi 24/12/2026), so tay bằng Grep.
- TCVN 13456:2022 đọc được bằng curl https://www.atld.vn/law/969/content (mục 4.5: 120 min; 5.2.8: 2-2,7 m). Python `-I` bỏ qua PYTHONIOENCODING, in tiếng Việt ra console lỗi cp1252: ghi ra file rồi Read.
- Bài móc (24/12/2026): tải tối thiểu làm tròn xuống; ví dụ B3-150 x1,65 dùng lại của bài xích (D13); giá móc haledco.com ghi M16, M18 là "ty treo", M16 trùng giá M8. Cân nặng B3 lấy bằng curl trang SP rồi lọc "Cân nặng" (CSV không có).

**Why:** vòng 1 bài xích exit 23/12/2026.
**How to apply:** khi chấm bài phụ kiện, treo đèn, đèn sự cố.
