**Bước 1: Nghiên cứu SERP** (làm lại 14/12/2026 theo giao việc trong chat: viết lại bài cũ ID 4077; Google Việt Nam qua SerpApi, 8 truy vấn)

**Lưu ý trước khi duyệt:** (1) Truy vấn đã quét: "đèn chống cháy nổ 40w" (trang 1, 2, 3), "đèn chống nổ 40w", "đèn led chống cháy nổ 40w", "đèn chống cháy nổ 40w nhà sản xuất", "đèn highbay chống cháy nổ 40w", cộng 5 truy vấn phụ (Paragon, Athaco, Zalaa, mét vuông, giá). (2) Top 8 trang 1 và các trang sau không có bài blog nào: toàn trang sản phẩm, danh mục hoặc thẻ cửa hàng. (3) Website đã có bài đúng từ khóa này: ID 4077 (xem mục 4), đề xuất viết lại và đăng bằng `--update 4077`, giữ URL. (4) Outline cũ 01-08/12 (dạng hướng dẫn chọn) được thay bằng toplist theo cách các bài cùng nhóm 0.6m, 20W, highbay chống cháy nổ đã được duyệt.

## 1. Search intent

Chủ yếu là tìm mua bộ đèn chống cháy nổ (chống nổ) 40W: xem thông số, hãng, giá, dạng đèn (bộ tuýp 1,2 m dùng 2 bóng T8, đèn tròn kiểu highbay). Một phần nhỏ muốn biết 40W chiếu được bao nhiêu mét vuông, tiêu thụ bao nhiêu điện (mục Mọi người cũng hỏi toàn câu chung về bóng 40W). Ý "mua" mạnh hơn ý "tìm hiểu cách chọn".

## 2. Định dạng nội dung

Trên khoảng 45 kết quả organic của 6 lượt truy vấn: 0 bài blog; trang sản phẩm hoặc danh mục chiếm toàn bộ (rangdong.com.vn, rangdongstore, shoprangdong, Potech, Duhal, MPE, Hasoco, haledco.com, Elmall, Hoàng Phát, Athaco, các đại lý, vài thẻ Shopee và Facebook). Định dạng hợp nhất của SERP là trang sản phẩm hoặc danh mục. `python tools/danh_muc.py tim "đèn chống cháy nổ 40w"` trả KHÔNG KHỚP (14/12/2026), CSV sản phẩm HLB 0/113 dòng đèn chống cháy nổ, nên chưa có trang danh mục để chuyển sang; người dùng chốt viết lại bài blog 4077 dạng toplist mẫu đang lên Google, nên làm bài blog.

## 3. Gộp hay tách

Từ khóa phụ giữ trong bài (cùng SERP): "đèn chống nổ 40w", "đèn led chống cháy nổ 40w", "bộ đèn chống nổ 1.2m 40w" (cụm 1,2 m cho kết quả trùng với từ khóa chính: Rạng Đông CN01, Duhal, MPE), "đèn highbay chống cháy nổ 40w" (Potech OHBF8230, Hasoco). Tách bài riêng: "giá đèn chống cháy nổ 40w" (intent báo giá, đã có bài bảng giá 3979); "đèn chống cháy nổ Rạng Đông" (intent theo hãng). Bỏ: "bóng đèn 40w tốn bao nhiêu điện", "giá bóng đèn tròn 40w" (từ mục Mọi người cũng hỏi, lệch sang đèn dân dụng).

## 4. Kiểm tra trùng chủ đề trên website

**TRÙNG BÀI CŨ ID 4077**, `/tu-van/den-chong-chay-no-40w/`, tiêu đề "Top 3 đèn chống cháy nổ 40w tốt nhất - Báo giá 2023", sửa lần cuối 08/12/2023, đang công khai (đọc qua REST API 14/12/2026, khoảng 900 từ). Đề xuất: viết lại 4077 bằng `--update 4077`. Website chưa có danh mục hay sản phẩm chống cháy nổ. Bài cùng nhóm đã có: 3509 (là gì), 3897 (giá rẻ), 3979 (bảng báo giá), 3904 (1m2), 3922 (máng), 7308 (đèn tuýp), 4069 (20W), 4082 (50W), 4147 (0.6m).

Chia ý bài gốc 4077:

| Nhóm | Ý trong bài gốc | Xử lý |
|---|---|---|
| Giữ | Chia theo dạng đèn (chip COB, bộ 1,2 m, chip SMD) và ưu, nhược từng dạng | Đưa vào H3 chọn dạng đèn và đoạn từng model |
| Giữ | Giá phụ thuộc loại chip (Cree, Nichia, Osram, Bridgelux so với Epistar), nguồn, vật liệu vỏ | Đưa vào H3 chọn dạng đèn, một chỗ duy nhất |
| Giữ | Khu dùng: nhà xưởng, trạm xăng nhỏ, kho chứa, phòng thí nghiệm | Đưa vào H3 chọn theo khu và kết bài |
| Bỏ vì sai hoặc lỗi thời | Giá 2023 (3.540.000-3.750.000 đ, 850.000 đ, 4.550.000-5.680.000 đ); "báo giá 2023" | Giá mới lấy từ trang hãng, ghi ngày |
| Bỏ vì sai hoặc lỗi thời | "tốt nhất", "bán chạy", "chiếu sáng tốt, giá rẻ", "độ bền cao" (Knowledge mục 5, quy tắc cấm tuyệt đối) | Thay bằng thông số |
| Bỏ vì sai hoặc lỗi thời | Thông số không nguồn: tuổi thọ 65.000 h, chứng nhận "ISO, CE, RoHS", "IECEx", Ra 85; hai dòng Exd II BT và EX demb IIC T6 Gb không kèm hãng, model | Chỉ dùng thông số có model và hãng cụ thể |
| Bỏ vì sai hoặc lỗi thời | Hotline 0967569588 cũ; "Top 3" không nêu model | Thay bằng CTA hiện hành (Knowledge mục 1) |
| Bỏ vì ngoài phạm vi | "Phòng thí nghiệm văn phòng", "chỉ dùng trong nhà" chung chung | Bỏ; môi trường lắp nêu theo từng model có nguồn |

## 5. Kiểm tra phạm vi

Thuộc phạm vi (chiếu sáng khu công nghiệp có khí, hơi, bụi cháy nổ: kho hóa chất, phòng sơn, trạm bơm, phòng ắc quy). Bỏ ý nhà phố, căn hộ (Elmall ghi "nhà phố, căn hộ" cho bộ 1,2 m 40W: lệch phạm vi, không đưa vào).

## Mẫu đang lên Google và kiểm nhà sản xuất (14/12/2026)

Đã mở trang hãng: 5 mẫu qua (có website của chính hãng, thông số 40W):

| Mẫu | Trang hãng | Ghi nhận |
|---|---|---|
| Rạng Đông CN01 1200/40W.PLUS | rangdong.com.vn/bo-den-led-chong-no-pr1928.html | 40W, 220V/50Hz, 4.000 lm (bộ đèn, nguồn sáng 4.800-5.200 lm theo trang cửa hàng của hãng), IP54, 1320 mm, CRI 82, 6500K, bảo hành 3 năm, giá lẻ đề xuất 2.461.000 đ; trang không ghi nhãn Ex |
| HALEDCO HLEP1-40w | haledco.com/den-led/den-led-chong-chay-no/hlep1-40w.html | 40W, 165-265 VAC, 5.200 lm, IP66, D260 x H140 mm, Ex de II CT6 Gb, Zone 1 và 2, bảo hành 2 năm, giá lẻ đề xuất 1.283.288-2.333.250 đ; HLB phân phối HALEDCO nhưng không link sang trang này |
| Potech OHBF8230-40 | potech.com.vn/san-pham/den-led-chong-chay-no-40w/ | highbay 40W, 4.800 lm, IP66, Ex d IIC T6, WF2, 100-305 V, góc 140 độ, Ø180 x 211 mm, 2,8 kg, hiệu suất phát quang ≥120 lm/W; giá niêm yết 100 đồng là placeholder nên không dùng |
| Duhal DCN0402 | duhal.com.vn/den-led-chong-no-40w-dcn0402 | 2 tuýp T8 1,2 m, 4.000 lm, CRI 83, 1370 x 230 x 135 mm, "chỉ sử dụng trong nhà"; không ghi Ex hay IP |
| MPE LE-120T | mpe.com.vn/bo-led-chong-no-met-hai-40w-anh-sang-trang-le-120t/ | 40W, 4.000 lm, SMD 2835, 175-265 V, 1200 x 90 x 75 mm, môi trường "trong nhà", bảo hành 2 năm, giá lẻ đề xuất 2.798.600 đ; không ghi Ex hay IP |

Chưa đưa vào danh sách (không đủ nguồn nhà sản xuất): Hasoco BAT95G-40 (trang đại lý, không ghi hãng sản xuất; Ex demb IIC T6 Gb, 5.200 lm, IP66), bộ Newstar BPY 2x20W của Led Sài Gòn (đại lý, Exd II BT, IP54), BKT 40W, An Mạnh Phát LCN40W, Elmall 1,2 m (không có Ex, ghi cho nhà phố), Zalaa bulb E27 (dải công suất, không có model 40W xác định), Paragon (model 40W đúng chưa tìm thấy: BPY 2x40 là 2 x 40W).

Điểm đáng nói cho người đọc: ba trong năm mẫu (Rạng Đông CN01, Duhal DCN0402, MPE LE-120T) tên "chống nổ" nhưng trang hãng không ghi nhãn Ex, và hai mẫu ghi rõ chỉ dùng trong nhà. Đây là góc khác biệt của bài (chống nổ trong tên không thay cho nhãn Ex).

Văn bản lưu ở `nghien_cuu/Bai_den-chong-chay-no-40w/serp/` (6 trang sản phẩm, vì SERP không có bài blog; 2 trang Rạng Đông, Duhal lưu rỗng do trang chặn máy, đã đọc lại bằng cách khác).
