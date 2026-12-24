## Dữ liệu cần dùng

| Số liệu | Nguồn | Đúng cho |
|---|---|---|
| Nhóm khí IIA, IIB, IIC; cấp nhiệt T1-T5; Zone 1, Zone 2 | Trang sản phẩm Paragon EEW BHY/Q1 (paragonmall.vn/den-phong-chong-chay-no-eew-bhy-q1-paragon), ví dụ cách đọc nhãn | Riêng mã Exedmb II CT5, IP65; chỉ dùng làm ví dụ đọc nhãn |
| Chuẩn Ex đúng: IEC 60079, TCVN tương ứng, QCVN | Tra lại khi viết (văn bản tiêu chuẩn, `tieu_chuan_da_kiem.csv`); tra không ra thì bỏ | Cả dòng đèn Ex |
| KCN Hòa Khánh khoảng 394 ha, KCN Liên Chiểu 182,05 ha, cụm Hòa Cầm; Nhà máy điện LNG Hòa Ninh, bến cảng lỏng/khí Liên Chiểu | WebSearch 24/12/2026 (baodautu.vn, vcci.com.vn); kiểm lại nguồn gốc trước khi viết | Số liệu quy hoạch; chỉ nhắc khi cần ví dụ khu lắp, không bắt buộc |
| Giao hàng toàn quốc từ kho Hà Nội, bảo hành, đổi trả | Knowledge mục 1, 1.1 | Chính sách HLB (đèn nhà xưởng thường) |

Chưa đọc được: paragonmall.vn bằng script (timeout), đã đọc bằng WebFetch. Không có thông số hãng về độ ăn mòn theo vùng ven biển: tự tra tiêu chuẩn IP, vật liệu (nhôm đúc, inox 316) từ nguồn công khai khi viết; không có thì bỏ.

## Link

**Link nội bộ trong bài mới** (đã kiểm HTTP 200):
- "đèn chống cháy nổ là gì" -> /tu-van/den-chong-chay-no-la-gi/ (H2 khu nào cần loại nào)
- "tiêu chuẩn đèn chống cháy nổ" -> /tu-van/tieu-chuan-den-chong-chay-no/ (H3 Đọc nhãn Ex)
- "đèn chống cháy nổ 1m2" -> /tu-van/den-chong-chay-no-1m2/ (H2 Chọn theo từng trường hợp)
- "đèn LED highbay chống cháy nổ" -> /tu-van/den-led-highbay-chong-chay-no/ (H2 Chọn theo từng trường hợp)
- Danh mục: "đèn LED nhà xưởng 100W" -> https://denlednhaxuongcaocap.com/den-led-nha-xuong-100w/ (FAQ về khu không cháy nổ). Website chưa có danh mục chống cháy nổ.

**Link ngoài:** 0.

**Link từ bài cũ về bài mới (phần C khi viết):**
- /tu-van/den-chong-chay-no-philips/ (đoạn mua hàng xa, anchor "đèn chống cháy nổ tại Đà Nẵng")
- /tu-van/den-chong-chay-no-1m2/ (đoạn giao hàng, anchor "đèn chống cháy nổ tại Đà Nẵng")
- /tu-van/den-led-highbay-chong-chay-no/ (đoạn kho hóa chất, anchor "đèn chống cháy nổ tại Đà Nẵng")

## Lưu ý khi viết

- Phải tự tra nhãn Ex và tiêu chuẩn; bài không nêu thông số model cụ thể (đã có ở bài công suất).
- Không nêu tên cửa hàng, đại lý ở Đà Nẵng (không có nguồn kiểm chứng), không link top SERP; đổi nếu người dùng chọn nêu hệ thống bán lẻ hãng ở câu hỏi 1. Địa chỉ Paragon Đà Nẵng trong SERP (126 Điện Biên Phủ, Thanh Khê) là snippet, hai nguồn ghi không khớp, chưa xác minh.
- Bài lần 2 là bài chọn nơi mua: ba kênh, tiêu chí, câu hỏi, so báo giá. Phần nhãn Ex chỉ nói trong H2 câu hỏi (xin tem, mã, nhóm khí, cấp T); giải thích chi tiết nhãn Ex dẫn link tiêu chuẩn, không lặp. Ẩm, mặn ven biển chỉ ở FAQ.
- Giá: không có giá Ex trên website HLB; chỉ nêu khoảng giá thị trường tự tra khi viết (ví dụ MPE LE-120 40W 1m2 có đại lý ghi 2.798.600 đồng, hoangphatlighting.vn, 24/12/2026), không có nguồn ổn thì bỏ.
- Bảng ý (phần C): kênh mua, hồ sơ Ex, bảo hành, báo giá, IP với Ex, HLB vai trò: mỗi ý một H2.
- Không viết "HLB có điểm bán ở Đà Nẵng". Bán và giao toàn quốc từ kho Hà Nội.
- Trước khi viết, chạy lại `trung_noi_bo.py --cung-loat` để tránh lặp ý "đọc nhãn Ex" với bài 80W, highbay.
- Bài chưa có nhiều yếu tố kỹ thuật tính toán; có phần Ex nên cần câu hỏi 3 mục 4 outline.

## Bài cũ 4157

Bỏ 12 ý. Sai hoặc không kiểm chứng (8): "IECEx, ATEX" không kèm hồ sơ, 130 lm/W, chip Nichia/Cree/Bridgelux, tư vấn 24/7, hỗ trợ phí vận chuyển nội thành Hà Nội và TP.HCM trong 5 km, bảo hành 2 năm của Philips, "sản xuất 70% trong nước" của Rạng Đông, tiết kiệm 50% so với huỳnh quang. Ngoài phạm vi (4): bóng huỳnh quang 1m2 giá rẻ, đại lý Rạng Đông chung chung, chụp đèn chống cháy nổ, giới thiệu hãng. Ảnh cũ (đã xem 24/12/2026): dùng 4158 (đèn tròn vàng, đại diện) và 4159 (máng 1m2 hộp xanh) với alt không gắn hãng; bỏ 4160 (máng đôi 1m2, trùng dạng 4159). Cả 3 ảnh có chữ mờ denlednhaxuongcaocap, alt cũ gắn hãng không xác nhận được.

## Chủ đề nên viết bài riêng

"Đèn chống cháy nổ Rạng Đông" (chưa có bài); "giá đèn chống cháy nổ"; "phân loại Zone 1, Zone 2 cho kho hóa chất".
