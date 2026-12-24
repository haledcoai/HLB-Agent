---
name: xoa-watermark-anh-bai-cu
description: Ảnh bài cũ HLB có watermark DENLEDNHAXUONGCAOCAP; gỡ bằng tools/xoa_watermark.py, không inpaint
metadata:
  type: reference
---

- Ảnh bài cũ có watermark giữa ảnh: gỡ bằng `python tools/xoa_watermark.py` (người dùng chốt 24/12/2026 sau khi chê 3 ảnh bài móc treo bị nhòe vì inpaint). Cách dùng ở `tao-anh.md`, mục Quy trình.
- nguon `website` giữ URL cũ (còn watermark): ảnh đã xóa watermark ghi `--nguon nguoi-dung` để wp_draft tải bản sạch.
- Media bài cũ có thể gắn nhãn sai (media 2001 "3030" thực là chip vuông kiểu COB, logo bị cắt): xem ảnh thật trước khi ghép.
- `tao_anh.py duyet` tự chạy bị auto mode chặn: để người dùng duyệt trên bảng.
