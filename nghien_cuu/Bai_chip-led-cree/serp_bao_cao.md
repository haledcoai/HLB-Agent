**Bước 1: Nghiên cứu SERP** (16/12/2026, làm lại lần 2; từ khóa chính "chip led cree"; viết lại bài cũ ID 1785, đăng bằng `--update 1785`; Google Việt Nam qua SerpApi, 1 truy vấn, trang 1 có 7 kết quả organic)

**Lưu ý trước khi duyệt:** (1) Lệnh `serp --luu` chạy thẳng, không lỗi. (2) Trang kingled.vn tải về chỉ được 16 từ; `04-kingled.vn.txt` là bản tóm tắt qua WebFetch, ghi rõ trong file. (3) Bài ID 1785 không nằm trong 7 kết quả đầu. Website còn 3 bài chip Cree rời (1w ID 6910, 3w ID 6744, 10w ID 7107) và bài chip của các hãng khác: bài mới tách phạm vi khỏi các bài này.

## 1. Search intent

Người tìm chủ yếu muốn biết chip LED Cree là gì, của nước nào, có những dòng nào, tốt ở đâu; một phần muốn mua chip rời (Shopee, Edisun, Led Nam Khang, Hiếu Convoy bán chip 1-5W, COB, kèm đế tản nhiệt). Ý "tìm hiểu" và "đánh giá dòng chip" mạnh hơn ý mua hàng ở các bài thông tin. Người làm đèn công nghiệp (nhà thầu, đại lý, xưởng lắp ráp) cần thêm biết dòng nào hợp đèn công suất lớn, hồ sơ chip cần xin ra sao; các bài top không trả lời ý này.

## 2. Định dạng nội dung

3/7 kết quả là bài blog (datsolar.com, kingled.vn, nclighting.vn), 4/7 là trang sản phẩm hoặc danh mục cửa hàng chip rời (Shopee, edisun.vn, lednamkhang.com, hieuconvoy.com). Hướng hợp lý: bài blog kiến thức kết hợp hướng dẫn chọn, giới hạn trong đèn nhà xưởng. Chip rời cho đèn pin, đèn xe nằm ngoài phạm vi website, không làm trang bán. `danh_muc.py tim "chip led cree"` không có danh mục khớp nên không chuyển sang Agent Danh mục.

Ba bài blog top:
- datsolar.com (2.191 từ, góc đèn năng lượng mặt trời; giới thiệu nền SiC, XLamp, J Series; nêu ANSI, CRI; không có bảng model).
- nclighting.vn (1.326 từ, nội dung chung: hiệu suất, tản nhiệt, tuổi thọ, ứng dụng công nghiệp; không nêu mã chip nào).
- kingled.vn (liệt kê XHP70, XML, XML2, XHP50, XHP35, XP-L HI kèm bảng lm/W cũ, tuổi thọ 50.000 giờ; không nói cách phân biệt chip thật).
Điểm yếu chung: không có thông số theo tài liệu hãng hiện hành (bài kingled dùng số thế hệ cũ), không nói chip Cree nằm ở đâu trong bộ đèn nhà xưởng, không nói lm/W của chip khác lm/W của đèn, không có cách kiểm chip thật, không nhắc chủ sở hữu hiện nay của Cree LED.

## 3. Gộp hay tách

- Gộp trong bài: "chip led cree là gì", "chip LED Cree của nước nào" (tìm kiếm liên quan), "chip led cree xhp70", "chip cree xhp50", "đèn led nhà xưởng chip cree".
- Tách bài riêng (đã có bài trên website): chip Cree 1W (ID 6910), 3W (ID 6744), 10W (ID 7107); chip LED 50W, 100W, 150W, 200W (ID 4346, 4357, 4374, 4369).
- Bỏ: "Đèn LED XHP70 L7/L9" (đèn pin, ngoài phạm vi); chip 12V cho hồ bơi.

## 4. Kiểm tra trùng chủ đề trên website

Bài cũ cùng từ khóa: ID 1785, https://denlednhaxuongcaocap.com/tu-van/7-chip-led-cree/ (tiêu đề "Đánh giá chất lượng 9 loại chip LED Cree XHP50, XHP70, XHP90, XML T6, CXB3590, XML2, SS T40 1w 3w 5w 10w"). Hướng chọn: cập nhật bài cũ (`--update 1785`), đổi từ bài liệt kê chip chung sang bài tập trung đèn nhà xưởng. Bài gần chủ đề: chip-led-la-gi (ID 1900), cau-tao-cua-chip-led (ID 7102), chip-led-cree-1w/3w/10w, danh-gia-chip-led-bridgelux (ID 1999), chip-led-epistar-chinh-hang (ID 1951), chip-led-samsung (ID 1840), chip-led-luxeon-chinh-hang (ID 2063), chip-led-philips-chinh-hang (ID 2015), chip-led-osram-chinh-hang (ID 2076). Không có trang danh mục hay sản phẩm trùng từ khóa.

## 5. Kiểm tra phạm vi

Chip Cree là linh kiện chiếu sáng, bài thuộc phạm vi khi nói về đèn nhà xưởng, nhà kho, nhà máy. Bài cũ lệch nhiều sang đèn pin, đèn xe, đèn trang trí, đèn hồ bơi, sân golf: các phần này bỏ.

## Bảng chia ý bài cũ (ID 1785)

| Nhóm | Ý trong bài cũ | Xử lý |
|---|---|---|
| Giữ | Cree là hãng Mỹ, chip nền SiC, XLamp là dòng chính | Giữ, viết lại có nguồn trang Cree LED (H2 1) |
| Giữ | Các dòng XHP70, XHP50, XHP35 dùng cho đèn nhà xưởng, đèn đường | Giữ, thay bằng thế hệ hiện hành (XHP70.2, XHP50.2, XHP35.2); thêm J Series và COB (H2 2) |
| Giữ | Dòng XML2, XP-G | Giữ ngắn, đổi sang XM-L2, XM-L3, XP-G3 theo trang hãng (H2 2) |
| Giữ | So sánh Cree với Nichia, Luxeon, Bridgelux, Epistar | Giữ, bỏ "giá cao, giá rẻ" chung chung, thêm Samsung (H2 3) |
| Giữ | Bốn cách mua chip (nhập hãng, trung gian, công ty đèn, sàn thương mại) | Giữ rút gọn, đổi góc xưởng lắp ráp và nhà thầu (H2 7) |
| Giữ | Chip Cree chọn theo yêu cầu dự án (trang BUFO4-50 có danh sách hãng chip) | Giữ ở CTA, kèm câu hỏi 1 mục 6 |
| Bỏ vì sai hoặc lỗi thời | Thông số XHP70 "32W, 4022 lm, 150 lm/W", XHP50 "19W, 2546 lm, 149 lm/W", XML "158 lm/W", XML2 "170 lm/W" | Số thế hệ cũ; viết lại từ tài liệu Cree LED hiện hành (CLD-DS170 rev 8A, CLD-DS150 rev 7B, CLD-DS199 rev 14) |
| Bỏ vì sai hoặc lỗi thời | Bảng "Điện áp 2.7A, Dòng điện 3V" của XML T6 (đảo đơn vị) | Sai đơn vị, bỏ |
| Bỏ vì sai hoặc lỗi thời | Mọi khoảng giá chip lẻ (23.255 - 823.220 đồng, 250.000 - 530.000 đồng...) | Giá 2019, không kiểm chứng được; bài mới không nêu giá chip rời |
| Bỏ vì sai hoặc lỗi thời | "Hiệu suất phát quang cao tới 190 lm/W" trong bảng so sánh | Là lm/W của chip ở điều kiện bin, không phải của đèn; viết lại bằng ví dụ tính (H2 4) |
| Bỏ vì sai hoặc lỗi thời | "Chip LED Cree 100w", "50w", "12V", "chip 1w ... 10w bán chạy nhất" | Không phải chip đơn tiêu chuẩn; đã có bài riêng 1w, 3w, 10w |
| Bỏ vì sai hoặc lỗi thời | "TOP 9 phổ biến tốt nhất", "siêu sáng", "hoàn hảo", "giá tốt nhất", "uy tín hàng đầu" | Khẳng định tuyệt đối |
| Bỏ vì sai hoặc lỗi thời | "Công ty DenLEDnhaxuongcaocap.com sản xuất, phân phối chip LED chính hãng Cree"; "bảo hành 2 năm"; "chiết khấu 45% đơn dự án" | HLB phân phối đèn, không bán chip rời; chính sách chỉ lấy ở Knowledge mục 1.1 |
| Bỏ vì ngoài phạm vi | Chip XML T6 cho đèn pin, đèn ô tô, xe máy; phần ứng dụng đèn pin, xe đạp, pha ô tô, hồ bơi, trang trí, sân golf | Ngoài chiếu sáng nhà xưởng |
| Bỏ vì ngoài phạm vi | Link "TOP 4 chip LED Cree 3w", "bộ nguồn 24V 350W Meanwell" | Không liên quan nhà xưởng |

## Nguồn đã mở lần này

- Trang Cree LED (cree-led.com) nhóm XHP, XM, XP/XT, COB, J Series 5050 và 7070: tình trạng sản phẩm (Active, New), lm tối đa, công suất tối đa, lm/W tại điều kiện bin, danh sách tài liệu (có "IES LM-80 Testing Results" cho XLamp và J Series). Chân trang ghi "a Penguin Solutions brand".
- Datasheet đọc trực tiếp: XHP70.2 CLD-DS170 rev 8A, XHP50.2 CLD-DS150 rev 7B, XHP35.2 CLD-DS199 rev 14 (tải ở downloads.cree-led.com/files/ds/x/). Datasheet XM-L2 và XP-G3 theo URL này trả lỗi nên chỉ dùng bảng tổng hợp trên trang hãng.
- Tin sở hữu: thông cáo Penguin Solutions ngày 04/11/2026 (ir.penguinsolutions.com) mở được nguyên văn: bán Cree LED cho Transom Capital Group, tiền mặt toàn bộ, dự kiến đóng quý I/2027, Cree LED thành doanh nghiệp LED độc lập dưới Transom; compoundsemiconductor.net và semiconductor-today.com đăng lại. Việc mua Cree LED tháng 03/2021: báo cáo thường niên của Penguin Solutions ghi "after the acquisition of Cree LED in March 2021"; tên người mua trong năm 2021 (SMART Global Holdings) chưa mở được nguồn gốc (Business Wire, newelectronics, inside.lighting trả 403), nhưng trang IR của Penguin ghi "SGH Becomes Penguin Solutions" và chân trang Cree LED ghi "Cree LED and Smart Global Holdings"; khi viết chỉ nêu chủ hiện nay (Penguin Solutions, trước đó là SGH).
