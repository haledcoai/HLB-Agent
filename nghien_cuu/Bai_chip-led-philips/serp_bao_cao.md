**Bước 1: Nghiên cứu SERP** (21/12/2026; từ khóa chính "chip led philips"; viết lại bài cũ ID 2015, đăng bằng `--update 2015`; Google Việt Nam qua SerpApi, 1 truy vấn, trang 1 có 8 kết quả organic)

**Lưu ý trước khi duyệt:** (1) `serp --luu` chạy được; lưu 3 văn bản (haledco.com, zalaa.vn, thanhdatled.com); philipsmall.com.vn và kitawa.vn bị proxy chặn (403), WebFetch cũng không mở được. (2) Bài ID 2015 không nằm trong 8 kết quả đầu. (3) Môi trường này không mở được signify.com, lumileds.com, wikipedia.org (không phân giải tên miền): datasheet Fortimo SLM và Lumileds chưa đọc trực tiếp, mới biết qua kết quả tìm kiếm. Người dùng cần cho phép các host này (hoặc đưa datasheet) trước khi viết bảng thông số; không có thì bảng bỏ các số chưa mở được.

## 1. Search intent

Người tìm phần lớn muốn mua chip Philips rời (50W, 3030, COB) hoặc đèn dùng "chip Philips" để thay thế, kèm giá; một phần muốn biết chip Philips là chip gì, có những dòng nào. Người làm đèn công nghiệp, đại lý hỏi thêm: chip nào thật sự của Philips, dùng được cho đèn nhà xưởng không, kiểm bằng cách nào. Các bài top không trả lời ý cuối.

## 2. Định dạng nội dung

8 kết quả: 1 bài blog (haledco.com, 2.985 từ, "TOP 5 chip LED Philips", có bảng 3030/50W/100W/2835/5730 và so sánh hãng), 3 trang danh mục hoặc sản phẩm (ledxanh.vn đèn đường chip Philips Lumiled, chieusangviet.com.vn danh mục chip Philips CertaFlux/Fortimo, shopee.vn chip 50W 32V 1500mA), 4 trang chưa rõ khi lọc theo đường dẫn: zalaa.vn là trang sản phẩm chip 50W (330.000 đồng), thanhdatled.com là trang sản phẩm và bài giới thiệu chip 50W, philipsmall.com.vn là bài phân loại chip (không mở được), kitawa.vn là trang sản phẩm đèn pha (không mở được). Tổng cộng khoảng 5/8 là trang bán chip hoặc đèn dùng chip Philips, 3/8 là bài thông tin. Chip rời không phải hàng HLB bán, nên hướng hợp lý là bài blog kiến thức kết hợp hướng dẫn chọn, giới hạn trong đèn nhà xưởng. `danh_muc.py tim "chip led philips"` và `"philips"` đều KHÔNG KHỚP (website chỉ có danh mục đèn theo công suất, trong đó có nhánh Philips từng công suất) nên không chuyển sang Agent Danh mục.

Ba văn bản top đã lưu:
- haledco.com (2.985 từ): liệt kê 5 chip (3030, 50W, 100W, "Luxeon 2835", 5730) với thông số 140-160 lm/W, giá bán, so sánh với hãng khác; không nói Philips (Signify) và Lumileds khác nhau, không phân biệt chip hay mô-đun; giá chip rời.
- zalaa.vn: trang sản phẩm chip SMD 50W "OEM Philips" 330.000 đồng, không có thông số.
- thanhdatled.com (1.681 từ): bài viết cho chip 50W đèn đường, đèn pha, đèn nhà xưởng; viết "chip Philips LumiLEDs thuộc tập đoàn Philips", 190 lm/W, 120.000 giờ; không có mã chip.
Điểm yếu chung: nhập một "chip Philips" mà không nói Philips ở đây là hai nhóm khác nhau (mô-đun và chip Fortimo, CertaFlux của Signify, thương hiệu Philips; chip Lumileds, tên cũ Philips Lumileds, LUXEON); số liệu lm/W không rõ nguồn; trộn chip dân dụng (3030 đèn dây, 2835) với chip đèn nhà xưởng; không có cách kiểm chip Philips thật; không nối với lm/W của bộ đèn.

## 3. Gộp hay tách

- Gộp trong bài: "chip led philips 50w", "chip led philips lumileds", "chip led philips của nước nào", "chip led philips 3030", "đèn led nhà xưởng chip philips".
- Tách bài riêng: "chip led philips 100w, 150w, 200w" (đã có bài chip LED 50W ID 4346, 100W ID 4357, 150W ID 4374, 200W ID 4369); giá chip rời (intent mua linh kiện, HLB không bán chip rời); chip Luxeon (đã có bài ID 2063).
- Bỏ: chip Philips cho đèn ô tô, đèn pin, đèn năng lượng mặt trời, đèn đường (ngoài phạm vi nhà xưởng).

## 4. Kiểm tra trùng chủ đề trên website

Bài cũ cùng từ khóa: ID 2015, https://denlednhaxuongcaocap.com/tu-van/chip-led-philips-chinh-hang/ (tiêu đề "5 lý do nên dùng chip LED Philips trong sản xuất đèn LED"). Hướng chọn: cập nhật bài cũ (`--update 2015`), đổi từ bài liệt kê 12 mô-đun chung sang bài tập trung đèn nhà xưởng. Bài gần chủ đề: chip-led-luxeon-chinh-hang (ID 2063), chip-led-osram (ID 2076), chip-led-la-gi (ID 1900), cau-tao-cua-chip-led (ID 7102), chip-led-50w/100w/150w/200w (ID 4346, 4357, 4374, 4369), den-led-nha-xuong-philips (ID 2621), den-led-highbay-philips (ID 5858). Không có trang danh mục hoặc sản phẩm trùng từ khóa. Hai bài về đèn Philips (ID 2621, 5858) tập trung đèn thành phẩm, bài mới tập trung chip: cần tránh trùng, chỉ dẫn link.

## 5. Kiểm tra phạm vi

Chip Philips thuộc phạm vi khi nói về nguồn sáng trong đèn nhà xưởng. Phần bài cũ nói về đèn âm trần, văn phòng, đèn dây, ô tô, quảng cáo thì bỏ.

## Bảng chia ý bài cũ (ID 2015)

| Nhóm | Ý trong bài cũ | Xử lý |
|---|---|---|
| Giữ | Chip Philips có nhiều dòng; liệt kê Fortimo, CertaFlux, Lumileds | Giữ, làm lại: tách hai nhóm (Signify: Fortimo SLM, CertaFlux; Lumileds: LUXEON), chỉ dòng dùng được cho đèn nhà xưởng (H2 1, H2 2) |
| Giữ | Chip dùng cho nhiều hãng đèn, kể cả đèn nhà xưởng, đèn pha | Giữ ngắn, gắn vào ứng dụng nhà xưởng (H2 2) |
| Giữ | Nhắc chip tiết kiệm điện nhờ lm/W cao, ít suy giảm quang thông, CRI | Giữ, thay bằng ví dụ tính từ lm/W chip đến lm/W bộ đèn, kèm MF (H2 4) |
| Giữ | Bốn đường mua (hãng, nhập khẩu, công ty đèn, sàn thương mại) | Giữ rút gọn, đổi góc xưởng, nhà thầu (H2 6); nêu rủi ro hàng giả trên sàn nhưng không nêu tên sàn |
| Giữ | Chip Philips 50W dùng ghép cho đèn highbay 150W | Giữ trong H2 5 bảng số mắt chip theo công suất |
| Bỏ vì sai hoặc lỗi thời | "Chip Philips do Philips Lumileds Lighting thuộc tập đoàn Philips sản xuất", "Hà Lan là trụ sở sản xuất LED chính" | Lumileds đã tách khỏi Philips (bán 80,1% cho quỹ do Apollo quản lý, tháng 12/2016; nộp hồ sơ Chapter 11 tháng 08/2022); thương hiệu Philips cho sản phẩm chiếu sáng do Signify được cấp phép. Viết lại bằng nguồn Lumileds, Signify khi đọc được |
| Bỏ vì sai hoặc lỗi thời | Toàn bộ thông số 12 mô-đun (lm/W 90-178, tuổi thọ 50.000-100.000, giá 43.000-1.367.441 đồng) | Giá năm 2019, không kiểm chứng được; số liệu không rõ thế hệ (Fortimo SLM nay là Gen 7, Gen 8); viết lại từ datasheet hiện hành khi đọc được |
| Bỏ vì sai hoặc lỗi thời | "Fortimo SLM kích thước 260 x 520 mm, 3000-65.000 K", "tuổi thọ 120.000 giờ", "quang thông 10.000-90.000 lm", "CRI 80-98" | Số sai hoặc không nguồn (ví dụ 65.000 K) |
| Bỏ vì sai hoặc lỗi thời | "Chip Philips tiết kiệm 75% điện", "tiết kiệm chi phí tối đa", "hàng đầu thế giới", "chất lượng vượt trội", "top đầu thị trường" | Khẳng định tuyệt đối, không kiểm chứng |
| Bỏ vì sai hoặc lỗi thời | "Philips Việt Nam có nhà máy sản xuất chip LED" | Không kiểm chứng được |
| Bỏ vì sai hoặc lỗi thời | "DenLEDnhaxuongcaocap.com nhập khẩu linh kiện trực tiếp hãng Philips... cam kết chứng từ", "sản xuất đèn LED chip Philips" | HLB phân phối đèn, không nhập hay bán chip rời; không có hồ sơ nhập chip. Tên thương hiệu viết chưa đúng (HLB) |
| Bỏ vì sai hoặc lỗi thời | Danh sách sàn Alibaba, eBay, Amazon, Tiki, Sendo, Shopee | Bài mới chỉ nêu rủi ro chung, không điểm tên sàn |
| Bỏ vì ngoài phạm vi | Mô-đun cho đèn âm trần, văn phòng, bệnh viện, nhà hàng, đèn dây, biển quảng cáo; chip 5500 lm cho ô tô | Ngoài chiếu sáng nhà xưởng |
| Bỏ vì ngoài phạm vi | Link "chip LED Luxeon", "chip LED Osram" ở cuối bài | Chuyển thành link nội bộ trong bài mới nếu hợp ngữ cảnh |

## Nguồn đã mở lần này

- 3 văn bản SERP đã lưu ở `serp/`.
- Bài cũ ID 2015 qua API website, ảnh bài cũ xem từng ảnh.
- Trang sản phẩm HLB: BY239P LED180 PSU GM G2 ("chip LED SMD hãng Philips"), BNX-150 ("3 chip LED COB hãng Bridgelux"), BPLCE-200 ("chip LED SMD3030 hãng Philips hoặc Luxeon"); ba trang không thống nhất cách ghi chip, nên dùng cẩn thận (câu hỏi 1 mục 6).
- Kết quả tìm kiếm web (không mở được trang gốc): Lumileds thành lập 1999 (liên doanh Philips Lighting và Agilent), tách khỏi Philips 2016 (Apollo mua 80,1%), Chapter 11 tháng 08/2022; thương hiệu Philips cho chiếu sáng do Signify được cấp phép, Signify đổi tên từ Philips Lighting tháng 05/2018; Fortimo SLM, CertaFlux là sản phẩm Signify (tài liệu trên signify.com, thế hệ hiện hành Gen 8, ví dụ bản UHE ghi 200 lm/W). Các số này chưa đọc trực tiếp.
