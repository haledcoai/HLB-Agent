**Bước 1: Nghiên cứu SERP** (16/12/2026; từ khóa chính "chip led cree"; viết lại bài cũ ID 1785, đăng bằng `--update 1785`; Google Việt Nam qua SerpApi, 1 truy vấn, trang 1 chỉ có 7 kết quả organic)

**Lưu ý trước khi duyệt:** (1) `nghien_cuu.py serp` báo lỗi "Extra data" vì hàm `tai()` xử lý JSON của SerpApi như trang web; đã chạy cùng hàm `serp` có vá riêng cho URL serpapi.com (không sửa file công cụ). Trưởng phòng nên sửa `tools/nghien_cuu.py` (đọc JSON trực tiếp, không qua `trich_van_ban`) để các lượt sau không gặp lại. (2) Trang kingled.vn lưu bằng `luu-serp` chỉ ra 16 từ; WebFetch không trả nguyên văn nên file `04-kingled.vn.txt` là bản tóm tắt, ghi rõ trong file. (3) Chính bài ID 1785 không nằm trong 7 kết quả đầu. Website còn 3 bài chip Cree khác (1w ID 6910, 3w ID 6744, 10w ID 7107) và các bài chip hãng khác: bài mới phải tách phạm vi khỏi các bài này.

## 1. Search intent

Người tìm chủ yếu muốn biết chip LED Cree là gì, có những dòng nào, tốt ở đâu, và một phần muốn mua chip rời (Shopee, Edisun, Led Nam Khang, Hiếu Convoy là trang bán chip 1-5W, COB, kèm đế tản nhiệt). Ý "tìm hiểu" và "đánh giá dòng chip" mạnh hơn ý mua hàng ở các bài thông tin. Người làm đèn công nghiệp (nhà thầu, đại lý, xưởng lắp ráp) tìm thêm dòng nào hợp đèn công suất lớn; ý này các bài top làm sơ sài.

## 2. Định dạng nội dung

3/7 kết quả là bài blog (datsolar.com, kingled.vn, nclighting.vn), 4/7 là trang sản phẩm hoặc danh mục cửa hàng chip rời (Shopee, edisun.vn, lednamkhang.com, hieuconvoy.com). Hướng hợp lý: bài blog kiến thức kết hợp hướng dẫn chọn, giới hạn trong đèn nhà xưởng. Chip rời cho đèn pin, đèn xe nằm ngoài phạm vi website, không nên làm trang bán. `danh_muc.py tim "chip led cree"` KHÔNG KHỚP (website không có danh mục sản phẩm gần từ khóa này) nên không chuyển sang Agent Danh mục.

Chi tiết 3 bài blog top: datsolar.com (2.191 từ, nhìn từ góc đèn năng lượng mặt trời, giới thiệu XLamp, J Series, SiC, nhắc tiêu chuẩn ISO 9001 và trích IEEE không dẫn nguồn rõ), nclighting.vn (1.326 từ, nội dung chung: hiệu suất, ổn định, tản nhiệt, tuổi thọ, ứng dụng công nghiệp, không nêu mã chip), kingled.vn (liệt kê XHP70, XML, XML2, XHP50, XHP35, XP-L HI, nói tuổi thọ 50.000 giờ). Cả ba chung điểm yếu: không có bảng thông số theo model, không nói chip Cree nằm ở đâu trong bộ đèn nhà xưởng, không có cách kiểm chip thật.

## 3. Gộp hay tách

- Gộp trong bài: "chip led cree là gì", "chip LED Cree của nước nào" (tìm kiếm liên quan), "chip led cree xhp70", "chip cree xhp50", "đèn led nhà xưởng chip cree".
- Tách bài riêng (đã có bài trên website, không lặp): chip Cree 1W (ID 6910), 3W (ID 6744), 10W (ID 7107); chip LED 50W, 100W, 150W, 200W (ID 4346, 4357, 4374, 4369).
- Bỏ: "Đèn LED XHP70 L7/L9" (kết quả đèn pin, ngoài phạm vi); chip 12V cho hồ bơi.

## 4. Kiểm tra trùng chủ đề trên website

Bài cũ cùng từ khóa: ID 1785, https://denlednhaxuongcaocap.com/tu-van/7-chip-led-cree/ (tiêu đề "Đánh giá chất lượng 9 loại chip LED Cree XHP50, XHP70, XHP90, XML T6, CXB3590, XML2, SS T40 1w 3w 5w 10w"). Hướng chọn: cập nhật bài cũ (viết lại bằng `--update 1785`), đổi từ bài liệt kê chip chung sang bài tập trung đèn nhà xưởng. Bài gần chủ đề: chip-led-la-gi (ID 1900), cau-tao-cua-chip-led (ID 7102), chip-led-cree-1w/3w/10w, danh-gia-chip-led-bridgelux (ID 1999), chip-led-epistar-chinh-hang (ID 1951), chip-led-samsung (ID 1840), chip-led-luxeon-chinh-hang (ID 2063), chip-led-philips-chinh-hang (ID 2015), chip-led-osram-chinh-hang (ID 2076). Từ khóa này không có trang danh mục hay trang sản phẩm trùng.

## 5. Kiểm tra phạm vi

Chip Cree là linh kiện chiếu sáng, bài chỉ thuộc phạm vi khi nói về đèn nhà xưởng, nhà kho, nhà máy. Bài cũ lệch nhiều sang đèn pin, đèn xe, đèn trang trí, đèn hồ bơi: các phần này bỏ. Bài mới nói chip Cree trong đèn nhà xưởng, nên không lệch phạm vi.

## Bảng chia ý bài cũ (ID 1785)

| Nhóm | Ý trong bài cũ | Xử lý |
|---|---|---|
| Giữ | Cree là hãng Mỹ, chip nền SiC, XLamp là dòng chính | Giữ, viết lại có nguồn hãng (H2 1) |
| Giữ | Các dòng XHP70, XHP50, XHP35, XML2, XP-G dùng cho đèn công nghiệp, đèn đường | Giữ, thay bằng thế hệ hiện tại (XHP70.2, XHP50.2, XHP35.2, XM-L2, XP-G3) và thêm COB, J Series (H2 2) |
| Giữ | So sánh Cree với Nichia, Luxeon, Bridgelux, Epistar | Giữ, viết lại không nêu "giá cao, giá rẻ" chung chung, thêm Samsung (H2 3) |
| Giữ | Bốn cách mua chip (nhập hãng, qua trung gian, từ công ty đèn, sàn thương mại) | Giữ rút gọn, đổi góc nhà thầu và đại lý (H2 7) |
| Giữ | Chip Cree có thể chọn theo yêu cầu dự án (BUFO4-50 ghi danh sách hãng chip) | Giữ ở CTA, kèm câu hỏi 1 mục 6 |
| Bỏ vì sai hoặc lỗi thời | Thông số XHP70 "32W, 4022 lm, 150 lm/W", XHP50 "19W, 2546 lm, 149 lm/W", XML "158 lm/W", XML2 "170 lm/W" | Thông số thế hệ cũ, nhiều dòng đã đổi; viết lại từ tài liệu Cree LED hiện hành |
| Bỏ vì sai hoặc lỗi thời | Bảng "Điện áp 2.7A, Dòng điện 3V" của XML T6 (đảo đơn vị), "Điện áp 3.2-3.7 A" | Sai đơn vị, bỏ |
| Bỏ vì sai hoặc lỗi thời | Tất cả khoảng giá chip lẻ (23.255 - 823.220 đồng, 29.000 - 49.000 đồng/chip...) | Giá thị trường 2019, không kiểm chứng được; bài mới không nêu giá chip rời |
| Bỏ vì sai hoặc lỗi thời | "Hiệu suất phát quang cao tới 190lm/w" của Cree trong bảng so sánh | Đo ở điều kiện bin của chip, không phải đèn; viết lại bằng ví dụ tính |
| Bỏ vì sai hoặc lỗi thời | "Chip LED Cree 100w", "50w", "12V", "chip 1w ... 10w bán chạy nhất" | Không phải loại chip đơn tiêu chuẩn của Cree; đã có bài riêng 1w, 3w, 10w |
| Bỏ vì sai hoặc lỗi thời | "TOP 9 phổ biến tốt nhất", "siêu sáng", "hoàn hảo", "địa chỉ bán đèn Cree chính hãng, giá tốt nhất", "uy tín hàng đầu" | Khẳng định tuyệt đối, không kiểm chứng |
| Bỏ vì sai hoặc lỗi thời | "Công ty DenLEDnhaxuongcaocap.com sản xuất, phân phối chip LED chính hãng Cree"; "bảo hành 2 năm", "chiết khấu 45% cho đơn hàng dự án" | HLB phân phối đèn, không bán chip rời; bảo hành, chiết khấu chỉ lấy từ file Knowledge mục 1.1 |
| Bỏ vì ngoài phạm vi | Chip XML T6 thay cho đèn pin, đèn trợ sáng ô tô, xe máy; chip đèn pin "5 chip một tấm" | Ngoài chiếu sáng nhà xưởng |
| Bỏ vì ngoài phạm vi | Phần ứng dụng đèn pin, đèn xe đạp, đèn pha ô tô, đèn hồ bơi, đèn trang trí, sân golf | Ngoài phạm vi |
| Bỏ vì ngoài phạm vi | Link tới "TOP 4 chip LED Cree 3w", "bộ nguồn 24V 350W Meanwell" | Không liên quan nhà xưởng |

**Khó khăn nguồn:** Cree LED (cree-led.com) có trang danh sách dòng XLamp nhưng trang model riêng (xhp70-2, xhp50-2) 404 khi mở trực tiếp; thông số model lấy từ datasheet CLD-DS170 (XHP70.2), CLD-DS150 (XHP50.2) qua Mouser và kho tài liệu. Tin Cree LED sắp đổi chủ (Penguin Solutions bán cho Transom Capital, công bố 04/11/2026, dự kiến đóng 1Q 2027) mới tìm được qua kết quả tìm kiếm, chưa mở được bài gốc (inside.lighting trả 403); khi viết phải đọc được nguồn gốc rồi mới đưa, không đọc được thì bỏ.
