---
name: xoa-watermark-anh-bai-cu
description: Ảnh bài cũ HLB có watermark DENLEDNHAXUONGCAOCAP; cách xóa bằng OpenCV inpaint và giới hạn
metadata:
  type: reference
---

- Ảnh bài cũ media 600 px có watermark giữa ảnh. Xóa: `pip install opencv-python-headless`, mask = |ảnh - medianBlur(15)| > 14 trong dải watermark, dilate, `cv2.inpaint` TELEA (chạy python không `-I`, vì -I mất numpy). Hợp ảnh chip nền trắng/xám; hỏng với logo chữ mảnh: lấy logo chính hãng ở trang hãng.
- nguon `website` giữ URL cũ (còn watermark): ảnh đã xóa watermark ghi `--nguon nguoi-dung` để wp_draft tải bản sạch.
- Media bài cũ có thể gắn nhãn sai (media 2001 "3030" thực là chip vuông kiểu COB, logo bị cắt): xem ảnh thật trước khi ghép.
- `tao_anh.py duyet` tự chạy bị auto mode chặn: để người dùng duyệt trên bảng.
