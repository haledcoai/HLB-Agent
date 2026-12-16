**Bước 1: Nghiên cứu SERP** (16/12/2026, làm lại lần 2; Google Việt Nam qua SerpApi, từ khóa "chip led bridgelux"; viết lại bài cũ ID 1999, đăng bằng `--update 1999`)

**Lưu ý trước khi duyệt:** (1) Lệnh `nghien_cuu.py serp --luu` chạy thẳng, không lỗi; kết quả giống lần 1 (8 kết quả organic, không có mục "Mọi người cũng hỏi" và "Tìm kiếm liên quan"), từ khóa phụ lấy từ tiêu đề và mục lục bài top. (2) kingled.vn chỉ lưu được 22 từ (trang chặn tải thô), đã đọc bằng WebFetch (bản tóm tắt, không nguyên văn). (3) Đã sửa hai nhận định sai của lần 1, ghi ở mục "Điểm đã sửa so với lần 1" cuối file.

## 1. Search intent

Người tìm muốn biết chip LED Bridgelux là gì, của nước nào, có những dòng nào (SMD 2835, 3030, 5050, COB Vero, Series E) và có đáng tin không. Một phần là người làm đèn, đại lý hoặc chủ xưởng đang cân nhắc đèn ghi "dùng chip Bridgelux". Ý "tìm hiểu, đánh giá hãng chip" mạnh hơn ý mua. Ý mua chip rời có, nhưng nằm ở trang sản phẩm (Shopee, lightingviet, edisun).

## 2. Định dạng nội dung

8 kết quả organic: 4 bài kiến thức (kingled.vn "Top 5 chip LED Bridgelux", cellphones.com.vn/sforum, fptshop.com.vn, tuyetlights.com so sánh COB Philips, Bridgelux, Cree cho spotlight), 3 trang sản phẩm chip rời (Shopee, lightingviet, edisun), 1 trang hãng (bridgelux.com/led-chips). Định dạng hợp lý là bài blog kiến thức dạng giới thiệu hãng, các dòng chip và cách chọn. Không nên làm trang sản phẩm vì HLB phân phối đèn, không bán chip rời (cần người dùng xác nhận, outline mục 6). `python tools/danh_muc.py tim "chip led bridgelux"` KHÔNG KHỚP (16/12/2026), nên không chuyển sang danh mục.

Bốn bài blog top đều là bài của đại lý đèn dân dụng, trang điện thoại hoặc trang đèn trang trí. Ba trong bốn (kingled, cellphones, fptshop) có nhắc "đèn nhà xưởng" làm ứng dụng của chip 5050 và COB Vero, nhưng chỉ một dòng liệt kê, không giải thích chip đi vào bộ đèn nhà xưởng thế nào.

## 3. Gộp hay tách

- Giữ trong bài: "chip led bridgelux của nước nào", "chip led bridgelux 3030", "chip led cob bridgelux", "led bridgelux vero", "top chip led bridgelux" (cùng bài top, cùng intent).
- Tách bài riêng: "giá chip led bridgelux" (intent mua chip rời, SERP là Shopee, lightingviet; HLB không bán chip), "so sánh chip led Philips Bridgelux Cree" (SERP tuyetlights nghiêng đèn spotlight, intent so sánh nhiều hãng; website đã có bài riêng từng hãng chip).

## 4. Kiểm tra trùng chủ đề trên website

**TRÙNG BÀI CŨ ID 1999**, `/tu-van/danh-gia-chip-led-bridgelux/`, tiêu đề "Đánh giá chi tiết về chip led Bridgelux - TOP 6 Chip Bridgelux thịnh hành" (REST API, sửa lần cuối 12/03/2026; ô tìm kiếm website cho "bridgelux" chỉ ra đúng bài này). Đề xuất (người dùng đã chọn): viết lại bằng `--update 1999`, giữ URL. Cùng nhóm chip đã có: 1900 (chip LED là gì), 7102 (cấu tạo chip LED), 1711 (LED SMD), 2015 (Philips), 1951 (Epistar), 2076 (Osram), 2063 (Luxeon), 7107 (Cree 10W). Không có trang danh mục sản phẩm riêng về chip Bridgelux. Khác lần 1: 89 trong 113 trang sản phẩm đèn nhà xưởng (BUFO, B-series, B8 DX, DX-30, một số Philips BNX) có ghi Bridgelux trong danh sách hãng chip, xem mục "Điểm đã sửa".

## 5. Kiểm tra phạm vi

Chip LED là linh kiện của đèn nhà xưởng. Bài thuộc phạm vi khi viết theo hướng "chip Bridgelux trong đèn highbay, đèn pha nhà xưởng": dòng nào dùng được, đọc gì trên thông số đèn, chip chỉ là một phần chất lượng đèn. Bỏ chip cho đèn tuýp, đèn trang trí, đèn rọi tranh, đèn nông nghiệp.

## Bảng ý bài gốc 1999 (đọc nguyên văn qua REST API, 16/12/2026)

| Nhóm | Ý |
|---|---|
| Giữ | (a) Bridgelux là hãng chip LED Mỹ, bán cho nhà làm đèn; (b) phân loại SMD và COB, SMD cho công suất nhỏ, COB cho công suất lớn và độ rọi cao; (c) các dòng chip chính và ý nghĩa với đèn (SMD 2835, 3030, 5050, Vero và Vero SE, Series E, EB), dòng IB và trang trí nhắc ngắn là không hợp nhà xưởng; (d) bảng đánh giá tổng quan (mẫu mã, công suất, hiệu suất, tuổi thọ, CRI, ứng dụng) làm lại bằng số liệu hãng; (e) cách tìm nguồn chip (nhập từ hãng, nhà phân phối, sàn thương mại) đổi thành mục tránh chip gắn mác Bridgelux; (f) ý chia chip theo công suất lớn dùng cho đèn nhà xưởng 50W đến 200W: giữ phần "công suất lớn dùng cho đèn nhà xưởng, đèn pha" nhưng nói theo dòng chip, không theo số W của chip |
| Bỏ vì sai hoặc lỗi thời | "đầu ngành", "hàng đầu thế giới", "đánh giá cao về chất lượng" (câu quảng cáo, Knowledge mục 5); tuổi thọ "tối đa 100.000 giờ"; "IP cao đạt >IP40" (IP là của bộ đèn, không phải chip); "hiệu suất 80-200lm" (sai đơn vị); kích thước SMD 2835 "28x35mm", 3030 "30x30mm", 5050 "50x50mm" (đúng: 2,8 x 3,5 mm; 3,0 x 3,0 mm; 5,0 x 5,0 mm theo datasheet hãng); thông số IB, EB lệch bảng hãng; Vero "hiệu suất 170lm/w" và "65-97 Ra" không khớp bảng hãng hiện tại; bảng giá chip 2019-2023 (không còn nguồn); câu "DenLEDnhaxuongcaocap.com là đơn vị hàng đầu trong ngành sản xuất đèn LED" và "Công ty chuyên cung cấp chip LED chính hãng Bridgelux" (sai: HLB phân phối đèn, không sản xuất, không bán chip rời) |
| Bỏ vì ngoài phạm vi bài | Mục "Which LED chip is the brightest?" bằng tiếng Anh và bảng 3528/5050/5630; chip 0,2-1W cho đèn dân dụng; đèn âm sàn, rọi tranh, tuýp, đèn phòng sạch; dòng IB cho đèn kiến trúc; link Philips, Luxeon cũ; mục "Mua chip ở công ty sản xuất đèn LED uy tín" |

## Bài top đã lưu (`nghien_cuu/Bai_chip-led-bridgelux/serp/`)

| Bài | Ý chính | Ghi chú |
|---|---|---|
| kingled.vn Top 5 chip Bridgelux | Cấu tạo chip, bảng 5 dòng (2835, 3030, 5050, Vero, Series E) CCT, CRI, lm/W, tuổi thọ, ứng dụng; "Kingled x Bridgelux hợp tác nửa thập kỷ" | Bảng ghi 2835 135 lm/W, 3030 137, 5050 170, tuổi thọ 50.000 và 70.000 giờ; không khớp datasheet hãng và tự mâu thuẫn (3030 cao hơn 2835 nhưng viết "thấp hơn"); không dùng số này. Không nhắc LM-80, chip gắn mác. Chỉ lưu bản tóm tắt WebFetch |
| cellphones.com.vn/sforum | Của nước nào (Mỹ), ưu điểm, 5 chip, 5050 và Vero dùng cho đèn nhà xưởng, đèn đường | Bài đại chúng, CRI "75-85" không đúng với V Series, EB Series |
| fptshop.com.vn | Của nước nào, ưu điểm, top 5 chip; "5050 phù hợp đèn nhà xưởng, đèn pha" | Chung chung, ít thông số |
| tuyetlights.com | So sánh COB Philips, Bridgelux, Cree cho spotlight; CRI 90-97+; nhắc chip "gắn mác" | Hướng đèn rọi, không phải nhà xưởng; ý chip gắn mác đáng giữ |
| bridgelux.com/led-chips | Chip trần BXCD (NaturalLight, SmartLight), nút Buy Now | Trang hãng, không phải bài |

**Ý bắt buộc của SERP:** nước xuất xứ, chip là gì, SMD và COB, bảng thông số mỗi dòng, ưu điểm, ứng dụng theo dòng. **Khoảng trống của SERP:** (1) không bài nào giải thích dòng nào của Bridgelux hợp bộ đèn nhà xưởng và dòng nào hãng nhắm đèn thương mại, trang trí; (2) không bài nào nói chip chỉ là một phần chất lượng đèn: số lm/W của chip đo ở 25 °C, bộ đèn thực tế thấp hơn; (3) không bài nào cảnh báo chip gắn mác và cách hỏi nhà cung cấp (mã chip, LM-80, LM-79 cả bộ đèn); (4) thông số các bài top lệch nhau và lệch datasheet.

## Số liệu hãng đã tra (16/12/2026, để dùng ở bước viết)

- Hãng: trang bridgelux.com/company ghi "Since 2002"; địa chỉ Fremont, California (46410 Fremont Boulevard); 100+ triệu die bán mỗi tháng, 1000+ bằng sáng chế đã cấp và cấp phép, vertically integrated. Livermore là trụ sở cũ (2010 đến khoảng 2015). Tháng 7/2015 một nhóm đầu tư do China Electronics Corporation dẫn đầu mua lại (optics.org, semiconductor-today.com, globenewswire.com); không nêu lý do chuyển trụ sở nếu không tra được.
- COB sell sheet Rev. A (01/2026): V Series Gen9 186-199 lm/W (3000K, 80 CRI), Gen8 cùng dải; Vero Gen9 198-200 lm/W, Vero 29 185 lm/W; Vero SE 173-185 lm/W; CRI 80, 90, 95, 97 tùy dòng; SDCM 2, 3, 4; V Series HD 136-142 lm/W (mật độ lumen cao). Ứng dụng hãng nêu có "Industrial & Warehouse", "Roadway & Street Lighting".
- SMD sell sheet Rev. E (04/2026): gói 2835, 3030, 3535, 5050; điều kiện đo Tsp=25 °C, CCT 4000K. Outdoor chỉ CRI 70: 2835 201 lm/W, 3030 161-236 lm/W, 5050 165-230 lm/W (tùy dòng điện); công suất từng chip từ 0,2 W đến 5 W. Ứng dụng nêu có "Industrial & Warehouse".
- EB Series: 138-219 lm/W trong bảng (phần mô tả ghi "up to 200 lm/W typical", lệch bảng nên dùng bảng), bảo hành 5 năm, tuổi thọ trên 50.000 giờ, hướng troffer, pendant, thương mại và dân dụng.

## Điểm đã sửa so với lần 1

1. Lần 1 ghi "không bài nào nối chip với đèn nhà xưởng": sai. Ba bài top nhắc nhà xưởng ở dòng ứng dụng; khoảng trống thật là không bài nào giải thích lựa chọn.
2. Lần 1 ghi "trang hãng không nêu high bay, nên không viết dùng cho highbay": chưa đủ. Sell sheet COB (01/2026) và SMD (04/2026) đều liệt kê "Industrial & Warehouse" trong ứng dụng. Bài được viết "hãng nêu nhóm ứng dụng công nghiệp và kho xưởng", không viết rằng dòng nào "dành cho highbay".
3. Lần 1 ghi "CSV không có model nào ghi Bridgelux": CSV không có cột hãng chip, nhưng 89/113 trang model có Bridgelux trong danh sách hãng chip khách yêu cầu theo dự án; Philips BNX-50 có câu "chip LED COB hãng Bridgelux/Philips". Câu hỏi mục 6 được viết lại cho sát.
4. Bỏ ý "bán mảng chip cho Toshiba 2013" và "trụ sở lệch Livermore, Fremont" khỏi dữ liệu cần dùng: chỉ giữ ý đã có nguồn (Fremont hiện nay, mua lại 2015).
