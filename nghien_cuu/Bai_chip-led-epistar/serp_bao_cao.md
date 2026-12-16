**Bước 1: Nghiên cứu SERP** (16/12/2026; Google Việt Nam qua SerpApi, truy vấn "chip led epistar", top 10; viết lại bài cũ ID 1951, đăng bằng `--update 1951`)

**Lưu ý trước khi duyệt:** (1) `tools/nghien_cuu.py serp ... --luu` báo lỗi đọc JSON của SerpApi (tai() xử lý JSON như HTML), nên truy vấn được gọi trực tiếp bằng urllib với cùng tham số (google.com.vn, gl=vn, hl=vi, num=10); kết quả giống. Máy mở được 4 trang blog, đã lưu bằng `luu-serp` ở `nghien_cuu/Bai_chip-led-epistar/serp/`. (2) Bài cũ 1951 là bài của người bán linh kiện chip: có câu "HLB chuyên cung cấp chip LED chính hãng Epistar", "công ty sản xuất đèn LED chip Epistar", mời đặt mua chip Cree 10w. HLB là đơn vị phân phối đèn nhà xưởng, không bán chip lẻ, nên các câu này bỏ và bài đổi góc sang "chip Epistar trong đèn nhà xưởng". (3) Trang sản phẩm HLB (ví dụ B5-100) ghi khách có thể yêu cầu loại chip theo dự án, trong đó có Epistar; chưa rõ HLB có nhận đơn chỉ định chip hay không, đưa vào câu hỏi mục 6.

## 1. Search intent

Chủ yếu tìm hiểu và đánh giá: Epistar là hãng nào, của nước nào, chip có tốt không, có các loại nào, so với Cree, Bridgelux, Philips, Samsung ra sao. Một phần là mua chip rời (trang bán linh kiện, Shopee) theo công suất 50W, 2835, 3030. Câu "Mọi người cũng hỏi" xác nhận ý đó: "Chip LED Epistar là của nước nào?", "Chip LED nào tốt nhất hiện nay?", "Chip LED 5050 và 5730 có gì khác biệt?", "1 chip LED bao nhiêu W?".

## 2. Định dạng nội dung

Top 8 kết quả (SerpApi trả 8 kết quả organic): 4 bài blog (chieusangmdc.com.vn, enavietnam.vn, tpsolar.vn, kitawa.vn), 4 trang bán hàng (lightingviet.com, edisun.vn, shopee.vn, zalaa.vn). Định dạng bài blog kiến thức dạng "là gì, các loại, có tốt không, so sánh với hãng khác" vẫn có chỗ. Trang bán chip rời là ý mua linh kiện, HLB không bán nên không cạnh tranh. `python tools/danh_muc.py tim "chip led epistar"` KHÔNG KHỚP (không có danh mục), nên không chuyển sang Agent Danh mục. Kết luận: viết blog.

## 3. Gộp hay tách

Giữ trong bài: "chip led epistar có tốt không", "chip led epistar của nước nào", "chip led 2835 epistar", "so sánh chip led epistar với cree" (cùng SERP, cùng intent đánh giá). Tách: "mua chip led epistar giá" và "chip led epistar 50w giá" (intent mua linh kiện, HLB không bán chip lẻ; SERP là trang bán hàng). Bỏ: "chip led 5050 và 5730" (không liên quan nhà xưởng).

## 4. Kiểm tra trùng chủ đề trên website

**TRÙNG BÀI CŨ ID 1951**, `/tu-van/chip-led-epistar-chinh-hang/` (đọc qua REST API 16/12/2026; ô tìm kiếm `?s=epistar` chỉ ra bài này). Bài này không xuất hiện trong top 8 của Google. Đề xuất: viết lại 1951 bằng `--update 1951` (giữ URL), đúng ghi chú người dùng. Website chưa có danh mục hay sản phẩm tên chip Epistar. Cùng nhóm chip đã có: 1900 (chip LED là gì), 1999 (Bridgelux), 2015 (Philips), 1840 (Samsung), 7102 (cấu tạo chip), 7107, 6910, 6744 (Cree), 4346, 4357, 4369, 4374 (chip theo công suất), 2063 (Luxeon), 2076 (Osram). Bài chip Bridgelux, Cree, Samsung đang được làm cùng lượt: bảng so sánh hãng ở bài này giữ ngắn, không chép sang các bài đó.

## 5. Kiểm tra phạm vi

Chip LED là linh kiện bên trong đèn, không hoàn toàn là "đèn nhà xưởng", nhưng website đã có nhiều bài chip (Knowledge mục 4: "kiến thức LED cơ bản" là chủ đề phụ, viết được nếu gắn nhà xưởng). Bài viết lại phải gắn với đèn nhà xưởng (chip trong đèn highbay, cách kiểm chip khi mua đèn), bỏ các dòng chip màu, UV, ô tô, điện tử. Không lệch phạm vi nếu giữ góc này.

## Bảng ý bài gốc 1951 (đọc nguyên văn, 16/12/2026)

| Nhóm | Ý |
|---|---|
| Giữ | Epistar thành lập 1996, Đài Loan, nhà sản xuất LED lớn nhất Đài Loan, trụ sở Tân Trúc (kiểm lại nguồn); chip Epistar giá thấp hơn Cree, Bridgelux nên đèn dùng chip này thường rẻ hơn; SMD 2835 phổ biến cho đèn công suất nhỏ và vừa; chip công suất lớn là nhiều mắt nhỏ ghép lại (COB, module); so sánh với Cree, Bridgelux, Philips Luxeon, Nichia (xây lại bảng, bỏ ý không nguồn); chip 30W, 50W dùng cho đèn nhà xưởng công suất nhỏ và vừa (viết lại thành ví dụ module trong đèn) |
| Bỏ vì sai hoặc lỗi thời | Mọi giá chip theo đồng (115-890 đồng, 45.000-78.550 đồng, 6.024 đồng...): giá linh kiện thay đổi, HLB không bán chip; tuổi thọ 30.000, 50.000, 55.000 giờ của từng dòng (mâu thuẫn nhau, không nguồn hãng); nhiệt độ "-200C - 600C" (lỗi chép); "IP68" của chip 5630 (IP không áp dụng cho chip); "chi phí giảm 1 nửa so với chip cao cấp"; "hiệu quả chiếu sáng tiết kiệm 85% điện" của Cree; "Giá rẻ nhất trong các hãng chip phổ biến"; "hàng đầu", "tuyệt vời", "ánh sáng rực rỡ"; bảng so sánh gọi "Philips" nhưng cột là Nichia, Luxeon ghi trụ sở Đức; "10 tỷ đài tệ năm 2009" (số cũ); câu HLB "chuyên cung cấp chip LED chính hãng Epistar", "công ty sản xuất đèn LED chip Epistar", "chip LED Cree 10w" |
| Bỏ vì ngoài phạm vi bài | Dòng chip màu và UV: UHB-PX, UHB-AX, PEC, series A, series F (ô tô, màn hình, điện tử, trang trí); chip 3528 và 1W trang trí; bảng model ES-... của từng dòng; "Lợi ích khi dùng chip Epistar để sản xuất đèn" viết cho nhà sản xuất đèn (dễ nhập khẩu, đặt theo gói 100-1000 chip) thay vì người mua đèn |

Ý bỏ "ngoài phạm vi" chỉ giữ lại ở dạng một đoạn ngắn nói Epistar còn có dòng chip màu, UV không dùng cho đèn nhà xưởng (không bảng thông số).

## Văn bản đã lưu

4 bài blog top đầu lưu ở `nghien_cuu/Bai_chip-led-epistar/serp/` (chieusangmdc.com.vn 2.588 từ, enavietnam.vn 960 từ, tpsolar.vn 1.384 từ, kitawa.vn 1.822 từ). Trang bán hàng (lightingviet.com, edisun.vn, shopee.vn, zalaa.vn) không lưu. Kết quả SERP thô: 8 kết quả organic, 4 câu "Mọi người cũng hỏi", không có "Tìm kiếm liên quan".
