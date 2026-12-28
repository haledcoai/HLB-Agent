# Sidebar danh mục và bộ lọc: ghi chép phỏng vấn
Ngày: 2026-12-28 · Mục tiêu: chốt kế hoạch làm lại sidebar, bộ lọc trang danh mục denlednhaxuongcaocap.com
Trạng thái: xong, người dùng duyệt ảnh giao diện 28/12/2026 ("Duyệt, làm luôn")

## Đã biết trước khi hỏi
- Sidebar hiện có 34 mục dàn phẳng, cao 1.850 px, 5 mục Điện Quang trống, thiếu 30W; điện thoại ẩn sidebar và ô sắp xếp.
- 114 sản phẩm chưa có thuộc tính WooCommerce; lọc giá qua đường link đã chạy đúng.
- Đề xuất ban đầu (chưa chốt): công suất dạng lưới nút, hãng là link danh mục con, lọc giá, IP, góc chiếu; thêm dòng thông số trên thẻ sản phẩm; điện thoại có hàng công suất, nút Bộ lọc, nút Sắp xếp.
- Chưa xem được mã giao diện và wp-admin.

## Tóm tắt các quyết định
- Công suất đứng đầu sidebar (câu 1).
- Hãng hiện theo công suất đang xem, chỉ hãng có hàng, bấm mở trang danh mục con (câu 2).
- Nhóm "cao cấp" hiện là "HLB (BUFO, B-series)" trong sidebar; giữ tên danh mục và đường link (câu 3).
- Bộ lọc gồm giá, cấp bảo vệ IP và góc chiếu (câu 4, người dùng đổi lại sau câu 6).
- Giá chia 5 mức chung: dưới 1, 1-2, 2-3, 3-5, trên 5 triệu; ẩn mức không có đèn (câu 5).
- Thẻ sản phẩm thêm quang thông và IP trong một dòng (câu 6).
- Điện thoại: hàng công suất vuốt ngang, nút Bộ lọc, nút Sắp xếp, đoạn giới thiệu thu gọn kèm Xem thêm (câu 7).
- Người dùng tự đưa mã lên wp-admin, Claude soạn mã và hướng dẫn từng bước (câu 8).
- Không cần bước chạy thử riêng; gửi ảnh toàn bộ giao diện để duyệt, duyệt xong thì làm theo (câu 9).
- Thu nhỏ nút gọi, nút Zalo trên điện thoại, ẩn khi mở bộ lọc.

## Các câu hỏi
### Câu 1 · Cách khách chọn đèn
- Hỏi: Khách gọi hoặc nhắn hỏi mua đèn thường nói điều gì trước tiên?
- Đã chốt: "Công suất. Khách nói sẵn 100W, 150W; công suất đứng đầu sidebar."

### Câu 2 · Cách hiện hãng
- Hỏi: Khi khách đang xem một công suất, phần hãng hiện thế nào?
- Đề xuất, chưa chốt: chỉ hiện các hãng có hàng ở công suất đang xem, bấm vào mở trang danh mục con đang có
- Đã chốt: "Theo công suất đang xem. Chỉ hiện hãng có hàng ở công suất đó, bấm mở trang danh mục con."

### Câu 3 · Tên nhóm "cao cấp"
- Hỏi: Nhóm "Đèn LED nhà xưởng cao cấp" (BUFO, B-series) đổi tên hiển thị trong sidebar thành gì?
- Đề xuất, chưa chốt: "HLB (BUFO, B-series)"; chỉ đổi chữ trong sidebar, giữ tên danh mục và đường link
- Đã chốt: "HLB (BUFO, B-series). Ghi rõ đơn vị phân phối và tên dòng đèn."

### Câu 4 · Tiêu chí lọc
- Hỏi: Bộ lọc gồm những tiêu chí nào?
- Đề xuất, chưa chốt: giá, cấp bảo vệ IP, góc chiếu
- Đã chốt: "Giá và IP. Bỏ góc chiếu vì nhiều đèn có cả 90° và 120°." (đã được thay bằng câu dưới)
- Chốt lại sau câu 6: "Quay lại, thêm phần góc chiếu ở sibar."

### Câu 5 · Cách chia khoảng giá
- Hỏi: Khoảng giá chia thế nào?
- Đề xuất, chưa chốt: một bộ 5 mức chung (dưới 1, 1-2, 2-3, 3-5, trên 5 triệu), danh mục nào không có đèn ở mức nào thì ẩn mức đó
- Đã chốt: "5 mức chung. Dưới 1, 1-2, 2-3, 3-5, trên 5 triệu; ẩn mức không có đèn."
- Đề xuất, chưa chốt: danh mục chỉ có một mức giá thì ẩn cả phần lọc giá; 3 sản phẩm chưa có giá để ngoài các mức

### Câu 6 · Thông số trên thẻ sản phẩm
- Hỏi: Thẻ sản phẩm ở trang danh mục hiện thêm thông số nào?
- Đề xuất, chưa chốt: quang thông và IP
- Đã chốt: "Quang thông và IP. Ví dụ 13.000 lm, IP54; gọn trong một dòng."

### Câu 7 · Điện thoại
- Hỏi: Trên điện thoại hiện những gì ở đầu trang danh mục?
- Đề xuất, chưa chốt: hàng công suất vuốt ngang, nút Bộ lọc (hãng, giá, IP), nút Sắp xếp
- Đã chốt: "Mẫu và thu gọn. Như ảnh mẫu, đoạn giới thiệu rút còn vài dòng kèm Xem thêm."

### Câu 8 · Ai sửa giao diện
- Hỏi: Ai sẽ đưa mã mới lên giao diện website?
- Đã chốt: "Tôi tự dán. Claude soạn mã và hướng dẫn từng bước, bạn dán vào wp-admin."

### Câu 9 · Cách chạy thử
- Hỏi: Chạy thử thế nào trước khi khách thấy?
- Đề xuất, chưa chốt: đóng gói thành một plugin riêng, lúc đầu chỉ tài khoản quản trị thấy bố cục mới, duyệt xong mới bật cho khách
- Đã chốt: "Không cần, gửi ảnh toàn bộ giao diện cho tôi. Rồi chốt làm theo"

## Việc còn bỏ ngỏ
- B11-50 (50W) nằm nhầm ở "cao cấp 100W": 28/12/2026 người dùng đồng ý gỡ, Agent gỡ qua API thì link mới báo 404 (đúng lỗi 23/12/2026) nên đã trả về như cũ -> người dùng đổi danh mục trong wp-admin rồi lưu Đường dẫn tĩnh
- 5 mẫu Rạng Đông HB03L ghi IP40, 3 mẫu cùng dòng ghi IP65 -> người dùng kiểm với hãng
- Mô tả danh mục ghi số mẫu cũ: 100W ghi 19 (đang hiện 20 vì B11-50 nằm nhầm), 150W ghi 21 (thực tế 22) -> người dùng quyết định sửa

## Kết quả
- Plugin `plugin/hlb-loc-san-pham.zip` đã chạy đúng trên website thử có 114 sản phẩm thật (PHP 7.4, WooCommerce 11.4.1), giao diện mô phỏng.
- Thông số đọc thẳng từ ô "Tiêu chuẩn" và "Thông số kỹ thuật" của sản phẩm, không phải nhập tay. Bỏ bước lập bảng nhập.
- 28/12/2026: người dùng đã cài. Kiểm website thật đạt: 11 danh mục công suất, 6 kiểu lọc, máy tính, điện thoại, máy tính bảng; link lọc trỏ về danh mục gốc; tốc độ ngang các trang khác.
