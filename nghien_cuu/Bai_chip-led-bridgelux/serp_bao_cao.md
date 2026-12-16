**Bước 1: Nghiên cứu SERP** (16/12/2026, Google Việt Nam qua SerpApi, từ khóa "chip led bridgelux"; viết lại bài cũ ID 1999, đăng bằng `--update 1999`)

**Lưu ý trước khi duyệt:** (1) `tools/nghien_cuu.py serp` báo lỗi đọc JSON của SerpApi (hàm `tai()` cắt JSON như trang web), nên đã gọi lại cùng hàm `serp` với đường tải JSON thô; kết quả, phân loại và file lưu giống hệt. (2) SERP chỉ trả 8 kết quả organic, không có mục "Mọi người cũng hỏi" và "Tìm kiếm liên quan". Từ khóa phụ lấy từ tiêu đề và mục lục các bài top. (3) Bài top kingled.vn lưu được 22 từ (trang chặn tải thô), đã đọc lại bằng WebFetch (bản tóm tắt, không nguyên văn).

## 1. Search intent

Người tìm muốn biết chip LED Bridgelux là gì, của nước nào, có những dòng nào (SMD 2835, 3030, 5050, COB Vero, Series E) và có đáng tin không. Một phần là người làm đèn, đại lý hoặc chủ xưởng đang cân nhắc đèn "dùng chip Bridgelux". Ý "tìm hiểu, đánh giá hãng chip" mạnh hơn ý mua. Ý mua chip rời tồn tại nhưng nằm ở trang sản phẩm (Shopee, lightingviet, edisun).

## 2. Định dạng nội dung

8 kết quả organic: 4 bài kiến thức (kingled.vn "Top 5 chip LED Bridgelux", cellphones.com.vn/sforum, fptshop.com.vn, tuyetlights.com so sánh COB Philips, Bridgelux, Cree cho spotlight), 3 trang sản phẩm chip rời (Shopee, lightingviet, edisun), 1 trang hãng (bridgelux.com/led-chips). Định dạng hợp lý là bài blog kiến thức dạng giới thiệu hãng, các dòng chip và cách chọn. Không nên làm trang sản phẩm: HLB phân phối đèn, không bán chip rời (cần người dùng xác nhận, xem mục 6 của outline). `python tools/danh_muc.py tim "chip led bridgelux"` KHÔNG KHỚP (16/12/2026), nên không chuyển sang danh mục.

Bốn bài blog top đều là bài của đại lý đèn dân dụng, trang điện thoại, hoặc trang đèn trang trí; không bài nào đặt chip trong bối cảnh đèn nhà xưởng. Đây là chỗ HLB có góc riêng.

## 3. Gộp hay tách

- Giữ trong bài: "chip led bridgelux của nước nào", "chip led bridgelux 3030", "chip led cob bridgelux", "led bridgelux vero", "top chip led bridgelux" (cùng bài top, cùng intent).
- Tách bài riêng: "giá chip led bridgelux" (intent mua chip rời, SERP là Shopee, lightingviet; HLB không bán chip), "so sánh chip led Philips Bridgelux Cree" (SERP tuyetlights nghiêng đèn spotlight, intent so sánh nhiều hãng; trên website đã có bài riêng từng hãng chip).

## 4. Kiểm tra trùng chủ đề trên website

**TRÙNG BÀI CŨ ID 1999**, `/tu-van/danh-gia-chip-led-bridgelux/`, tiêu đề "Đánh giá chi tiết về chip led Bridgelux - TOP 6 Chip Bridgelux thịnh hành" (REST API, sửa lần cuối 12/03/2026). Ô tìm kiếm website cho "bridgelux" chỉ ra đúng bài này. Đề xuất (người dùng đã chọn): viết lại bằng `--update 1999`, giữ URL. Bài cùng nhóm chip đã có: 1900 (chip LED là gì), 7102 (cấu tạo chip LED), 1711 (LED SMD), 2015 (Philips), 1951 (Epistar), 2076 (Osram), 2063 (Luxeon), 7107 (Cree 10W). Website không có trang danh mục sản phẩm hay sản phẩm nào về chip Bridgelux.

## 5. Kiểm tra phạm vi

Chip LED là linh kiện của đèn nhà xưởng. Bài thuộc phạm vi khi viết theo hướng "chip Bridgelux trong đèn highbay, đèn pha nhà xưởng": dòng nào dùng được, đọc gì trên thông số đèn, chip chỉ là một phần của chất lượng đèn. Bỏ ý chip cho đèn tuýp, đèn trang trí, đèn rọi tranh, đèn nông nghiệp. Chưa có sản phẩm nào trong CSV (113 dòng) ghi hãng chip Bridgelux; chỉ có ghi chú Knowledge mục 1.1 rằng khách có thể chọn hãng chip theo dự án với BUFO, B-series ở model có ghi.

## Bảng ý bài gốc 1999 (đọc nguyên văn qua REST API, 16/12/2026)

| Nhóm | Ý |
|---|---|
| Giữ | (a) Bridgelux là hãng chip LED Mỹ, bán cho nhà làm đèn; (b) phân loại SMD và COB, SMD cho đèn công suất nhỏ, COB cho đèn công suất lớn và độ rọi cao; (c) 5 dòng chip chính, ý nghĩa của từng dòng với đèn (SMD 2835, 3030, 5050, Vero/Vero SE, Series E, EB); các dòng IB, trang trí chỉ nhắc ngắn là không dùng cho nhà xưởng; (d) bảng đánh giá tổng quan (mẫu mã, công suất, hiệu suất, tuổi thọ, CRI, giá, ứng dụng) làm lại bằng số liệu hãng; (e) các cách tìm nguồn chip: nhập từ hãng, qua nhà phân phối, sàn thương mại (đổi thành mục tránh chip gắn mác Bridgelux) |
| Bỏ vì sai hoặc lỗi thời | "đầu ngành", "hàng đầu thế giới", "chất lượng vượt trội" (câu quảng cáo Knowledge mục 5); tuổi thọ "tối đa 100.000 giờ"; "IP cao đạt >IP40" (IP là của bộ đèn, không phải chip); "hiệu suất 80-200lm" không đơn vị đúng; kích thước SMD 2835 "28x35mm" (đúng là 2,8 x 3,5 mm); SMD 3030/5050 "kích thước 30x30mm, 50x50mm" (sai đơn vị, là 3,0 x 3,0 mm và 5,0 x 5,0 mm); thông số dòng IB, EB khác bảng hãng (EB 12.000 lm "điển hình", ">50.000 giờ"); bảng giá chip 2019-2023 (vnđ/combo) không còn nguồn; câu "Công ty chuyên cung cấp chip LED chính hãng Bridgelux" và "DenLEDnhaxuongcaocap.com là đơn vị hàng đầu trong ngành sản xuất đèn LED" (sai: HLB phân phối đèn, không sản xuất, không bán chip rời) |
| Bỏ vì ngoài phạm vi bài | Mục "Which LED chip is the brightest?" bằng tiếng Anh và bảng 3528/5050/5630 (không phải chip Bridgelux, 5630 không còn bán); chip công suất nhỏ 0,2-1W cho đèn dân dụng; ứng dụng đèn âm sàn, đèn rọi tranh, đèn tuýp; dòng IB dùng cho đèn kiến trúc; link tham khảo Philips, Luxeon cũ; mục "Mua chip ở công ty sản xuất đèn LED uy tín" |

## Bài top đã lưu (`nghien_cuu/Bai_chip-led-bridgelux/serp/`)

| Bài | Ý chính | Ghi chú |
|---|---|---|
| kingled.vn Top 5 chip Bridgelux | Cấu tạo chip 4 phần, bảng 5 dòng (2835, 3030, 5050, Vero, Series E) CCT, CRI, lm/W, tuổi thọ, ứng dụng; kingled hợp tác Bridgelux từ 9/2019 | Bảng ghi 2835 135 lm/W, 5050 170 lm/W, tuổi thọ 50.000 và 70.000 giờ: không khớp nhau và không khớp datasheet; không dùng số này, tra datasheet hãng |
| cellphones.com.vn/sforum | Bridgelux là gì, của nước nào (Mỹ), ưu điểm, 5 chip | Bài đại chúng, CRI "75-85" không đúng với V Series, EB Series (70-98) |
| fptshop.com.vn | Của nước nào, ưu điểm, top 5 chip | Chung chung, ít thông số |
| tuyetlights.com | So sánh COB Philips, Bridgelux, Cree cho spotlight; CRI 90-97+, 110-130 lm/W; nhắc chip "gắn mác Bridgelux" | Hướng đèn rọi, không phải nhà xưởng; ý chip gắn mác là ý đáng giữ |
| bridgelux.com/led-chips | Chip trần BXCD (NaturalLight, SmartLight), nút Buy Now | Chỉ trang hãng, không phải bài |

**Ý bắt buộc của SERP:** nước xuất xứ, chip là gì, các dòng SMD và COB, bảng thông số mỗi dòng, ưu điểm. **Khoảng trống của SERP:** (1) không bài nào nối chip với đèn nhà xưởng; (2) không bài nào nói chip chỉ chiếm một phần chất lượng đèn (tản nhiệt, driver, ảnh hưởng bao nhiêu); (3) không bài nào cảnh báo cụ thể về chip gắn mác và cách hỏi nhà cung cấp (LM-80, mã chip, báo cáo LM-79 của cả bộ đèn); (4) thông số các bài top lệch nhau.
