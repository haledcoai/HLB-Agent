## 1. Search intent

Người tìm muốn biết tủ điện chiếu sáng là gì, gồm thiết bị nào, có mấy loại (timer, PLC) và giá bao nhiêu để chọn mua. Phần lớn kết quả nghiêng về tủ cho đèn đường, công cộng, ngoài trời; người đứng ở khâu thiết kế, mua tủ là chủ xưởng, nhà thầu cơ điện, kỹ sư điện.

## 2. Định dạng nội dung

Top 8: 3 bài chữ, 5 trang sản phẩm hoặc danh mục của hãng bán tủ; bài "là gì, cấu tạo, phân loại, báo giá" vẫn xếp hạng nên viết blog được. Website HLB không có danh mục tủ điện (`danh_muc.py tim` không khớp), HLB cũng không bán tủ, nên bài là tư vấn chọn tủ cho đèn nhà xưởng. Các bài top viết cho đèn đường, không bài nào tính dòng tủ từ số đèn LED hay cách chia nhóm mạch cho xưởng.

## 3. Gộp hay tách

Gộp: tủ điện điều khiển chiếu sáng, tủ chiếu sáng timer, tủ chiếu sáng PLC, tủ điều khiển chiếu sáng 3 pha (cùng kết quả top). Tách (ngoài phạm vi chiếu sáng nhà xưởng): giá tủ điện chiếu sáng ngoài trời, báo giá tủ điều khiển chiếu sáng đèn đường, tủ chiếu sáng thông minh cho đèn đường. Chỉ giữ một mục giá tham khảo theo dòng điện trong bài này.

## 4. Trùng chủ đề trên website

Bài cũ cùng từ khóa: https://denlednhaxuongcaocap.com/tu-van/tu-dien-chieu-sang/ (ID 2766, đăng 2020, sửa 16/12/2026, tên "TOP 7 loại tủ điều khiển chiếu sáng ngoài trời, trong nhà bán chạy"). Đề xuất viết lại, giữ URL, đổi tiêu đề và bỏ phần đèn đường, công cộng. Bài gần: `thiet-ke-dien-cong-nghiep` (ID 4438, quy trình thiết kế điện công nghiệp tổng quát, mục tính tủ điện chỉ vài dòng, không tính tủ chiếu sáng); bài này chỉ chiếu sáng nhà xưởng. Không có trang danh mục hay sản phẩm nào khác nhắm cùng từ khóa. `trung_noi_bo.py` không thấy bài HLB trong repo gần chủ đề.

## 5. Phạm vi

Tủ điện điều khiển và bảo vệ chiếu sáng trong nhà xưởng, nhà kho thuộc hệ thống chiếu sáng nhà xưởng, nằm trong phạm vi nếu bài viết theo tải đèn LED của xưởng. Tủ đèn đường, chiếu sáng công cộng, sân vườn ngoài phạm vi (Knowledge mục 4) nên bỏ. Chủ đề kề lĩnh vực điện, HLB không bán tủ; xem câu hỏi 1 trong outline.

## Ý giữ từ bài cũ (ID 2766)

| Ý giữ | Dùng ở |
|---|---|
| Cấu tạo: vỏ tủ, aptomat tổng, contactor, timer, thanh cái, đèn báo, công tắc auto/tay | H2 tủ gồm những thiết bị nào |
| Các loại: timer, PLC, tự động; chế độ tự động và bằng tay | H2 chọn loại tủ |
| Bản vẽ, sơ đồ nguyên lý, sơ đồ đấu nối | H3 sơ đồ nguyên lý; H2 chia nhóm mạch |
| Thông số điện áp, dòng định mức, IP54/IP42 | H2 tính dòng; H2 vỏ tủ và IP |
| Khoảng giá tủ theo loại | H2 giá tham khảo |

Bỏ 9 ý: 5 sai hoặc lỗi thời (giá năm 2020, IEC 60439-1 đã thay bằng IEC 61439, IEC 62271 và dòng 2500A là tủ trung thế, câu hỏi trắc nghiệm "Phát biểu nào sau đây sai"), 4 ngoài phạm vi (tủ đèn đường, GPRS, tủ công cộng, đèn chiếu sáng bên trong tủ điện). Chi tiết ở `ghi_chu_viet.md`.
