## Dữ liệu cần dùng

Số dưới đây đọc ngày 23/12/2026. Số ghi "tra khi viết" mà không tra được nguồn thì bỏ, không placeholder.

| Số liệu | Nguồn | Đúng cho |
|---|---|---|
| Cân nặng B3-150: 6,4 kg; B7-150: 2 kg; BUFO4-150: 2 kg (mục "Cân nặng" trang sản phẩm) | https://denlednhaxuongcaocap.com/den-led-nha-xuong-150w/cao-cap-150w/b3-150/ ; .../b7-150/ ; .../bufo4-150/ | Từng model. Tra thêm 100W, 200W của B3, B7, B9, B11 (dòng 0 bài) bằng `loc_san_pham.py` rồi mở trang; chỉ ghi model đã đọc được cân nặng. BUFO4 đã 8 bài, không dùng làm ví dụ |
| Tải làm việc (WLL) hoặc lực đứt xích hàn thép mạ kẽm, inox cỡ 3, 4, 5, 6 mm | Catalogue nhà sản xuất xích (pewag, Pfeifer, Thiele, Capvina), tra khi viết. Một kết quả tìm được: xích đen DIN 766 4 mm lực đứt 8 kN, 5 mm 12,5 kN (trang Kramp, bị chặn, chưa đọc được) | Xích DIN 766 là xích băng tải và gầu nâng, pewag ghi không dùng để nâng hạ: chỉ dùng số làm tham chiếu nếu đọc được bảng của hãng, ghi rõ loại xích. Không tra được thì ví dụ tính dùng hệ số an toàn làm giả định "ước tính", không nêu tải cụ thể từng cỡ. Bài cũ ghi "8 mm treo 2-3,5 kg" sai thực tế, không dùng |
| Cỡ xích phổ biến cho đèn công nghiệp 4-6 mm; đèn exit 2-4 mm | https://baobap.vn/xich-treo-den-nha-xuong/ (đọc được) | Một đơn vị bán, không có số tải; dùng làm cỡ tham khảo, đối chiếu thêm một nguồn |
| Giá một mét: 3 mm 38.250-45.000 đ; 4,2 mm 53.000-59.000 đ; 6 mm 103.700-115.000 đ; 9,2 mm 121.000-141.000 đ (đã VAT) | Bảng giá trong trang haledco.com/tu-van/day-xich-treo-den-exit.html (website vệ tinh HALEDCO, SERP vị trí 2; không link, không nhắc) | Một đơn vị bán. Cần thêm ít nhất 2 nguồn (Shopee, capthepmienbac.com.vn, Giang Nam, Capvina báo giá) trước khi ghi "khoảng giá thị trường"; không đủ thì ghi theo từng cỡ là giá tham khảo từ nhiều đơn vị, hoặc bỏ cỡ chỉ có một nguồn |
| Chiều cao lắp đèn highbay theo công suất (100W, 150W, 200W) | Mục "Cách lắp và khoảng cách lắp đèn" trên trang sản phẩm B-series | Từng model; dùng cho ví dụ chiều dài xích. Phép tính kiểm bằng Python |

Trang chưa đọc được: kramp.com (chặn), shop.pewag.com (chuyển hướng), Shopee (trang động). capthepmienbac.com.vn lỗi mã hóa, chỉ đọc đầu trang. Baobap, Capvina, Chokimkhi, scck đọc được nhưng chỉ có mô tả chung, không có số tải.

## Link

**Link nội bộ trong bài mới (4 link):**
- Danh mục: "đèn LED nhà xưởng 150W" https://denlednhaxuongcaocap.com/den-led-nha-xuong-150w/ (H3 cân nặng đèn, câu dẫn bảng model); "đèn LED nhà xưởng 100W" https://denlednhaxuongcaocap.com/den-led-nha-xuong-100w/ (H2 kết bài, câu nói HLB tư vấn).
- Bài Tư vấn: "3 cách treo đèn nhà xưởng" https://denlednhaxuongcaocap.com/tu-van/3-cach-treo-den-nha-xuong/ (H2 móc và điểm treo, khi nhắc ty ren và giá treo là cách treo khác).
- Bài Tư vấn: "7 bước thi công đèn nhà xưởng" https://denlednhaxuongcaocap.com/tu-van/7-buoc-thi-cong-den-nha-xuong/ (H2 lỗi hay gặp, câu nhắc làm việc trên cao).
- Bài Tư vấn: "dây xích treo đèn exit" https://denlednhaxuongcaocap.com/tu-van/chon-day-xich-treo-den-exit/ (H2 chọn cỡ xích, một câu nói xích đèn exit có tải riêng).

**Link ngoài trong bài mới:** 0. Không link trang bán xích hay hãng xích.

**Link từ bài cũ về bài mới (3 bài, đề xuất):**
- https://denlednhaxuongcaocap.com/tu-van/3-cach-treo-den-nha-xuong/: mục 6.3 "Chọn xích treo đèn nhà xưởng và móc treo chịu lực tốt", anchor "chọn cỡ xích treo đèn nhà xưởng".
- https://denlednhaxuongcaocap.com/tu-van/chon-day-xich-treo-den-exit/: câu nói xích đèn exit không dùng cho đèn highbay, anchor "xích treo đèn highbay".
- https://denlednhaxuongcaocap.com/tu-van/7-buoc-thi-cong-den-nha-xuong/: bước lắp đèn, anchor "xích treo đèn nhà xưởng". Đọc bài cũ trước, bỏ nếu không có chỗ hợp.

## Lưu ý khi viết

- Slug giữ `5-xich-treo-den-ban-chay-nhat` (ID 2206, đăng bằng `--update 2206`). Tiêu đề, H1 theo SEO title người dùng chọn, bỏ chữ "bán chạy nhất", "A-Z" (không có dữ liệu bán chạy).
- Mở bài: câu đầu có "xích treo đèn", trả lời cỡ nào hợp đèn nặng khoảng 2-6 kg. Không giới thiệu HLB trước H2 đầu. Không giới thiệu đèn highbay là gì.
- Ví dụ tính tải (H3 Ví dụ tính tải): cân nặng đèn từ trang sản phẩm; hệ số an toàn là giả định người viết ghi "ước tính"; kiểm phép tính bằng Python. Treo một điểm thì xích chịu cả cân nặng, treo hai điểm thì chia nhưng chỉ khi hai sợi cùng dài và đèn có hai điểm bắt. Chỉ ghi điều trang sản phẩm xác nhận về điểm treo của đèn.
- Giá (H2 giá): viết theo nghìn đồng một mét, không gắn ngày trong bài; ngày và nguồn để phần C. "Hai mức thấp nhất và cao nhất" chỉ áp cho giá đèn từ website HLB, bài này không có giá đèn.
- Mỗi ý một chỗ: chất liệu chỉ ở H2 2; cỡ theo cân nặng chỉ ở H2 3; chiều dài chỉ ở H2 4; móc, điểm treo thạch cao chỉ ở H2 5; lỗi hay gặp chỉ gồm lỗi chưa có ở H2 1-6 (xích hở mắt, mắt giãn, đung đưa gần cầu trục hoặc quạt, dùng xích cũ không kiểm); FAQ không nhắc lại thân bài.
- Không gắn tiêu chuẩn DIN, TCVN cho xích treo đèn nếu không đọc được văn bản nêu đúng điều đó. Không viết "chống gỉ tuyệt đối", "99%", "cao cấp".
- Không nêu HLB là nơi bán xích nếu người dùng chưa trả lời câu hỏi 1 (outline mục 4). Tên "Đèn Led Nhà Xưởng Cao Cấp" cấm dùng như tên hãng.
- Đèn B-series: ghi "HLB phân phối, lắp ráp tại nhà máy HALEDCO"; không cần nhắc Graphene, TCPlus vì bài không nói tản nhiệt.

## Bài cũ (ID 2206)

Ý bỏ chi tiết và lý do:
- Mục 1.1 xích sắt 8 mm "treo 2-3,5 kg", "đèn 50W, đèn exit": số tải không nguồn, trái với thực tế (xích 8 mm nặng và đủ tải lớn hơn nhiều).
- Mục 1.3 "inox 304 chống gỉ 99%", "chống gỉ tuyệt đối", "cao cấp", "tính thẩm mỹ cao", "đạt DIN 763, 766, 5685": số không nguồn, quảng cáo, gắn tiêu chuẩn sai đối tượng (DIN 766 là xích băng tải).
- Mục 1.3 "treo đèn âm trần, đèn trang trí nhà ở": ngoài phạm vi.
- Mục 1.4 xích đèn sân khấu "3-20 kg", "khá cồng kềnh", "không dùng cho nhà xưởng": ngoài phạm vi, tải không nguồn.
- Mục 1.5 xích treo biển quảng cáo 1,2-2 mm, "dưới 20 kg": ngoài phạm vi, số không nguồn.
- Bảng giá bốn cột (Lazada, Sendo, Haledco.com, Denlednhaxuongcaocap.com): không nguồn, ghi giá của HLB cho xích không có dữ liệu; nhắc haledco.com cấm.
- Mục 3.1 giới thiệu Haledco, Denlednhaxuongcaocap.com "sản xuất xích, chất lượng vượt trội", Tân Đại Phát: không dữ liệu HLB, "vượt trội" bị cấm, nhắc đối thủ.
- Mục 3.2 nơi mua xích nhỏ trên Lazada, Sendo, Shopee: ngoài phạm vi, nhắc trang khác. Giữ riêng ý "xích sắt mạ inox bán giá inox" ở H2 giá.
- Bước 5 "kết nối điện cho toàn bộ đèn": ngoài chủ đề xích; bước 6 kiểm tra điện: ngoài chủ đề.
- Mục 5.1 chọn đèn theo CE, RoHS, ISO, "200 m2 cần 4-5 đèn 100W", chọn đèn theo mục đích: ngoài phạm vi, số không nguồn.
- Mục 5.2 "chọn xích cao cấp từ Denlednhaxuongcaocap.com": quảng cáo, tên bị cấm.
- Mục 5.3 "an toàn tuyệt đối", tránh nắng trực tiếp, đèn chống nổ: ngoài chủ đề xích.
- Câu kết "Trên đây là thông tin về 5 loại xích bán chạy", "chính hãng, chất lượng tốt nhất": hậu trường, văn mẫu, "tốt nhất" bị cấm.

Ảnh cũ bỏ (2 ảnh):
- 2210 (media): cuộn xích inox mắt xoắn kiểu trang sức và bốn kiểu mắt xích, không phải xích treo đèn nhà xưởng, có watermark.
- 2208 (media): công nhân dựng ống gió vải vàng trong xưởng, không thấy xích hay đèn treo, không hợp chủ đề.

## Chủ đề nên viết bài riêng

- Dây xích treo đèn exit: đã có nghiên cứu `Bai_day-xich-treo-den-exit`.
- Ty ren, giá treo, cáp thép cho đèn highbay: bài so sánh cách treo nếu `3-cach-treo-den-nha-xuong` không đủ chi tiết.
