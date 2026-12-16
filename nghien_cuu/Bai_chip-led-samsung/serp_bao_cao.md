**Bước 1: Nghiên cứu SERP** (16/12/2026, làm lại lần 2; Google Việt Nam qua SerpApi, lệnh `nghien_cuu.py serp ... --luu` chạy thẳng không lỗi; viết lại bài cũ ID 1840, đăng bằng `--update 1840`)

**Lưu ý trước khi duyệt:** (1) SERP có 8 kết quả organic, không có khối "Mọi người cũng hỏi"; tìm kiếm liên quan chỉ có "LED SamSung 12V", "Led dây Samsung" (LED dây, ngoài phạm vi). (2) Bài 1840 không nằm trong 8 kết quả. Link người dùng đưa (`/tu-van/chip-led-samsung-va-4-bi-an/`) chuyển hướng về `/tu-van/chip-led-samsung/`, cùng bài ID 1840. (3) **Phát hiện mới so với lần 1:** Samsung Electronics đã gửi thông báo ngừng toàn bộ dòng LED chiếu sáng (EOL, mã LIGT-EOL 2024-002, ngày 31/12/2024): đặt hàng cuối 30/06/2025, giao hàng cuối 31/12/2025. Gồm LM301B, LM281B+, LH351D, COB dòng C, D (liệt kê ở Appendix A của thông báo). Cả 4 bài top đều không nhắc, bài cũ 1840 cũng không. Đây là góc cần đưa vào bài, nên outline lần 2 đổi hướng so với lần 1. (4) Trang `led.samsung.com` và `download.led.samsung.com` hiện chuyển 301 về `semiconductor.samsung.com`, không mở được datasheet; số liệu chip đã đối chiếu từ bản lưu của chính các trang Samsung (web.archive.org, 2025), ghi nguồn ở phần C khi viết.

## 1. Search intent

Người tìm muốn biết chip LED Samsung có tốt không, gồm những dòng nào (2835, 3030, 3535, COB) và đèn nào dùng chip này. Phần lớn là tìm hiểu, đánh giá chất lượng trước khi mua đèn; một phần nhỏ là mua chip, module rời (Zalaa, Shopee, Edisun). Bài top 1 còn trả lời "đèn dùng chip Samsung có thật không".

## 2. Định dạng nội dung

8 kết quả: 2 bài blog (hoangphatlighting.vn "Chip led Samsung có tốt không", trudendien.com "Chip LED Samsung có bền không"), 1 trang hãng (Rạng Đông: danh sách dòng đèn dùng chip Samsung, không nêu mã chip), 3 trang sản phẩm hoặc cửa hàng (Zalaa, Shopee, Edisun), 1 YouTube, 1 nhóm Facebook. Blog đứng vị trí 1 và 7 nên viết blog hợp lệ. `danh_muc.py tim "chip led samsung"` không khớp danh mục nào. Định dạng đề xuất: bài kiến thức kết hợp hướng dẫn chọn và kiểm chứng, đặt trong bối cảnh đèn nhà xưởng.

Điểm yếu của bài top: bài 1 (Hoàng Phát) chỉ có bảng so sánh định tính (không số, không mã chip), gọi Samsung "nhóm tốt nhất thế giới"; bài 7 (trudendien) liệt kê gói chip, nêu "50.000 giờ" không điều kiện, gộp LED dây, đèn trang trí. Không bài nào có số theo điều kiện đo, mã chip, hay nhắc việc Samsung ngừng sản xuất.

## 3. Gộp hay tách

Giữ trong bài (cùng SERP, cùng intent): "chip led samsung có tốt không", "chip led samsung 2835", "chip led samsung 3030", "đèn led nhà xưởng chip samsung". Tách bài riêng: "led dây samsung", "led samsung 12v" (LED dây, ngoài phạm vi); "chip led samsung giá" (SERP là trang bán chip rời, intent mua linh kiện). Các bài chip Epistar, Cree, Bridgelux đã có hoặc đang làm riêng, bài này chỉ nêu so sánh ngắn.

## 4. Kiểm tra trùng chủ đề trên website

Đã có bài ID 1840 "Chip LED Samsung có tốt không? 13 chip giá rẻ nhất" (https://denlednhaxuongcaocap.com/tu-van/chip-led-samsung/, 2.208 từ). Đề xuất: **cập nhật bài cũ** (`--update 1840`), đổi sang chip Samsung trong đèn nhà xưởng. Không có bài, danh mục hay trang sản phẩm thứ hai nhắm cùng từ khóa. Bài liên quan có thể link: ID 1900 "Chip LED là gì", ID 2114 "LED Driver là gì", ID 2229 "Đèn LED highbay là gì", ID 7102 cấu tạo chip, ID 1711 LED SMD, ID 1951 Epistar, ID 1999 Bridgelux, ID 1785 Cree.

## 5. Kiểm tra phạm vi

Chip LED là linh kiện, thuộc nhóm kiến thức LED cơ bản, viết được nếu gắn với nhà xưởng. Bài cũ lệch sang chiếu sáng gia đình, ô tô, y học, màn hình, LED thanh và bán chip lẻ; bài mới chỉ giữ chip dùng trong đèn highbay, lowbay, đèn pha nhà xưởng. Không bán chip rời, không so giá chip lẻ.

## Bảng ý bài cũ (ID 1840): Giữ, Bỏ

| Nhóm | Ý trong bài cũ | Xử lý |
|---|---|---|
| Giữ | Chip Samsung là linh kiện làm đèn; gói SMD 2835, 3030, 3535, COB dòng C, D | Mục "Bảng so sánh nhanh" và mục các dòng chip; số liệu đối chiếu trang Samsung |
| Giữ | Ưu điểm: lm/W, CRI, tuổi thọ, nhiều dòng | Viết lại có số và điều kiện đo (dòng điện, nhiệt độ mối nối) |
| Giữ | Ứng dụng công nghiệp: đèn nhà xưởng, đèn pha | Trục của bài |
| Giữ | Gợi ý chọn theo mục đích sử dụng, ngân sách | Mục "Chọn A khi..., chọn B khi..." |
| Bỏ vì sai hoặc lỗi thời | Tiêu đề "13 chip giá rẻ nhất"; câu "một trong số ít hãng chip tốt nhất thế giới" | Bỏ (từ tuyệt đối, bán chip lẻ) |
| Bỏ vì sai hoặc lỗi thời | Toàn bộ giá chip lẻ (790-1.599 đ, 1.500-2.150 đ, 9,58-9,8 triệu/combo 4000 LED...), không ngày, không nguồn | Bỏ |
| Bỏ vì sai hoặc lỗi thời | LM301H xếp như chip chiếu sáng thường, "nhiệt độ hoạt động 25 độ C"; tuổi thọ 20.000 giờ, 50.000 giờ, 80.000-100.000 giờ không điều kiện | Bỏ; chỉ dùng số trong trang Samsung |
| Bỏ vì sai hoặc lỗi thời | Bảng LM281B+ "165 lm/W" không ghi dòng điện (thực tế đo ở 150 mA), CRI "80-90", các chỉ số COB dòng D ở điều kiện khác | Viết lại theo điều kiện đo của Samsung |
| Bỏ vì sai hoặc lỗi thời | Seri R, Seri T, "chip 50W Samsung" (module ghi "Samsung LED inside", không rõ chip) | Bỏ; module 50W làm ví dụ nhãn in chưa đủ làm bằng chứng |
| Bỏ vì sai hoặc lỗi thời | Không nhắc Samsung đã thông báo ngừng sản xuất dòng chiếu sáng | Thêm mới (thông báo 31/12/2024) |
| Bỏ vì ngoài phạm vi | LED thanh 5054, chip 5630, 5050 trang trí, LED module quảng cáo | Bỏ |
| Bỏ vì ngoài phạm vi | Ứng dụng gia đình, đô thị, trang trí, ô tô, y học, màn hình | Bỏ, chỉ giữ công nghiệp |
| Bỏ vì ngoài phạm vi | Mục "Nơi bán chip và đèn LED Samsung uy tín" (nhập Hàn Quốc, trung gian, TMĐT) | Bỏ; thay bằng cách kiểm tra đèn dùng chip thật |
| Bỏ vì ngoài phạm vi | Câu "đèn lowbay 50w" và "đèn LED nhà xưởng Samsung tại HLB" | Bỏ: HLB không bán đèn mang hãng Samsung |
