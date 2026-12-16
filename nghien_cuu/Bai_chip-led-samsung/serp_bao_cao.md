**Bước 1: Nghiên cứu SERP** (16/12/2026, Google Việt Nam qua SerpApi; viết lại bài cũ ID 1840, đăng bằng `--update 1840`)

**Lưu ý trước khi duyệt:** (1) SerpApi trả 8 kết quả organic cho "chip led samsung" (không có khối "Mọi người cũng hỏi"); tìm kiếm liên quan chỉ có "LED SamSung 12V", "Led dây Samsung" (đều là LED dây, ngoài phạm vi). `nghien_cuu.py serp` lỗi "Extra data" khi đọc JSON, đã chạy lại bằng cùng hàm của script với phần tải JSON đọc thẳng; kết quả và file `serp/` giống như lệnh gốc. (2) Bài 1840 của website không nằm trong 8 kết quả này. (3) Người dùng ghi link `/tu-van/chip-led-samsung-va-4-bi-an/`: link này chuyển hướng (HTTP 200 sau chuyển) về `/tu-van/chip-led-samsung/`, tức cùng bài ID 1840; tra REST theo slug cũ không ra vì slug đã đổi. Chỉ có một bài trên website cho từ khóa này, không có bài trùng thứ hai. (4) Website Samsung LED (`led.samsung.com`) hiện chuyển hướng 301 về `semiconductor.samsung.com` (16/12/2026); khi viết phải tra datasheet bằng tên mã chip, ghi nguồn ở phần C.

## 1. Search intent

Người tìm muốn biết chip LED Samsung là gì, có tốt không, gồm những dòng nào (2835, 3030, 3535, COB) và đèn nào đang dùng chip này. Phần lớn là tìm hiểu, đánh giá chất lượng trước khi mua đèn; một phần nhỏ là mua chip, module rời (trang Zalaa, Shopee, Edisun). Hướng "đèn dùng chip Samsung có thật không" cũng xuất hiện ở bài top 1.

## 2. Định dạng nội dung

8 kết quả: 2 bài blog (hoangphatlighting.vn "Chip led Samsung có tốt không", trudendien.com "Chip LED Samsung có bền không"), 1 trang hãng (Rạng Đông: "sản phẩm LED Rạng Đông sử dụng chip LED Samsung"), 3 trang sản phẩm hoặc cửa hàng (Zalaa, Shopee, Edisun), 1 YouTube, 1 nhóm Facebook. Blog chiếm vị trí 1 và 7, không phải toàn SERP là trang bán hàng, nên viết blog hợp lệ. `python tools/danh_muc.py tim "chip led samsung"` KHÔNG KHỚP (16/12/2026), không có danh mục để chuyển sang. Định dạng đề xuất: bài kiến thức kết hợp hướng dẫn chọn, khung theo nhà xưởng.

## 3. Gộp hay tách

Từ khóa phụ đề xuất giữ trong bài (cùng SERP, cùng intent): "chip led samsung có tốt không", "chip led samsung 2835", "chip led samsung 3030", "đèn led nhà xưởng chip samsung". Tách bài riêng, không làm trong bài này: "led dây samsung" và "led samsung 12v" (LED dây, ngoài phạm vi nhà xưởng); "chip led samsung giá" (SERP là trang bán chip rời, intent mua linh kiện, không hợp website HLB). Các bài chip Epistar, Cree, Bridgelux đang làm riêng, bài này chỉ nêu so sánh công bằng trong một mục ngắn.

## 4. Kiểm tra trùng chủ đề trên website

Đã có bài ID 1840 "Chip LED Samsung có tốt không? 13 chip giá rẻ nhất" (https://denlednhaxuongcaocap.com/tu-van/chip-led-samsung/, công khai, sửa lần cuối 12/03/2026). Link người dùng đưa dẫn tới đúng bài này. Đề xuất: **cập nhật bài cũ thay vì viết mới** (`--update 1840`), đổi góc sang chip Samsung trong đèn nhà xưởng. Các bài chip khác có thể link (không trùng chủ đề): ID 1900 "Chip LED là gì", ID 7102 "9 bộ phận cấu tạo của chip LED", ID 1711 "Led SMD là gì", ID 2114 "LED Driver là gì".

## 5. Kiểm tra phạm vi

Chip LED là linh kiện, thuộc nhóm "kiến thức LED cơ bản" (Knowledge mục 4: chủ đề phụ, viết được nếu gắn với nhà xưởng). Bài cũ lệch sang chiếu sáng gia đình, ô tô, y học, màn hình, LED thanh trang trí và bán chip lẻ. Bài viết lại phải đặt chip Samsung trong bối cảnh đèn nhà xưởng (đèn highbay, lowbay), không bán chip rời, không so giá chip lẻ.

## Bảng ý bài cũ (ID 1840): Giữ, Bỏ

| Nhóm | Ý trong bài cũ | Xử lý |
|---|---|---|
| Giữ | Chip Samsung là linh kiện làm đèn, các gói SMD 2835, 3030, 3535, COB dòng C, D | Đưa vào bảng so sánh và mục các dòng chip; thông số kiểm lại bằng datasheet Samsung |
| Giữ | Ưu điểm: hiệu suất lm/W cao, CRI, tuổi thọ, nhiều dòng | Viết lại có số, kèm điều kiện đo (dòng điện, nhiệt độ) |
| Giữ | Ứng dụng công nghiệp: đèn nhà xưởng, đèn pha | Giữ phần nhà xưởng làm trục bài |
| Giữ | Gợi ý chọn theo mục đích sử dụng và ngân sách | Thành mục "Chọn A khi..., chọn B khi..." |
| Bỏ vì sai hoặc lỗi thời | Tiêu đề "13 chip giá rẻ nhất" (từ tuyệt đối, bán chip lẻ); khẳng định "một trong số ít hãng chip tốt nhất thế giới" | Bỏ, theo quy tắc cấm tuyệt đối |
| Bỏ vì sai hoặc lỗi thời | Giá chip lẻ từng dòng (790-1.599 đ, 1.500-2.150 đ, 9,58-9,8 triệu/combo 4000 LED...), không ghi ngày, không nguồn | Bỏ toàn bộ bảng giá chip |
| Bỏ vì sai hoặc lỗi thời | LM301H xếp như chip chiếu sáng thường; nhiệt độ hoạt động "25 độ C"; tuổi thọ 20.000 giờ (LED thanh 5054), 80.000-100.000 giờ (module 50W) không nguồn | Bỏ, chỉ dùng số trong datasheet Samsung |
| Bỏ vì sai hoặc lỗi thời | Dòng Seri R, Seri T, 13 "chip 50W Samsung" (module ghi "Samsung LED inside", không rõ chip) | Bỏ; module 50W dùng làm ví dụ nhãn nghi ngờ ở mục kiểm tra |
| Bỏ vì sai hoặc lỗi thời | "Chip Samsung có tuổi thọ 50.000 giờ" không kèm L70, điều kiện | Viết lại theo datasheet (LM-80, nếu tra được) hoặc bỏ |
| Bỏ vì ngoài phạm vi | LED thanh Samsung 5054, chip 5630, 5050 cho đèn trang trí, LED module quảng cáo | Bỏ |
| Bỏ vì ngoài phạm vi | Ứng dụng gia đình, đô thị, trang trí, ô tô, y học, màn hình | Bỏ, chỉ giữ công nghiệp |
| Bỏ vì ngoài phạm vi | Mục "Nơi bán chip và đèn LED Samsung uy tín" (nhập từ Hàn Quốc, trung gian, TMĐT) | Bỏ; thay bằng cách kiểm tra đèn dùng chip thật |
| Bỏ vì ngoài phạm vi | Câu "tham khảo đèn lowbay 50w" và "đèn LED nhà xưởng Samsung tại HLB" | Bỏ: HLB không bán đèn mang hãng Samsung; chỉ link danh mục chung |
