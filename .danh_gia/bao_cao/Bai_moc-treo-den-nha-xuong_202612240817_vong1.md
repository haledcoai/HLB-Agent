# ĐÁNH GIÁ: bai_viet/Bai_moc-treo-den-nha-xuong.md

Kết luận: CẦN SỬA. Tổng điểm: 88/100. Điểm chờ người dùng: 0. Điểm tính ngưỡng: 88/100 (cần từ 95). Vòng: 1
Kết luận: CAN_SUA (điểm 88/100, điểm tính ngưỡng 88/100, cần từ 95; lỗi bắt buộc 2; vòng 1)

| Tiêu chí | Điểm | Nhận xét ngắn |
|---|---|---|
| Đáp ứng search intent | 15/15 | Sapo vào thẳng hiểu lầm "M8 là cỡ ren, không phải tải", trả lời đúng điều title hỏi |
| Chính xác dữ liệu và nguồn | 19/25 | Cân nặng B3, DIN 580, giá ty ren đều khớp nguồn; còn 1 câu không nguồn, làm tròn xuống, giá móc một nguồn yếu, trùng ý bài xích |
| Chuyên môn và EEAT | 14/15 | Có điểm sâu (tải DIN 580, cân nặng thật, xà gồ mỏng); ngưỡng 4 kg/6 kg thiếu lý do |
| Thương hiệu và tuân thủ | 15/15 | Không nhắc haledco.com, hotline đúng, CTA đúng dịch vụ |
| Giọng văn | 12/15 | Một câu lộ hậu trường ở mục giá; ý "nhãn tải" lặp 3 chỗ |
| Cấu trúc và SEO | 13/15 | Heading khớp outline, link 200; 2 câu kết H2 rỗng, 2 chỗ ảnh ghi điều không nhìn thấy |

## Checklist (mục đạt / mục áp dụng)
- Intent: 7/7
- Dữ liệu: 6/10, chưa đạt D3, D4, D9, D13 (D6, D7, D12 không áp dụng)
- EEAT: 3/4, chưa đạt E1
- Thương hiệu: 4/4 (T2, T4, T6, T8, T9 không áp dụng)
- Giọng văn: 9/11, chưa đạt G2, G10
- Cấu trúc và SEO: 11/13, chưa đạt S7, S12

Rà riêng theo yêu cầu: S13 title Đạt (title 1 outline đã duyệt, có M8/M10/M12 và câu hỏi thật, bài trả lời đúng). I6 sapo Đạt: (a) câu đầu vào thẳng điều người mua hay hiểu sai; (b) có cách chọn dùng được (cân nặng thật x hệ số, chọn tải lớn hơn) kèm điều kiện xà gồ; (c) không mục lục, không giới thiệu HLB; (d) đổi sang "xích treo đèn" thì câu "ghi M8, M10 chỉ cho biết đường kính ren" không còn đúng. G10 Chưa đạt: 1 câu (dòng 114), xem mục 1.

## 1. Lỗi bắt buộc sửa
- [D9, dòng 32, cuối H2 "Móc treo đèn nhà xưởng gồm những loại nào"] "Bốn kiểu móc đều có đủ cỡ ren từ M8 đến M18" không có nguồn (nguồn giá chỉ liệt kê cỡ M8-M18 cho móc/ty nói chung, không nói từng kiểu đủ cỡ; móc đế chữ thập M18 chưa thấy nguồn nào). Sửa: thay cả câu bằng "Cả bốn kiểu đều được gọi theo cỡ ren M8, M10, M12, nhưng cỡ ren trả lời một câu hỏi khác với câu hỏi móc chịu được bao nhiêu kg."
- [G10, dòng 114, H2 "Giá móc treo đèn nhà xưởng theo cỡ và vật liệu"] Câu "Bảng móc chưa tách theo vật liệu; móc inox và móc nhúng nóng thường ở mức cao hơn." nói về chính bảng trong bài (phép thử a), lộ chỗ thiếu dữ liệu, vế sau không có nguồn. Sửa: thay bằng "Khi hỏi giá móc inox 304 hay mạ kẽm nhúng nóng, đề nghị nhà bán ghi rõ mác vật liệu và tải làm việc trên báo giá để so đúng loại." Giữ câu "Giá ty ren chưa gồm VAT 10%..." và câu "Giá thực tế nằm giữa hai mức...".

## 2. Nên sửa để bài tốt hơn (agent chính tự sửa)
- [D4, bảng dòng 52-56 và dòng 58] Tải tối thiểu là mức tối thiểu nhưng bị làm tròn xuống: 2,2 x 1,65 = 3,63 ghi 3,6; 3,3 x 1,65 = 5,445 ghi 5,4; 8,8 x 1,65 = 14,52 ghi 14,5 (đã tính lại bằng Python). Gợi ý: B3-50 3,7 kg; B3-100 5,5 kg; B3-250 14,6 kg (B3-150 10,6 và B3-200 13,2 giữ). Dòng 58 sửa thành "tải tối thiểu chỉ 14,6 kg ... gấp gần 10 lần" (140/14,6 = 9,6, vẫn đúng). (-1 ở tiêu chí Dữ liệu)
- [D3, dòng 105-112] Giá móc chỉ dựa một trang tư vấn có dấu hiệu không tin cậy: chính trang đó ghi M16 trùng giá M8 (đã bỏ đúng) và gọi M16, M18 là "ty treo", không phải móc; dòng M18 30.999-31.000 vì thế chưa chắc là giá móc. Câu "Ty ren (thanh ren) bán riêng theo cây dài 2 m" bỏ sót quy cách 3 m mà nguồn có. Gợi ý: bỏ dòng M18 khỏi bảng; câu dòng 105 sửa thành "Móc treo đèn nhà xưởng cỡ M8 đến M12 có giá khoảng 9.000-17.000 đồng một cái, rất nhỏ so với giá một bộ đèn. Ty ren (thanh ren) bán riêng theo cây dài 2 m hoặc 3 m để cắt ngắn theo chiều cao treo, không thay được móc." Cập nhật phần C mục 2 và 8(c). (-1 ở tiêu chí Dữ liệu)
- [D13, dòng 54, 60, 97 và FAQ 1 dòng 135-137] Trùng ý với `Bai_xich-treo-den`: bài xích đã dùng đúng ví dụ B3-150 6,4 kg x 1,1 x 1,5 = 10,56 kg (bài xích dòng 49-64), bài này lại lấy B3-150 làm ví dụ nhấn ở dòng 60 và ví dụ thử tải dòng 97; FAQ "Có dùng lại móc cũ..." cùng khung với FAQ "dùng lại xích cũ" của bài xích (không gỉ, không méo, đèn mới nặng hơn thì tính lại). Gợi ý: dòng 97 đổi ví dụ thử tải sang B3-200 (13,2 kg) hoặc B3-250 (14,6 kg sau khi sửa làm tròn); FAQ 1 đổi sang ý riêng của móc: đèn cũ (cao áp, huỳnh quang) thường treo bằng móc hoặc ty cỡ khác, nên trước tiên kiểm cỡ ren của móc, ty cũ có vặn vừa giá treo đèn mới không, rồi mới xét gỉ, méo và nhãn tải; không vừa ren thì thay móc, không bẻ hay doa ren cho vừa. Không đổi bảng 5 model (bảng cân nặng là dữ liệu cùng model, được phép). (-1 ở tiêu chí Dữ liệu)
- [D9, dòng 97 và dòng 145] Hai con số kinh nghiệm không có căn cứ: "trong ít nhất 30 phút" (thử tải) và ngưỡng "Đèn dưới 4 kg ... có thể bỏ qua" dây cáp phụ (khuyên bỏ một lớp an toàn mà không có nguồn). Gợi ý: dòng 97 bỏ "trong ít nhất 30 phút", viết "treo vật nặng bằng mức đã tính ở bảng trên (ví dụ 13,2 kg cho đèn B3-200), để yên một lúc rồi nhìn ren, móc và điểm bắt có biến dạng hay lỏng không"; dòng 145 câu cuối đổi thành điều kiện không số: "Đèn nhẹ treo bằng móc kín hoặc bu lông mắt, ở khu vực không có người làm việc hay hàng hóa bên dưới, thì có thể bỏ qua." Phần C mục 8(a) bỏ hai ý đã sửa, giữ hỏi hệ số 1,65. (-1 ở tiêu chí Dữ liệu)
- [E1, dòng 60, dòng 129] Ngưỡng chọn kiểu móc "dưới 4 kg dùng móc chữ J", "đèn từ 6 kg dùng bu lông mắt" không có lý do, lại mâu thuẫn với dòng 58 (móc M8 đã dư tải gần 10 lần cho đèn nặng nhất); khoảng 4-6 kg (B3-120 nặng 5,5 kg theo trang sản phẩm) bị bỏ trống, dòng 60 không nhắc B3-250. Gợi ý: nêu lý do theo kiểu miệng móc, không theo tải: dòng 60 viết "Đèn dưới 4 kg như B3-50, B3-100 dùng được móc chữ J có nhãn tải. Đèn nặng hơn, từ B3-150 đến B3-250, nên dùng bu lông mắt hoặc móc kín: khi xưởng rung hay có gió quạt, xích có thể trượt khỏi miệng móc hở, và đèn càng nặng thì rơi càng nguy hiểm." Kết bài dòng 129 đổi "đèn từ 6 kg như B3-150" thành "đèn trên 4 kg như B3-150" cho khớp, không bỏ trống khoảng giữa. Giữ link danh mục 150W, 200W ở dòng 60. (-1 ở tiêu chí EEAT)
- [G2, dòng 42, 116, 122; dòng 17, 68, 80] Ý "chỉ mua móc có nhãn tải" lặp 3 chỗ: dòng 42 (giữ, đúng phạm vi H3 tải), dòng 116 vế "nên đừng tiết kiệm ở móc không có nhãn tải" (xóa vế này), bullet dòng 122 "Mua móc chỉ có cỡ ren, không có nhãn tải" (xóa, outline ghi mục Lỗi hay gặp chỉ nêu lỗi chưa nêu ở trên). Bảng ý phần C thêm dòng "Chỉ tin tải ghi trên nhãn | nhãn tải; catalogue | Cỡ ren, loại móc và tải làm việc". Thêm: ba đoạn mở cùng khuôn "Móc đủ tải..." (dòng 17, 68, 80); đổi dòng 68 thành "Móc gỉ thì tải thực giảm dần theo năm, nên vật liệu chọn theo độ ẩm và hóa chất trong xưởng." và dòng 80 thành "Điểm bắt yếu thì móc tốt đến đâu đèn vẫn rơi, và cách bắt đổi theo kết cấu trần:". (-1 ở tiêu chí Giọng văn)
- [S12, dòng 101 và dòng 125] Câu kết H2 rỗng. Dòng 101 "Bộ móc qua thử tải rồi, chi phí cho nó là bao nhiêu?" không có thông tin; gợi ý: "Trong bộ treo một đèn gồm móc, ty hoặc xích và khóa nối, móc là món rẻ nhất, giá tính theo cỡ ren." Dòng 125 "Tránh được các lỗi này là đã chọn và lắp móc đủ chắc cho phần lớn xưởng." khái quát chung; gợi ý: "Sau khi chọn đúng tải, ba điều cần soi thêm là miệng móc khớp tai treo, mối hàn sạch và điểm treo tránh xa vùng va đập." (sửa sau khi đã xóa bullet nhãn tải, đối chiếu đúng 3 mục còn lại). (-1 ở tiêu chí Cấu trúc và SEO)
- [S7, dòng 30 và dòng 62] Nội dung, alt ảnh ghi điều không nhìn thấy: dòng 30 ghi vật liệu "inox" (ảnh không xác nhận được mác vật liệu); dòng 62 ghi "nặng 6,4 kg, cần móc có tải làm việc ghi rõ". Gợi ý: dòng 30 "[ẢNH: Móc có ống nối ren ở đầu dùng treo đèn highbay | alt: Móc treo đèn highbay có ống nối ren ở đầu | tên file: moc-ong-noi-ren-treo-highbay.jpg]"; dòng 62 "[ẢNH: Đèn LED nhà xưởng B3-150 nhìn thấy giá treo trên thân đèn | alt: Đèn LED nhà xưởng highbay B3-150 và giá treo | tên file: den-highbay-b3-150-gia-treo.jpg]". Cập nhật tên file ở phần C mục 5. (-1 ở tiêu chí Cấu trúc và SEO)

## 2b. Cần người dùng quyết định (không tự sửa)
- [CTA dòng 131, phần C mục 1] HLB có bán móc, ty treo kèm đèn highbay không (câu hỏi 2 outline, thông tin nội bộ). Các phương án: a) có bán: thêm một câu vào CTA và giá móc của HLB vào bảng giá / b) không bán: giữ như hiện tại (chỉ tư vấn cách chọn). (0 điểm, đã ghi ở phần C, không trừ)
- [Bai_xich-treo-den, H2 "Móc, khóa nối và điểm treo trên xà gồ"] Trùng phần bắt móc và móc hở/chốt khóa của bài này (câu hỏi 1 outline). Các phương án: a) rút H2 đó trong bài xích còn 1-2 câu dẫn sang bài móc / b) giữ cả hai, chấp nhận trùng ý. (0 điểm, không trừ)

## 3. Kết quả kiểm tra cơ học
0 lỗi, 1 cảnh báo. Cảnh báo trùng câu chữ nội bộ: dòng 114 "giá thực tế nằm giữa hai mức tùy số lượng và thời điểm đặt hàng" (15 từ) giống Bai_choa-den-nha-xuong và 2 trang danh mục: là câu lưu ý giá bắt buộc, chấp nhận, không trừ. Trùng 10 từ với Bai_xich-treo-den dòng 17 (cụm "cân nặng thật ... hệ số"): tính chung vào vấn đề D13 ở mục 2. Không có LỖI để xác nhận, không có dương tính giả.

## 4. Chưa kiểm tra được
- Bu lông mắt M8 140 kg: lzfasteners không có dòng M8, chỉ có M10 230, M12 340, M16 700 (đã khớp); M8 theo bảng Ganter phần C ghi, chưa mở lại. M10 kéo 90 độ 115 kg đã mở trang Carlstahl, khớp.
- Không kiểm được giá móc ở nguồn thứ hai (phần C 8(c) đã ghi chỉ có một nguồn).

## 5. Điểm làm tốt
- Cân nặng 5 model B3 khớp đúng trang sản phẩm (đã mở lại cả 8 trang B3; dải 2,2-8,8 kg đúng cho cả dòng 50W-250W).
- Tách rõ giá móc và giá ty ren, sửa được lỗi bài cũ ghi giá ty ren thành giá móc; giá ty ren khớp nguồn, có ghi chưa VAT và vận chuyển.
- Phần bắt móc (xà gồ mỏng, bu lông nở, thạch cao) và lỗi móc không khớp tai treo là kinh nghiệm thi công dùng được ngay, bài top không có.
