**Bước 1: Nghiên cứu SERP** (21/12/2026; từ khóa chính "chip led luxeon"; viết lại bài cũ ID 2063, đăng bằng `--update 2063`; Google Việt Nam qua SerpApi, 1 truy vấn, trang 1 có 8 kết quả organic)

**Lưu ý trước khi duyệt:** (1) Làm lại SERP ngày 21/12/2026, lưu 4 văn bản (haledco.com, enavietnam.vn, banlinhkien.com đầy đủ; thegioiic.com chỉ 4 từ, trang chặn). Datasheet PDF Lumileds và mouser vẫn không mở được; trang sản phẩm lumileds.com mở được qua WebFetch (HL2X, HL4X, 3030 HE Plus: có số lm/W, CRI, mã dòng; không có dòng tối đa, nhiệt độ mối nối). (2) Số DS415 (5050 HE Plus: dòng tối đa 1.200 mA, mối nối 125 độ C, ứng dụng highbay) chỉ lấy từ bản tóm tắt nhà phân phối trong kết quả tìm kiếm, chưa đối chiếu PDF hãng: khi viết phải quét lại, không quét được thì bỏ số đó. (3) Tên dòng "HR30" của outline trước không xuất hiện trên trang sản phẩm Lumileds, đã bỏ khỏi outline. (4) Trang about của Lumileds không nêu chủ sở hữu hay quan hệ với Philips: ý sở hữu chỉ viết khi có nguồn hãng hoặc thông cáo. (5) Bài cũ ID 2063 không nằm trong 8 kết quả đầu.

## 1. Search intent

Người tìm chủ yếu muốn mua chip Luxeon rời (LED 1W, 3W, 5W, đế nhôm) cho linh kiện, đèn pin, đèn thủy sinh, đèn ô tô: 6/8 kết quả là trang bán chip. Phần nhỏ hơn muốn biết Luxeon là chip của hãng nào, gồm những dòng nào, so với Cree, Bridgelux, Epistar ra sao. Người làm đèn công nghiệp (chủ xưởng, nhà thầu, đại lý) hỏi chip Luxeon nằm ở đâu trong bộ đèn nhà xưởng, kiểm thật giả thế nào: không bài top nào trả lời.

## 2. Định dạng nội dung

Trang danh mục hoặc sản phẩm: 6/8 (Shopee, dientumtu.com, dientutuyetnga.com, YouTube giới thiệu LUXEON C 2020, thegioiic.com, banlinhkien.com; hai trang cuối đã mở: trang bán LED 1W, 3W rời). Bài blog: 2/8 (enavietnam.vn so sánh bốn hãng chip, haledco.com liệt kê chip 1W, 3W, 5W, COB, RGB kèm giá). Hướng hợp lý: bài blog kiến thức kết hợp hướng dẫn chọn, giới hạn ở đèn nhà xưởng. Chip rời cho linh kiện điện tử nằm ngoài phạm vi website, không làm trang danh mục. `danh_muc.py tim "chip led luxeon"` và "chip led": KHÔNG KHỚP, website không có danh mục chip nên không chuyển Agent Danh mục.

Hai bài blog top:
- haledco.com (2.765 từ, 28/07/2026): Luxeon thuộc Lumileds, trụ sở San Jose; chia theo chip 1W, 3W, 5W, mid-power, high-power, COB, RGB, thanh LED; kèm giá chip rời (1.700-9.000 đồng/chip 1W). Điểm yếu: thông số chip 1W/3W lẫn nhiều giá trị không nguồn (30-80 lm/W), giá chip rời, không nói dòng nào dùng cho đèn nhà xưởng.
- enavietnam.vn (960 từ, đã đọc toàn văn, đăng 2018): so sánh Nichia, Cree, Luxeon, Bridgelux, Epistar chỉ bằng CRI và nhận xét chung; "Luxeon là dòng sản phẩm của Philips, CRI 80-85" (lỗi thời), không có dòng chip, không số lm/W, không nói nhà xưởng.
Điểm yếu chung: không có dòng chip Luxeon dành cho highbay theo datasheet hiện hành, không giải thích chip khác bộ đèn, không có cách kiểm chip thật, không nhắc chủ sở hữu hiện nay của Lumileds.

## 3. Gộp hay tách

- Gộp trong bài: "chip led luxeon là gì", "chip LED Luxeon của nước nào" (tìm kiếm liên quan), "chip led luxeon 3030", "chip led luxeon 5050", "đèn led nhà xưởng chip luxeon".
- Tách bài riêng hoặc bỏ: chip Luxeon 1W, 3W, 5W rời (intent mua linh kiện, đèn pin); Luxeon RGB, 10000K, đèn thủy sinh; LED flash, LCD, IR, UV, horticulture (ngoài phạm vi nhà xưởng).

## 4. Kiểm tra trùng chủ đề trên website

**TRÙNG BÀI CŨ ID 2063**, https://denlednhaxuongcaocap.com/tu-van/chip-led-luxeon-chinh-hang/, tiêu đề "99+ chip LED Luxeon bán chạy nhất - 3 điểm khác biệt" (REST API 21/12/2026; ô tìm kiếm website cho "luxeon" không trả được tiêu đề qua curl). Đề xuất: viết lại bằng `--update 2063`, giữ URL, đúng ghi chú người dùng. Bài gần chủ đề: 1900 (chip LED là gì), 1999 (Bridgelux), 1951 (Epistar), 1840 (Samsung), 1785 (Cree), 2015 (Philips), 2076 (Osram), 7102 (cấu tạo chip). Không có trang danh mục hoặc sản phẩm tên Luxeon. Trang sản phẩm đèn HLB (ví dụ BUFO4-100) liệt kê hãng chip: Cree, Bridgelux, Samsung, Osram, Philips, Nichia, Epistar; **không có "Luxeon" hay "Lumileds"**.

## 5. Kiểm tra phạm vi

Chip Luxeon dùng trong đèn highbay có trong phạm vi (Lumileds có catalog high bay, low bay). Đa số nội dung bài cũ (chip 1W/3W/5W rời, màn hình LCD, flash, IR, UV, RGB, thủy sinh, hồ cá, đèn hồng ngoại) ngoài phạm vi. Bài viết lại thu hẹp vào dòng chip nhà xưởng.

## Bài cũ ID 2063: ý Giữ và Bỏ (đọc toàn bộ qua REST, 62.788 ký tự HTML)

| Nhóm | Ý trong bài cũ | Xử lý |
|---|---|---|
| Giữ | Chip Luxeon là gì, của Lumileds; chia SMD và COB; ví dụ dòng 3030, 5050, Z ES, V, flip chip dùng cho đèn công nghiệp; bảng so sánh với Cree, Bridgelux, Epistar; hướng mua (hãng, nhà sản xuất đèn, sàn thương mại) | Giữ ý, viết lại bằng số datasheet; thêm Samsung, Nichia vào bảng so sánh; hướng mua rút gọn theo góc nhà thầu |
| Bỏ vì sai hoặc lỗi thời | "Chip thuộc hãng Philips" (Lumileds tách khỏi Philips, hiện thuộc Lumileds); "chuyển hóa điện năng thành quang năng lên tới 95%"; "Hà Lan" làm xuất xứ không nguồn; hiệu suất 350 lm/W flip chip, 300 lm/W dòng N không nguồn; bảng "Luxeon CRI 30-40 Ra", "điện áp 0,5-1V" của LED Flash (không logic); "50.000-100.000 giờ" tuổi thọ chung cho cả hãng; "chip có thể hoạt động tại -20 đến 85 độ" chung; "Luxeon 3030 ... 3020" lẫn tên; tất cả giá chip rời (4.000 đồng, 14.500-52.600 đồng/combo, 163.496-1.354.682 đồng); "chắc chắn sẽ mang đến", "hàng đầu thế giới", "cao cấp" một mình; câu HLB "cung cấp chip Luxeon chính hãng, đầy đủ chứng từ" (không có trong Knowledge) |
| Bỏ vì ngoài phạm vi | Chip LCD, Flash, IR, UV, CSP màu xanh, SunPlus horticulture, RGB, 10000K, đèn thủy sinh; chip 1W, 3W, 5W rời; MultiColor 0,5W và 2,5W; link "Chip LED Osram", "Nguồn Meanwell"; mục "Mua chip ở Amazon, Sendo, Lazada, Tiki, Shopee" |
