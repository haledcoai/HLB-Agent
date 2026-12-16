**Bước 1: Nghiên cứu SERP** (16/12/2026, lần 2; Google Việt Nam qua SerpApi, truy vấn "chip led epistar", top 10, chạy `nghien_cuu.py serp ... --luu` nguyên bản, không lỗi; viết lại bài cũ ID 1951, đăng bằng `--update 1951`)

**Lưu ý trước khi duyệt:** (1) Bài cũ 1951 là bài của người bán linh kiện: có câu "HLB chuyên cung cấp chip LED chính hãng Epistar", "công ty sản xuất đèn LED chip Epistar", mời đặt mua chip Cree 10w. HLB là đơn vị phân phối đèn nhà xưởng, không bán chip lẻ, nên các câu này bỏ và bài đổi góc sang "chip Epistar trong đèn nhà xưởng". (2) Trang sản phẩm B-series của HLB (đã mở B1-100, B5-100, B8-100, BUFO1-100) ghi khách có thể yêu cầu loại chip theo dự án, danh sách hãng chip có Epistar (B1, B5, B8; BUFO1 nhắc một lần). Chưa rõ HLB có nhận đơn chỉ định chip hay không: câu hỏi mục 6. (3) SerpApi trả 8 kết quả organic, không có "Tìm kiếm liên quan".

## 1. Search intent

Chủ yếu tìm hiểu và đánh giá: Epistar là hãng nào, của nước nào, chip có tốt không, có những dòng nào, so với Cree, Bridgelux, Philips, Samsung ra sao. Một phần là mua chip rời (trang bán linh kiện, Shopee) theo công suất 50W, 2835, 3030. "Mọi người cũng hỏi" xác nhận cả hai ý: "Chip LED Epistar là của nước nào?", "Chip LED nào tốt nhất hiện nay?", "Chip LED 5050 và 5730 có gì khác biệt?", "1 chip LED bao nhiêu W?".

## 2. Định dạng nội dung

8 kết quả organic: 4 bài blog (chieusangmdc.com.vn, enavietnam.vn, tpsolar.vn, kitawa.vn), 4 trang bán hàng (lightingviet.com, edisun.vn, shopee.vn, zalaa.vn). Đã mở 4 trang "chưa rõ" của script: đều là bài kiến thức "là gì, các loại, có tốt không, so sánh hãng"; zalaa.vn là trang bán chip theo bảng giá. Bài kiến thức dạng "có tốt không" còn chỗ, trang bán chip rời là intent mua linh kiện, HLB không bán nên không cạnh tranh. `python tools/danh_muc.py tim "chip led epistar"` không khớp danh mục. Kết luận: viết blog.

## 3. Gộp hay tách

Giữ trong bài: "chip led epistar có tốt không", "chip led epistar của nước nào", "chip led 2835 epistar", "so sánh chip led epistar với cree" (cùng SERP, cùng intent đánh giá). Tách: "mua chip led epistar giá", "chip led epistar 50w giá" (intent mua linh kiện; SERP toàn trang bán). Bỏ: "chip led 5050 và 5730" (không gắn nhà xưởng; chỉ trả lời ngắn ở FAQ).

## 4. Kiểm tra trùng chủ đề trên website

**TRÙNG BÀI CŨ ID 1951**, `/tu-van/chip-led-epistar-chinh-hang/` (REST API 16/12/2026, sửa lần cuối 16/12 15:11 theo giờ máy chủ; ô tìm kiếm `?s=epistar` chỉ ra đúng bài này; REST search chỉ ra mỗi bài này, không có sản phẩm hay danh mục tên Epistar). Bài không có trong top 8 Google. Đề xuất: viết lại 1951 bằng `--update 1951` (giữ URL), đúng ghi chú người dùng. Cùng nhóm chip: 1900 (chip LED là gì), 1999 (Bridgelux), 2015 (Philips), 1840 (Samsung), 7102 (cấu tạo chip), 6744 (Cree), 4346, 4357, 4369, 4374 (chip theo công suất), 2063 (Luxeon), 2076 (Osram). Các bài chip Bridgelux, Cree, Samsung đang làm cùng lượt: bảng so sánh hãng ở bài này giữ ngắn, không chép sang.

## 5. Kiểm tra phạm vi

Chip LED là linh kiện trong đèn, không hoàn toàn là "đèn nhà xưởng", nhưng website đã có nhiều bài chip (Knowledge mục 4: kiến thức LED cơ bản là chủ đề phụ, viết được nếu gắn nhà xưởng). Bài viết lại gắn với đèn nhà xưởng (chip trong đèn highbay, cách kiểm khi mua đèn), bỏ chip màu, UV, ô tô, điện tử. Giữ góc này thì không lệch phạm vi.

## Bảng ý bài gốc 1951 (đọc nguyên văn qua REST, 16/12/2026)

| Nhóm | Ý |
|---|---|
| Giữ | Epistar thành lập 1996, Đài Loan, nhà sản xuất LED lớn nhất Đài Loan, trụ sở Tân Trúc (đã đối chiếu Wikipedia và Ennostar); chip Epistar giá thấp hơn Cree, Bridgelux nên đèn dùng chip này thường rẻ hơn (viết lại thành ưu điểm kèm điều kiện); SMD 2835 phổ biến cho đèn công suất nhỏ và vừa; chip công suất lớn là nhiều mắt nhỏ ghép lại (COB, module); so sánh với Cree, Bridgelux, Philips Luxeon, Samsung (xây lại bảng, bỏ ý không nguồn); chip 30W, 50W (viết lại thành ví dụ module trong đèn); ảnh COB đại diện (media 1952) |
| Bỏ vì sai hoặc lỗi thời | Mọi giá chip theo đồng (115-890 đồng, 45.000-78.550 đồng, 6.024 đồng...); tuổi thọ 30.000, 50.000, 55.000 giờ của từng dòng (mâu thuẫn nhau, không nguồn hãng); "-200C - 600C" (lỗi chép); "IP68" của chip 5630 (IP không áp dụng cho chip); "chi phí giảm 1 nửa so với chip cao cấp"; "tiết kiệm 85% điện" của Cree; "Giá rẻ nhất trong các hãng chip phổ biến"; "hàng đầu", "tuyệt vời", "ánh sáng rực rỡ"; bảng so sánh gọi "Philips" nhưng cột là Nichia, Luxeon ghi trụ sở Đức (thực tế Lumileds trụ sở Hà Lan); "10 tỷ đài tệ năm 2009" (số năm cũ); câu HLB "chuyên cung cấp chip LED chính hãng Epistar", "công ty sản xuất đèn LED chip Epistar", "chip LED Cree 10w" |
| Bỏ vì ngoài phạm vi bài | Dòng chip màu và UV (UHB-PX, UHB-AX, PEC, series A, F: ô tô, màn hình, điện tử, trang trí); chip 3528 và 1W trang trí; bảng model ES-...; "Lợi ích khi dùng chip Epistar để sản xuất đèn" viết cho nhà sản xuất đèn (đặt theo gói 100-1000 chip) |

Chip màu, UV chỉ giữ một đoạn ngắn, không bảng thông số.

## Văn bản đã lưu

4 bài blog đầu SERP và zalaa.vn (trang bán chip, có bảng so sánh hãng) lưu ở `nghien_cuu/Bai_chip-led-epistar/serp/`: chieusangmdc.com.vn 2.588 từ, enavietnam.vn 960, kitawa.vn 1.822, tpsolar.vn 1.384, zalaa.vn 1.099. Lần 1 có thêm một bản tpsolar trùng (URL không có tham số srsltid), đã xóa. Trang lightingviet.com, edisun.vn, shopee.vn không lưu (trang bán hàng).
