---
name: loi-hay-gap-bai-dia-diem
description: Lỗi hay gặp ở bài "đèn X tại <thành phố>" (nơi mua): sapo đổi tên thành phố vẫn đúng, Zone gộp bụi, link danh mục ngầm IP
metadata:
  type: project
---

- Bài nơi mua theo thành phố (Đà Nẵng, Hà Nội cùng loạt): phép thử I6 (d) là đổi tên thành phố; sapo không có chi tiết riêng địa phương thì Chưa đạt (BB).
- HLB không bán đèn Ex (tổng hợp 08/12/2026), CSV 0 dòng "chống nổ"; câu "HLB không có điểm bán tại Đà Nẵng" khớp Knowledge (chỉ địa chỉ Hà Nội).
- Hay gộp "hơi, khí hoặc bụi" với Zone 1/2 và nhóm IIA-IIC (chỉ cho khí); vùng bụi chưa có trong tieu_chuan_da_kiem.csv, không gợi ý mã.
- Link danh mục công suất làm "ví dụ đèn IP65": danh mục 100W có IP40, IP54, IP65; kiểm bằng curl đếm "IP[0-9][0-9]" trên trang danh mục.
- Ý "thay bóng LED vào chụp cũ" đã có ở bài Philips dòng 170; bài chống nổ khác nhắc lại là trùng ý D13.
- Gợi ý câu nhắc HLB trong bài Ex: không viết "nhà bán ở xa như HLB" (ngầm HLB bán đèn Ex khi 2b báo giá còn chờ). Vòng 2 đếm lại từ FAQ đã sửa (dễ lệch 40-80).
- Giá/dải công suất HALEDCO Ex: haledco.com không phải WP (API 403); curl danh mục con /den-led/den-led-chong-chay-no/{den-tuyp,den-pha,den-highbay,den-op-tran} để đủ model (bài HN sót TL3-9, FL3-250..500). Giá ở "Giá bản lẻ đề xuất" sau "Mã sản phẩm".
- HALEDCO có chi nhánh Đà Nẵng, HCM (trang /lien-he): sapo nêu HLB + 4 hãng vẫn đúng khi đổi thành phố.
- In tiếng Việt từ Python trên máy: dùng `python -X utf8` và `sys.stdout.reconfigure(encoding='utf-8')`, ghi ra file rồi cat.
