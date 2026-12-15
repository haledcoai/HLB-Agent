**Bước 1: Nghiên cứu SERP** (15/12/2026; viết lại bài cũ ID 3935 theo giao việc trong chat, giống nhóm 20W, 40W, 50W, 0.6m: toplist các mẫu đang lên Google, nhà sản xuất kiểm ở website hãng; Google Việt Nam qua SerpApi, 4 truy vấn, mỗi truy vấn 2 trang)

**Lưu ý trước khi duyệt:** (1) Truy vấn đã quét: "đèn led chống cháy nổ 80w" (từ khóa chính, 8 kết quả), "đèn chống cháy nổ 80w", "đèn chống nổ 80w", "đèn highbay chống cháy nổ 80w", "bộ đèn chống nổ 80w nhà sản xuất" (trang 1 và 2). (2) Không có bài blog nào trong top: toàn trang sản phẩm, danh mục hoặc thẻ cửa hàng. (3) Website đã có bài đúng từ khóa này: ID 3935 (mục 4), đề xuất viết lại và đăng bằng `--update 3935`, giữ URL. (4) Chỉ 4 mẫu qua kiểm nhà sản xuất (mục "Mẫu đang lên Google"), nên bài đề xuất "Top 4", không ép đủ 5 mẫu bằng trang đại lý.

## 1. Search intent

Chủ yếu là tìm mua bộ đèn chống cháy nổ (chống nổ) 80W: xem thông số, hãng, giá, dạng đèn (highbay tròn, đèn dạng thẳng, đèn pha). Một phần nhỏ muốn biết 80W thay được bao nhiêu W đèn thường và chiếu được bao nhiêu mét vuông. Ý "mua" mạnh hơn ý "tìm hiểu cách chọn". 80W (khoảng 10.000 lm) là mức trung bình cho nhà kho, xưởng sơn, trạm bơm có trần 4-8 m.

## 2. Định dạng nội dung

Trên khoảng 55 kết quả organic của 4 truy vấn (2 trang mỗi truy vấn): 0 bài blog; toàn trang sản phẩm hoặc danh mục (hasoco.vn chiếm nhiều chỗ nhất, paragon.com.vn, potech.com.vn, haledco.com, các đại lý Hoàng Phát, An Lạc Phát, Kim Quang, Lightsviet, Elmall, thegioidien, anphatelectric, led247, congtydenled, dhtech). Định dạng hợp nhất của SERP là trang sản phẩm hoặc danh mục. `python tools/danh_muc.py tim "đèn chống cháy nổ 80w"` trả KHÔNG KHỚP (15/12/2026) và CSV sản phẩm HLB không có dòng đèn chống cháy nổ (kết quả lọc chỉ ra đèn nhà xưởng thường), nên chưa có trang danh mục để chuyển sang; người dùng chốt viết lại bài blog 3935 dạng toplist, nên làm bài blog.

## 3. Gộp hay tách

Từ khóa phụ giữ trong bài (cùng SERP): "đèn chống cháy nổ 80w", "đèn chống nổ 80w", "đèn highbay chống cháy nổ 80w" (Potech OHBF8231, Paragon BZD130-80, HALEDCO HLEP1/HLEP2), "bộ đèn chống nổ 80w". Tách bài riêng: "giá đèn chống cháy nổ 80w" (intent báo giá; bài bảng giá chung đã có, ID 3979); "đèn chống cháy nổ Philips" (intent theo hãng, Hasoco chiếm kết quả, chưa kiểm được hãng). Bỏ: "đèn chống cháy nổ 80w pha" lẻ, "đèn led nhà xưởng 80w" (lệch sang đèn thường).

## 4. Kiểm tra trùng chủ đề trên website

**TRÙNG BÀI CŨ ID 3935**, `/tu-van/den-led-chong-chay-no-80w/`, tiêu đề "TOP 3 đèn LED chống cháy nổ 80w chất lượng nhất", đăng 22/04/2020, sửa lần cuối 22/12/2023, đang công khai (đọc qua REST API 15/12/2026, khoảng 750 từ). Đề xuất: viết lại 3935 bằng `--update 3935`. Website chưa có danh mục hay sản phẩm chống cháy nổ (danh mục 80W hiện có chỉ là đèn nhà xưởng thường: /den-led-nha-xuong-80w/). Bài cùng nhóm đã có: 3509 (là gì), 6121 (tiêu chuẩn), 3821 (highbay chống cháy nổ), 7308 (đèn tuýp), 4077 (40W).

Chia ý bài gốc 3935:

| Nhóm | Ý trong bài gốc | Xử lý |
|---|---|---|
| Giữ | Giá phụ thuộc linh kiện: chip cao cấp (Cree, Nichia, Osram, Bridgelux) so với Epistar, nguồn Meanwell hoặc Done | Đưa vào H3 chọn dạng đèn và linh kiện, một chỗ duy nhất |
| Giữ | Cấu trúc mỗi model: thông số, giá, điểm mạnh, điểm hạn chế | Đoạn từng model (viết lại thành 2-3 câu, thông số dồn bảng) |
| Giữ | Lưu ý trọng lượng lớn, cần thợ có kinh nghiệm lắp | Đưa vào H3 lỗi hay gặp và lắp đặt |
| Giữ | Khu dùng: kho xăng dầu, nhà máy hóa chất, nhà máy điện | Đưa vào H3 chọn theo khu lắp và kết bài |
| Bỏ vì sai hoặc lỗi thời | Giá 2023 (5.125.000-5.550.000 đ; 1.750.000 đ; 1.500.000 đ) | Giá mới lấy từ trang hãng, kèm ngày |
| Bỏ vì sai hoặc lỗi thời | Mục Philips 80W và Rạng Đông 80W (Exd IIC T6, IP65, tuổi thọ 50.000 và 34.000 h, "ISO, CE, RoHS, IEC"): không có nguồn hãng; trang Rạng Đông chỉ ghi bộ chống nổ 20W và 40W, không có 80W | Bỏ cả hai mục |
| Bỏ vì sai hoặc lỗi thời | "chất lượng nhất", "tốt nhất", "tiết kiệm điện năng tối ưu", "đảm bảo an toàn" không kèm dẫn chứng (Knowledge mục 5) | Thay bằng thông số |
| Bỏ vì sai hoặc lỗi thời | Thông số HALEDCO cũ: tuổi thọ 65.000 h, Ra 85, chứng nhận "ISO, CE, RoHS, IEC", "IECEx" | Chỉ dùng số trên trang HALEDCO hiện hành (HLEP1-80w, HLEP2-80) |
| Bỏ vì sai hoặc lỗi thời | Hotline 0967569588; "Top 3" không nêu model | Thay bằng CTA hiện hành (Knowledge mục 1) |
| Bỏ vì ngoài phạm vi | Câu "chỉ chiếu sáng trong nhà" của Rạng Đông, mục "Xem thêm công suất khác" kiểu liên kết nội dung | Bỏ |

## 5. Kiểm tra phạm vi

Thuộc phạm vi (chiếu sáng khu công nghiệp có khí, hơi, bụi cháy nổ: kho xăng dầu, hóa chất, phòng sơn, trạm bơm, nhà máy điện). Không có ý lệch phạm vi trong 4 model đã chọn.

## Mẫu đang lên Google và kiểm nhà sản xuất (15/12/2026)

Đã mở trang hãng: 4 mẫu qua (có website của chính hãng, thông số 80W):

| Mẫu | Trang hãng | Ghi nhận |
|---|---|---|
| HALEDCO HLEP1-80w | haledco.com/den-led/den-led-chong-chay-no/hlep1-80w.html | 80W, 165-265 VAC, PF > 0,95, 10.400 lm, IP66, Ra 85, góc 120 độ, D290 x H130 mm, vỏ hợp kim nhôm, Ex de II CT6 Gb (viết đúng như trang), Zone 1 và 2, bảo hành 2 năm, giá lẻ đề xuất 2.455.860-4.465.200 đ; HLB phân phối HALEDCO, không link sang trang này |
| HALEDCO HLEP2-80 | haledco.com/den-led/den-led-chong-chay-no/hlep2-80.html | 80W, 85-265 VAC, 10.400 lm, IP66, Ra > 70, góc 120 độ, Dia 270 x H 170 mm, Ex de II CT6 Gb, bảo hành 2 năm, giá lẻ đề xuất 2.264.625-4.117.500 đ; chip SMD > 130 lm/W theo trang |
| Potech OHBF8231-80 | potech.com.vn/san-pham/den-led-chong-chay-no-80w/ | highbay 80W, 9.600 lm, IP66, Ex d IIC T6, WF2, 100-305 V, góc 140 độ, Ø230 x 314 mm, 6,4 kg, hiệu suất phát quang ≥ 120 lm/W, PF > 0,95, môi trường -30 đến +50 độ C, tuổi thọ 50.000 h, tiêu chuẩn GB3836.1, GB3836.2; giá niêm yết 100 đồng là placeholder nên không dùng |
| Paragon BZD130-80 | paragon.com.vn/shop/den-phong-chong-no-hieu-eew-kieu-hibay-80w/ | 80W, PF ≥ 0,95, IP66, CRI > 75, 5500K, 260 x 250 mm, vỏ nhôm đúc, Ex db IIC T5 Gb và Ex tb IIIC T95°C Db (có cả cấp bảo vệ cho bụi), điện áp trang ghi hai dải (AC180-264 và AC90-264, không nêu); trang hãng không ghi quang thông, giá, bảo hành (quang thông 8.000 lm ở trang đại lý, không dùng) |

Chưa đưa vào danh sách (không đủ nguồn nhà sản xuất): Hasoco HSEP 80W (hasoco.vn: Ex demb IIC T6 Gb, 10.400 lm, IP66, bảo hành 3 năm nhưng trang không ghi nhà sản xuất; mẫu GYD620-80 của Hasoco ghi "nhà phân phối, sản phẩm nhập khẩu"), MPE LEPL-80 (80W, 10.400 lm, IP67 theo đại lý; trang mpe.com.vn không mở được mục chống nổ, đã thử 6 URL), TKD EXP 80W (led247, đại lý), DHtech (trang thẻ, không có model 80W xác định), Elmall, Lightsviet, Hoàng Phát, An Lạc Phát, Kim Quang (đại lý), BAT95T1-80 (thẻ Hasoco). Duhal và Rạng Đông không có đèn chống nổ 80W trên trang hãng (Duhal: 40W, 50W, 54W, 72W, 100W; Rạng Đông: 20W, 40W).

Điểm đáng nói cho người đọc: bốn mẫu cùng ở mức 9.600-10.400 lm nhưng khác dạng đèn (highbay tròn, đèn tròn dẹt), khác nhãn Ex (Ex de, Ex d, Ex db kèm nhãn bụi), khác dải điện áp và có mẫu không ghi quang thông; bài giúp người đọc đối chiếu cùng bộ tiêu chí.

Văn bản lưu ở `nghien_cuu/Bai_den-chong-chay-no-80w/serp/` (8 trang sản phẩm của lượt truy vấn chính, vì SERP không có bài blog; thegioidien.com chỉ lưu 31 từ do trang chặn).
