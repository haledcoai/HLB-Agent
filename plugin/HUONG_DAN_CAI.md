# Hướng dẫn cài plugin "HLB Lọc sản phẩm"

File cài: `plugin/hlb-loc-san-pham.zip`. Khách thấy bố cục mới ngay khi bấm Kích hoạt, nên làm vào giờ vắng.

## 1. Sao lưu
Trong trang quản lý hosting, tạo một bản sao lưu gồm cả file và cơ sở dữ liệu. Chưa biết cách thì nhờ nhà cung cấp hosting làm giúp trước khi cài.

## 2. Cài
1. Vào wp-admin, chọn **Plugin**, **Cài mới** (Add New).
2. Bấm **Tải plugin lên** (Upload Plugin), chọn file `hlb-loc-san-pham.zip`, bấm **Cài đặt**.
3. Bấm **Kích hoạt** (Activate).

Không phải nhập thông số, không phải sửa menu hay widget. Giữ nguyên widget "Danh mục sản phẩm" trong sidebar: plugin hiện khối mới vào đúng chỗ đó.

## 3. Xem lại
Mở trang danh mục 100W trên máy tính và điện thoại:
- Sidebar có lưới công suất, hãng, khoảng giá, cấp bảo vệ, góc chiếu.
- Dưới giá mỗi đèn có dòng quang thông và IP.
- Trên điện thoại có hàng công suất, nút Bộ lọc, nút Sắp xếp.

Chưa thấy thay đổi thì xóa bộ nhớ đệm của website (nếu có dùng) và tải lại trang bằng Ctrl + F5.

## 4. Có lỗi thì làm gì
- **Vào được wp-admin:** Plugin, tìm "HLB Lọc sản phẩm", bấm **Ngừng kích hoạt**. Website về như cũ.
- **Không vào được wp-admin:** vào trình quản lý file của hosting, đổi tên thư mục `wp-content/plugins/hlb-loc-san-pham` thành tên khác. WordPress tự tắt plugin.

## Khi đăng sản phẩm mới
Plugin đọc thông số từ các ô đang có trên trang sửa sản phẩm:
- **IP:** ô "Tiêu chuẩn", ví dụ `IP65, CE, RoHS`.
- **Góc chiếu:** dòng "Góc mở" hoặc "Góc chiếu" trong bảng Thông số kỹ thuật.
- **Quang thông:** dòng "Quang thông" trong cùng bảng.

Thiếu dòng nào thì sản phẩm vẫn hiện bình thường, chỉ không xuất hiện khi khách lọc theo tiêu chí đó. Công suất và hãng mới có sản phẩm sẽ tự hiện trong sidebar.

## Muốn chỉnh sửa về sau
| Muốn đổi | Sửa file |
|---|---|
| Mức giá, tên hãng, thứ tự hãng, tiêu đề khối | `cai-dat.php` |
| Màu, cỡ chữ, khoảng cách | `giao-dien.css` |
| Khung lọc, nút Xem thêm trên điện thoại | `dien-thoai.js` |
| Cách đọc thông số, cách lọc | `hlb-loc-san-pham.php` |

Cách an toàn: sửa file trong thư mục `plugin/hlb-loc-san-pham`, nén thư mục đó thành zip rồi tải lên lại ở mục Plugin, chọn thay bản cũ. Hạn chế sửa trực tiếp file `.php` trong wp-admin, vì thiếu một dấu phẩy cũng có thể làm website lỗi.

Plugin không tạo bảng dữ liệu. Nó chỉ lưu tạm danh sách sản phẩm trong 1 giờ cho nhanh, tắt plugin là phần lưu tạm bị xóa.
