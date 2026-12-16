# Trạng thái Điều phối HLB

Mỗi lượt đọc file này sau `DIEU_PHOI.md`. Lượt nào đổi trạng thái lớn (bài mới ĐẠT, người dùng chốt quyết định mới) thì sửa file này và commit. Lịch sử và lưu trữ (từ khóa cũ, lịch cũ, thay đổi bảng): `dieu_phoi/luu_tru.md`; việc chờ người dùng: `0_TONG_HOP_DU_AN_AI_AGENT_HLB.md` mục 9.

## Môi trường và lịch

- Lịch đang dùng (01/12/2026, tạo bằng `create_trigger` để bảng gọi được): `trig_019cLWFmhUbwU8uuqKvz7Emw` "Điều phối HLB (bảng gọi)", model sonnet, environment "HLB-Agent" (có `WP_USER`, `WP_APP_PASSWORD`, mạng tới website), **không cron**: chỉ chạy khi bảng gọi (`cau_hinh/chung.trigger_id`). Không có lượt định kỳ nào: việc dở chỉ được làm khi người dùng thao tác trên bảng hoặc bấm "Gọi lại Agent". Prompt: `dieu_phoi/prompt_lich_phien_rieng.md`. Từ 04/12/2026 lịch gắn sẵn repo nguồn (không còn `add_repo` chờ cho phép) và Agent chỉ dựa vào `trang_thai`, không dựa vào `tien_do` cũ.
- Nơi chạy (từ 09/12/2026): mặc định Máy: ứng dụng Bảng điều phối tự gọi `tools/chay_ngam.py` khi có việc (từ 15/12/2026), hoặc người dùng giao việc trong Claude Code; không có lịch trên máy. Lịch cloud chỉ dùng khi bảng gạt sang Cloud.
- Bảng đang dùng: https://claude.ai/artifact/57apPM1U3HKFqe2PVvFsXM (từ 26/11/2026). Bảng cũ `3wRDGsubs7s2Kb75vpypmG` ở tổ chức Claude khác, không dùng. Sửa `dieu_phoi/bang-dieu-phoi.html` thì phải đăng lại bảng.

## Trạng thái từ khóa

- Trạng thái thật của từng từ khóa đọc trên bảng, không ghi lại ở đây.
- Người dùng nạp lại hoặc bấm Tiếp tục một từ khóa cũ: tra bảng lưu trữ ở `dieu_phoi/luu_tru.md` mục 9.2 để biết `draft_id`, bài trùng slug trên website và câu hỏi còn mở.
