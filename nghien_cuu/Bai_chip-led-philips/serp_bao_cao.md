**Bước 1: Nghiên cứu SERP** (21/12/2026, làm lại theo góp ý; từ khóa chính "chip led philips"; viết lại bài cũ ID 2015, đăng bằng `--update 2015`; Google Việt Nam qua SerpApi, 1 truy vấn, trang 1 có 8 kết quả organic)

**Lưu ý trước khi duyệt:** (1) `serp --luu` chạy được; lưu 5 văn bản ở `serp/` (haledco.com, zalaa.vn, thanhdatled.com, philipsmall.com.vn; kitawa.vn chỉ lấy được 32 từ nên không dùng). (2) Lần này môi trường mở được signify.com, lumileds.com và Wikipedia, nên đã đọc trực tiếp datasheet Lumileds DS267 (LUXEON 3030 HE, HE Plus, bản 01/07/2026), trang họ Fortimo SLM Gen 8 của Signify, catalogue OEM Signify Asia 01/2022 (PDF) và thông cáo Signify 16/05/2018. Datasheet Fortimo SLM C Gen 8 riêng lẻ và datasheet LUXEON CoB chưa mở được (trang Signify chỉ cho số liệu theo họ sản phẩm; datasheet CoB không tải được). (3) Bài ID 2015 không nằm trong 8 kết quả đầu. (4) Trang Fortimo FastFlex DHE Gen 4 trên signify.com báo "không tìm thấy", nên không đưa vào bài.

## 1. Search intent

Người tìm phần lớn muốn mua chip Philips rời (50W, 3030, COB) hoặc đèn dùng "chip Philips", kèm giá; một phần muốn biết chip Philips là chip gì, của hãng nào, có những dòng nào. Người làm đèn công nghiệp, đại lý hỏi thêm: chip nào thật sự của Philips, dùng được cho đèn nhà xưởng không, kiểm bằng cách nào. Các bài top không trả lời ý cuối.

## 2. Định dạng nội dung

8 kết quả đầu: 1 bài blog (haledco.com, 2.985 từ, "TOP 5 chip LED Philips"), 3 trang danh mục hoặc sản phẩm theo đường dẫn (ledxanh.vn đèn đường chip Philips Lumiled, chieusangviet.com.vn danh mục chip Philips CertaFlux/Fortimo, shopee.vn chip 50W 32V 1500mA), 4 kết quả đã mở để xác định: zalaa.vn là trang sản phẩm chip 50W 330.000 đồng, thanhdatled.com là trang sản phẩm kèm bài giới thiệu chip 50W, philipsmall.com.vn là bài phân loại chip SMD/COB/DIP (1.311 từ, nêu "chip Lumileds Philips" và Fortimo, CentraFlux), kitawa.vn là trang sản phẩm đèn pha (không đọc được nội dung). Tổng cộng khoảng 5/8 là trang bán chip hoặc đèn dùng chip Philips, 3/8 là bài thông tin. Chip rời không phải hàng HLB bán, nên hướng hợp lý là bài blog kiến thức kết hợp hướng dẫn chọn, giới hạn trong đèn nhà xưởng. `danh_muc.py tim "chip led philips"` KHÔNG KHỚP (website chỉ có danh mục đèn theo công suất, trong đó có nhánh Philips từng công suất), nên không chuyển sang Agent Danh mục.

Văn bản top đã lưu:
- haledco.com (2.985 từ): liệt kê 5 chip (3030, 50W, 100W, "Luxeon 2835", 5730) với 140-160 lm/W, giá chip rời, so với hãng khác; không phân biệt Philips (Signify) với Lumileds, không phân biệt chip với mô-đun.
- zalaa.vn: trang chip SMD 50W "OEM Philips" 330.000 đồng, không thông số.
- thanhdatled.com (1.681 từ): chip 50W cho đèn đường, đèn pha, đèn nhà xưởng; viết "chip Philips LumiLEDs thuộc tập đoàn Philips", 190 lm/W, 120.000 giờ; không có mã chip.
- philipsmall.com.vn (1.311 từ): phân loại DIP/SMD/COB, xếp "chip LED Lumileds Philips" là một mục, liệt kê Fortimo, CentraFlux; không nói Lumileds đã tách khỏi Philips.
Điểm yếu chung: gộp "chip Philips" làm một nhóm trong khi là hai nhóm khác nhau (mô-đun Fortimo, CertaFlux của Signify, thương hiệu Philips; chip LUXEON của Lumileds, tên cũ Philips Lumileds); số lm/W không rõ nguồn; trộn chip dân dụng (3030 đèn dây, 2835) với chip đèn nhà xưởng; không có cách kiểm chip thật; không nối với lm/W của bộ đèn. Phát hiện mới khi đối chiếu datasheet: dòng Fortimo SLM Gen 8 mà các bài top và bài cũ hay nhắc có ứng dụng ghi trên trang Signify là bán lẻ, khách sạn, nhà ở, văn phòng, không phải nhà xưởng; dòng Signify dành riêng cho highbay là Fortimo High Bay (mô-đun IP65 có tản nhiệt, thấu kính, 10-25 klm).

## 3. Gộp hay tách

- Gộp trong bài: "chip led philips 50w", "chip led philips lumileds", "chip led philips của nước nào", "chip led philips 3030", "đèn led nhà xưởng chip philips".
- Tách bài riêng: "chip led philips 100w, 150w, 200w" (đã có bài chip LED 50W ID 4346, 100W ID 4357, 150W ID 4374, 200W ID 4369); giá chip rời (intent mua linh kiện, HLB không bán chip rời); chip Luxeon (đã có bài ID 2063).
- Bỏ: chip Philips cho đèn ô tô, đèn pin, đèn năng lượng mặt trời, đèn đường (ngoài phạm vi nhà xưởng).

## 4. Kiểm tra trùng chủ đề trên website

Bài cũ cùng từ khóa: ID 2015, https://denlednhaxuongcaocap.com/tu-van/chip-led-philips-chinh-hang/ (tiêu đề "5 lý do nên dùng chip LED Philips trong sản xuất đèn LED"). Hướng chọn: cập nhật bài cũ (`--update 2015`), đổi từ bài liệt kê 12 mô-đun chung sang bài tập trung đèn nhà xưởng. Bài gần chủ đề: chip-led-luxeon-chinh-hang (ID 2063), chip-led-osram (ID 2076), chip-led-la-gi (ID 1900), cau-tao-cua-chip-led (ID 7102), chip-led-50w/100w/150w/200w (ID 4346, 4357, 4374, 4369), den-led-nha-xuong-philips (ID 2621), den-led-highbay-philips (ID 5858). Không có trang danh mục hoặc sản phẩm trùng từ khóa. Hai bài về đèn Philips (ID 2621, 5858) tập trung đèn thành phẩm, bài mới tập trung chip: chỉ dẫn link để tránh trùng.

## 5. Kiểm tra phạm vi

Chip Philips thuộc phạm vi khi nói về nguồn sáng trong đèn nhà xưởng. Phần bài cũ nói về đèn âm trần, văn phòng, đèn dây, ô tô, quảng cáo thì bỏ.

## Bảng chia ý bài cũ (ID 2015)

| Nhóm | Ý trong bài cũ | Xử lý |
|---|---|---|
| Giữ | Chip Philips có nhiều dòng; liệt kê Fortimo, CertaFlux, Lumileds | Giữ, làm lại: tách hai nhóm (Signify: Fortimo, CertaFlux; Lumileds: LUXEON), chỉ dòng dùng được cho đèn nhà xưởng (H2 1, H2 2) |
| Giữ | Chip dùng cho nhiều hãng đèn, kể cả đèn nhà xưởng, đèn pha | Giữ ngắn, gắn vào ứng dụng nhà xưởng (H2 2) |
| Giữ | Nhắc chip tiết kiệm điện nhờ lm/W cao, ít suy giảm quang thông, CRI | Giữ, thay bằng ví dụ tính từ lm/W chip đến lm/W bộ đèn, kèm MF (H2 4) |
| Giữ | Bốn đường mua (hãng, nhập khẩu, công ty đèn, sàn thương mại) | Giữ rút gọn, đổi góc xưởng, nhà thầu (H2 7); nêu rủi ro hàng giả trên sàn, không nêu tên sàn |
| Giữ | Chip Philips 50W dùng ghép cho đèn highbay 150W | Giữ trong H2 2, bảng số mắt chip theo công suất |
| Bỏ vì sai hoặc lỗi thời | "Chip Philips do Philips Lumileds Lighting thuộc tập đoàn Philips sản xuất", "Hà Lan là trụ sở sản xuất LED chính" | Lumileds không còn thuộc Philips: Philips ký bán 80,1% cho quỹ do Apollo quản lý tháng 12/2016, hoàn tất 07/2017, giữ 19,9%; nộp Chapter 11 ngày 29/08/2022, thoát ngày 01/11/2022 (Wikipedia, trang Lumileds). Thương hiệu Philips cho chiếu sáng do Signify dùng theo thỏa thuận cấp phép với Royal Philips (thông cáo Signify 16/05/2018) |
| Bỏ vì sai hoặc lỗi thời | Toàn bộ thông số 12 mô-đun (lm/W 90-178, tuổi thọ 50.000-100.000, giá 43.000-1.367.441 đồng) | Giá năm 2019, không kiểm chứng được; viết lại từ datasheet và catalogue hiện hành |
| Bỏ vì sai hoặc lỗi thời | "Fortimo SLM kích thước 260 x 520 mm, 3000-65.000 K", "tuổi thọ 120.000 giờ", "quang thông 10.000-90.000 lm", "CRI 80-98" | Số sai hoặc không nguồn (Fortimo SLM Gen 8 HE: 50.000 giờ, tới 180 lm/W, CRI 80 và 90) |
| Bỏ vì sai hoặc lỗi thời | "Chip Philips tiết kiệm 75% điện", "tiết kiệm chi phí tối đa", "hàng đầu thế giới", "chất lượng vượt trội", "top đầu thị trường" | Khẳng định tuyệt đối, không kiểm chứng |
| Bỏ vì sai hoặc lỗi thời | "Philips Việt Nam có nhà máy sản xuất chip LED" | Không kiểm chứng được |
| Bỏ vì sai hoặc lỗi thời | "DenLEDnhaxuongcaocap.com nhập khẩu linh kiện trực tiếp hãng Philips... cam kết chứng từ", "sản xuất đèn LED chip Philips" | HLB phân phối đèn, không nhập hay bán chip rời; không có hồ sơ nhập chip |
| Bỏ vì sai hoặc lỗi thời | Danh sách sàn Alibaba, eBay, Amazon, Tiki, Sendo, Shopee | Bài mới chỉ nêu rủi ro chung, không điểm tên sàn |
| Bỏ vì ngoài phạm vi | Mô-đun cho đèn âm trần, văn phòng, bệnh viện, nhà hàng, đèn dây, biển quảng cáo; chip 5500 lm cho ô tô | Ngoài chiếu sáng nhà xưởng |
| Bỏ vì ngoài phạm vi | Link "chip LED Luxeon", "chip LED Osram" ở cuối bài | Chuyển thành link nội bộ trong bài mới nếu hợp ngữ cảnh |

## Nguồn đã đọc lần này

- 5 văn bản SERP ở `serp/`; bài cũ ID 2015 qua API website; ảnh bài cũ tải và xem từng ảnh.
- Lumileds DS267 LUXEON 3030 HE / HE Plus (01/07/2026, PDF đọc bằng pypdf): thử ở 65 mA, Tj 25°C xung 20 ms; HE Plus 4000K CRI 80 tối thiểu 34,0 lm, điển hình 37,6 lm, 214 lm/W (bản C1); Vf điển hình 2,70 V; dòng DC tối đa 240/480/270 mA theo bản; Tj tối đa 125°C; ứng dụng chính ghi panel, spotlight, linear, troffer, downlight, wall pack, horticulture (không có highbay). Trang lumileds.com: LUXEON 3030 2D Plus "thiết kế cho chiếu sáng ngoài trời và công nghiệp"; CoB Core Range 2200-6500 K, CRI 70-95; CX Plus CoB High Density đến 5.600 lm.
- Signify: Fortimo SLM Gen 8 HE (trang họ sản phẩm): tới 180 lm/W, 50.000 giờ, bảo hành hệ thống 5 năm, ứng dụng retail, hospitality, residential, office; ví dụ SLM C 840 1203 L09 1619 G8 HE 1.790 lm, 172 lm/W. Catalogue OEM Signify Asia 01/2022 trang 47-48: Fortimo High Bay G2, mô-đun IP65 có tản nhiệt và thấu kính, thiết kế cho nhà kho, nhà máy; 145 lm/W (tiêu chuẩn) và 170 lm/W (HE) ở mức mô-đun; 10, 15, 20, 25 klm; 4000, 5700, 6500 K, CRI trên 80; IK07. Thông cáo 16/05/2018: Philips Lighting đổi tên Signify, tiếp tục dùng thương hiệu Philips theo thỏa thuận cấp phép với Royal Philips.
- Wikipedia (Lumileds): lịch sử 1999 liên doanh Philips Lighting và Agilent, Apollo, Chapter 11 2022, Philips giữ 19,9%.
- Trang sản phẩm HLB: BY239P LED180 PSU GM G2 ("chip LED SMD hãng Philips"), BNX-150 ("3 chip LED COB hãng Bridgelux"), BPLCE-200 ("chip LED SMD3030 hãng Philips hoặc Luxeon"): ba trang không thống nhất cách ghi chip (câu hỏi 1 mục 6).
