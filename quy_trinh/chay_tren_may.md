# Chạy trên máy Windows (người dùng chốt 03/11/2026)

Đọc khi phiên chạy trên máy người dùng (folder `AI Agent denlednhaxuong`) và cần cài đặt git, lấy giờ, đặt biến môi trường. Ba việc đầu lượt, cuối lượt, khóa từ khóa nằm ở `CLAUDE.md` mục Đồng bộ code.

Repo trên máy đặt `git config core.autocrlf false`, để file bài giữ xuống dòng LF như cloud; không thì mã sha256 của phiếu duyệt lệch.

Giờ Việt Nam lấy bằng `TZ=UTC-7 date -Iseconds` (chạy đúng cả Git Bash trên Windows lẫn Linux; `TZ=Asia/Ho_Chi_Minh` trên Git Bash trả về giờ UTC vì thiếu dữ liệu múi giờ).

**Nơi chạy mặc định là máy (người dùng chốt 09/12/2026).** Bảng có công tắc "Nơi chạy Agent" ở đầu trang. Để "Máy của bạn" thì bảng không gọi cloud. Đi vắng, tắt máy thì gạt công tắc sang "Cloud": bảng gọi lịch cloud như trước. Lý do: phiên cloud bị chặn mạng tới phần lớn trang đối thủ khi nghiên cứu SERP và không nạp hook.

**Bảng tự gọi Agent trên máy (người dùng chốt 15/12/2026).** Script không đọc được dữ liệu bảng (nằm trên claude.ai), nên không đặt lịch quét. Thay vào đó Bảng điều phối cài thành ứng dụng Windows (nút "Cài thành ứng dụng" ở đầu bảng, rồi bấm "Cho phép" để bảng được chạy lệnh trên máy; mỗi lần đăng phiên bản bảng mới Windows hỏi lại quyền này). Khi ứng dụng đang mở và ở chế độ Máy, bảng kiểm tra mỗi phút và ngay khi dữ liệu đổi: có việc chờ máy nhận, không có lượt nào đang chạy thì gọi `python tools/chay_ngam.py goi`. Script mở `claude -p "chạy lượt điều phối"` chạy ngầm, tách khỏi ứng dụng (đóng bảng không làm dừng lượt), giữ khóa `.chay_ngam/khoa.json` chống chạy trùng, ghi nhật ký ở `.chay_ngam/nhat_ky/` (giữ 30 lượt). Phiên ngầm không có người bấm Allow: chỉ công cụ trong `CONG_CU` của script được dùng, thiếu lệnh nào thì nhật ký báo bị từ chối, thêm vào danh sách đó. Một lượt xong mà đúng các việc đó vẫn chưa được nhận thì bảng không gọi lại (tránh gọi lặp tốn token), chỉ báo để người dùng xem nhật ký. Thư mục dự án mặc định `~/OneDrive/Desktop/AI Agent denlednhaxuong`; máy khác thì đặt `localStorage` khóa `hlb_thu_muc` của ứng dụng. Người dùng vẫn giao việc được bằng cách gõ "chạy lượt điều phối" trong Claude Code.

Biến môi trường (`WP_USER`, `WP_APP_PASSWORD`, `SERPAPI_KEY`) đặt làm biến môi trường người dùng của Windows (`setx TEN "giá trị"`, mở lại Claude Code sau khi đặt). Các script đọc `os.environ`, không đọc file `.env`.

Ảnh cắt từ video (`tools/anh_video.py`, chốt 30/11/2026) cần `python -m pip install -U yt-dlp imageio-ffmpeg` (imageio-ffmpeg kèm sẵn ffmpeg). Cập nhật yt-dlp khi YouTube đổi cách chặn. YouTube có thể đòi đăng nhập xác nhận không phải bot hoặc trả HTTP 429 (thường gặp trên cloud): tool báo lỗi để agent chuyển sang nền tảng khác; agent không dùng cookie hay tài khoản của người dùng.
