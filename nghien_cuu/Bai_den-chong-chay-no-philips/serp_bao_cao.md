**Bước 1: Nghiên cứu SERP** (15/12/2026; Google Việt Nam qua SerpApi, truy vấn "đèn chống cháy nổ philips"; viết lại bài cũ ID 3865, đăng bằng `--update 3865`)

**Lưu ý trước khi duyệt:** (1) Top 8 không có bài blog nào: toàn trang sản phẩm, danh mục hoặc trang đại lý. (2) Website đã có bài đúng từ khóa này: ID 3865 (mục 4), đề xuất viết lại và giữ URL. (3) Phát hiện chính: phần lớn "đèn chống cháy nổ Philips" ở Việt Nam là bộ đèn hãng khác dùng bóng hoặc chip Philips, hoặc hàng ghi "OEM Philips"; đèn Philips ATEX chính hãng (Signify) có thật nhưng chỉ ở Zone 2 và 22. Bài cũ 3865 gán "chip COB Philips, chuẩn IECEx" cho 30W-200W không có hãng, model, nguồn: không giữ được.

## 1. Search intent

Chủ yếu là tìm mua đèn chống nổ gắn thương hiệu Philips: xem có loại nào, thông số, giá, mua ở đâu. Một phần nhỏ muốn biết đèn có thật sự là hàng Philips và có đạt chuẩn chống nổ không (snippet top 1 nhắc nhóm IIA, IIB, IIC và cấp T1-T5). Ý "mua" mạnh hơn ý "tìm hiểu".

## 2. Định dạng nội dung

Trong top 8 Google Việt Nam: 0 bài blog; 8/8 là trang sản phẩm, danh mục hoặc đại lý (denledphilips.com, hasoco.vn, elmall.vn, bongdenphilips.net, tselighting.com.vn, anlacphat.com, denchieusangled.vn, ledsaigon.vn). `python tools/danh_muc.py tim "đèn chống cháy nổ philips"` trả KHÔNG KHỚP (15/12/2026) và HLB chưa có đèn chống cháy nổ trong CSV, nên chưa chuyển danh mục được. Người dùng giao viết blog nên làm blog, góc "phân biệt hàng chính hãng, hàng dùng linh kiện Philips và hàng OEM" là khoảng trống mà trang sản phẩm không làm. Một trang top (tselighting, Pacific LED gen4 WT472C) xếp vào "đèn chống cháy nổ" nhưng chỉ ghi IP66, không có nhãn Ex.

## 3. Gộp hay tách

Giữ trong bài (cùng SERP): "đèn chống nổ philips", "đèn led chống cháy nổ philips", "bộ đèn chống nổ philips", "philips atex". Tách bài riêng: "giá đèn chống cháy nổ" (đã có bài bảng giá 3979), "đèn highbay Philips" (bài 5858 và 2621 đã có), "bóng đèn cao áp Philips" (loại bóng khác hẳn). Bỏ: "đèn pha OEM Philips" (hàng thương mại, không có thông số xác minh).

## 4. Kiểm tra trùng chủ đề trên website

**TRÙNG BÀI CŨ ID 3865**, `/tu-van/den-chong-chay-no-philips/`, tiêu đề "TOP 7 đèn chống cháy nổ Philips bán chạy nhất 2024 - Báo giá chi tiết", sửa lần cuối 14/12/2023, đang công khai (REST API 15/12/2026, khoảng 1.600 từ). Đề xuất: viết lại bằng `--update 3865`. Website chưa có danh mục hay sản phẩm chống cháy nổ. Bài cùng nhóm đã có: 3509 (là gì), 3979 (bảng giá), 4077 (40W), 4069 (20W), 4082 (50W), 7308 (đèn tuýp), 2621 (đèn nhà xưởng Philips), 2015 (chip LED Philips).

Chia ý bài gốc 3865:

| Nhóm | Ý trong bài gốc | Xử lý |
|---|---|---|
| Giữ | Khu dùng: trạm xăng, kho xăng dầu, hóa chất, chế biến gỗ | Đưa vào H2 chọn theo khu lắp |
| Giữ | Chia theo dạng: đèn pha, bộ tuýp 1,2 m, đèn huỳnh quang chống nổ, đèn cao áp | Đưa vào nhóm hàng dùng linh kiện Philips |
| Giữ | Đèn chống nổ đắt hơn đèn huỳnh quang cùng công suất | Ý ngắn, ở chỗ giá |
| Bỏ vì sai hoặc lỗi thời | Bảng 30W-200W "chip COB chính hãng Philips, IECEx", quang thông, 130 lm/W, không hãng, không model; có dòng 50W ghi 13.000 lm/W, "-100 độ C"; giá 2023 (1,15-4,1 triệu) | Chỉ dùng thông số có model và nguồn Signify |
| Bỏ vì sai hoặc lỗi thời | "Tiết kiệm 70%", "tuổi thọ cao", "chất lượng vượt trội", "bán chạy nhất", "RoHS, CE, IECEx" không kèm hồ sơ | Bỏ (Knowledge mục 5) |
| Bỏ vì sai hoặc lỗi thời | Hotline 0967569588 cũ; "Top 7" không model | CTA hiện hành (Knowledge mục 1) |
| Bỏ vì ngoài phạm vi | Link bài "nơi bán tại Đà Nẵng, Hà Nội", bài "99+ đèn chống nổ 2022" | Bỏ |

## 5. Kiểm tra phạm vi

Thuộc phạm vi (chiếu sáng khu công nghiệp có khí, hơi, bụi cháy nổ). Lưu ý thương hiệu: HLB phân phối Philips (đèn nhà xưởng thường, ví dụ BNX-100, không phải đèn chống nổ); bài phải nói đúng điều này, không gợi ý HLB có Philips chống nổ khi chưa xác nhận.

## Nguồn Philips đã kiểm (15/12/2026)

- Signify (trang sản phẩm toàn cầu 910925868707): Philips Pacific LED Gen5 WT492C 80S/840 PSD WB W5 L1800: 48,5 W, 8.000 lm, 165 lm/W, 4000 K, CRI >80, IP66, IK08, ATEX Zone 2 và 22, nhiệt độ môi trường -25 đến +45 độ C, dài 1.810 mm, 3,3 kg, L90 ở 50.000 h, DALI, bảo hành 5 năm.
- Brochure Philips ATEX 2/22 (Philips Lighting 2019-2020, file Signify): Philips chỉ làm đèn ATEX cho Zone 2 và 22, hai họ: GentleSpace gen3 ATEX 2/22 (BY480P/X, 13-34 klm, 155 lm/W, L80 100.000 h, thay HPI 250/400 W) và Pacific LED gen4 ATEX 2/22 (2.300-8.000 lm, trên 140 lm/W, L70B50 70.000 h, Ta -30 đến +45 độ C, bản 8K tối đa +35 độ C). Brochure GentleSpace gen4 nêu có tùy chọn ATEX 2/22.
- Chưa tìm thấy: trang tiếng Việt, giá và nhà phân phối chính thức tại Việt Nam cho đèn Philips ATEX.
- Nhóm dùng linh kiện Philips (trang đại lý, không phải Philips): bộ HTExd120 dùng bóng LED 1m2 Philips 20W (nhóm IIA, IIB, Zone 1, 2); BCD400 dùng bóng cao áp Philips HPI-Plus 400 (Exd II BT3); Zalaa 250W ghi "chip SMD Philips", Exd IIC T6, IP66; đại lý Elmall ghi "OEM Philips" 150W, 200W không thông số; Hasoco ghi dòng "Philips HSEP1-20 đến 80" (không rõ hãng sản xuất).

Văn bản lưu ở `nghien_cuu/Bai_den-chong-chay-no-philips/serp/` (7 trang sản phẩm, vì SERP không có bài blog).
