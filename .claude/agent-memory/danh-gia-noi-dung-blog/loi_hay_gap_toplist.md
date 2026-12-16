---
name: loi-hay-gap-toplist
description: Lỗi hay sót ở bài toplist đèn chống cháy nổ khi chấm (G10, lặp "đối chiếu giấy chứng nhận", kết bài xếp sai loại đèn)
metadata:
  type: feedback
---

Bài toplist đèn chống cháy nổ (20W, 16/12/2026) sau khi sửa vẫn còn: câu quy trình kiểu "số thứ tự không phải xếp hạng", "bài không nêu giá", tham chiếu "Knowledge" trong phần B; vế "với điều kiện nhãn Ex khớp vùng nguy hiểm" lặp ở mọi mục; kết bài gom đèn trọn bộ đui E27 (Paragon, Thiên Lộc) vào nhóm "bulb thay nguồn sáng".
**Why:** agent viết sửa theo danh sách lỗi cũ, ít rà lại toàn bài theo file 1 mục 7.1.
**How to apply:** khi chấm toplist, grep "trang", "hãng công bố", "Knowledge", "theo danh sách" trong phần B; đối chiếu kết bài với mô tả từng mục. Nguồn hãng (rangdong, hasoco, anlacphat, denledthienloc, zalaa) WebFetch đọc được; serp lưu sẵn trong nghien_cuu/<bài>/serp/.
Bài 0.6m (16/12/2026, vòng 2): sửa G10 vẫn sót cụm "trong cùng một mô tả", "ở bảng thông số" (cả trong ô bảng); haledco.com, hasoco.vn, diennuocquocdung.com WebFetch được. cham_chung.md đang cũ (script báo) nhưng vòng 2 chỉ cần cham_blog.md.
