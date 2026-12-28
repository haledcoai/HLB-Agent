# Hướng dẫn cài plugin "HLB Giao diện"

File cài: `plugin/hlb-giao-dien.zip`. Bấm Kích hoạt xong khách **vẫn thấy giao diện cũ**, chỉ quản trị viên thấy giao diện mới. Khách chỉ thấy khi bấm nút Bật cho khách ở bước 4.

## 1. Sao lưu
Trong trang quản lý hosting, tạo một bản sao lưu gồm cả file và cơ sở dữ liệu. Chưa biết cách thì nhờ nhà cung cấp hosting làm giúp trước khi cài.

## 2. Cài
Phải dùng tài khoản có vai trò **Quản trị viên** (Administrator). Tài khoản quản lý cửa hàng không cài được plugin.
1. Vào wp-admin, chọn **Plugin**, **Cài mới** (Add New).
2. Bấm **Tải plugin lên** (Upload Plugin), chọn file `hlb-giao-dien.zip`, bấm **Cài đặt**.
3. Bấm **Kích hoạt** (Activate).

## 3. Xem thử
- **Máy tính:** đang đăng nhập quản trị thì mở website là thấy giao diện mới.
- **Điện thoại:** vào **Giao diện**, **HLB Giao diện**, chép link xem thử, gửi sang điện thoại rồi mở. Máy nào mở link này thì thấy giao diện mới trong 1 ngày.

Xem đủ: trang chủ, một danh mục (thử bộ lọc), một sản phẩm (thử nút Yêu cầu báo giá), một bài viết, trang Liên hệ, menu trên điện thoại. Chưa thấy thay đổi thì tải lại bằng Ctrl + F5.

## 4. Bật cho khách
Vào **Giao diện**, **HLB Giao diện**, bấm **Bật cho khách**. Website có dùng bộ nhớ đệm thì xóa bộ nhớ đệm sau khi bấm. Muốn quay lại giao diện cũ thì bấm **Tắt** ở cùng chỗ.

## 5. Có lỗi thì làm gì
- **Vào được wp-admin:** Plugin, tìm "HLB Giao diện", bấm **Ngừng kích hoạt**. Website về như cũ.
- **Không vào được wp-admin:** vào trình quản lý file của hosting, đổi tên thư mục `wp-content/plugins/hlb-giao-dien` thành tên khác. WordPress tự tắt plugin.

## Phần nào vẫn quản lý trong wp-admin
Sản phẩm, giá, menu, ảnh nền banner, tin tức, ý kiến khách hàng, đối tác, chân trang: sửa như trước nay. Dòng quang thông và IP dưới tên đèn ở trang chủ lấy từ plugin HLB Lọc sản phẩm, tắt plugin đó thì dòng này không hiện.

## Muốn chỉnh sửa về sau
| Muốn đổi | Sửa file |
|---|---|
| Chữ banner, đèn nổi bật, cam kết, 4 dự án, số gọi, Zalo, link báo giá | `cai-dat.php` |
| Màu, độ bóng, bóng đổ, cỡ chữ | `giao-dien.css` |
| Thêm bớt khối ở trang chủ | `hlb-giao-dien.php` |

Cách an toàn: sửa file trong thư mục `plugin/hlb-giao-dien`, nén thư mục đó thành zip rồi tải lên lại ở mục Plugin, chọn thay bản cũ. Hạn chế sửa trực tiếp file `.php` trong wp-admin, vì thiếu một dấu phẩy cũng có thể làm website lỗi.

Đổi theme khác thì giao diện này không còn khớp, nên tắt plugin trước khi đổi theme.
