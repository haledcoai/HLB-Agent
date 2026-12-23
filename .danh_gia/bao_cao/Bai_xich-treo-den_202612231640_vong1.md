# ĐÁNH GIÁ: bai_viet/Bai_xich-treo-den.md

Kết luận: CẦN SỬA. Tổng điểm: 81/100. Điểm chờ người dùng: 1. Điểm tính ngưỡng: 82/100 (cần từ 95). Vòng: 1
Kết luận: CAN_SUA (điểm 81/100, điểm tính ngưỡng 82/100, cần từ 95; lỗi bắt buộc 3; vòng 1)

| Tiêu chí | Điểm | Nhận xét ngắn |
|---|---|---|
| Đáp ứng search intent | 15/15 | Sapo vào thẳng câu trả lời, phương án phổ biến (mạ kẽm, xưởng khô) đi trước |
| Chính xác dữ liệu và nguồn | 15/25 | Cân nặng 6 model, phép tính đúng; nhưng ngưỡng cỡ xích theo kg không có nguồn, độ cao lắp áp theo công suất sai trang sản phẩm |
| Chuyên môn và EEAT | 15/15 | Ví dụ tính tải, treo hai điểm, công thức chiều dài trừ thân đèn: bài top không có |
| Thương hiệu và tuân thủ | 15/15 | Vai trò HLB đúng, hotline đúng, không nhắc haledco.com trong bài |
| Giọng văn | 9/15 | Một câu lộ hậu trường, thuật ngữ giải thích muộn, câu báo nguồn, an toàn lặp, định dạng giá |
| Cấu trúc và SEO | 12/15 | Heading khớp outline; mô tả ảnh chưa khớp đoạn, phần C thiếu URL nguồn giá; slug cũ chờ người dùng (-1) |

## Checklist (mục đạt / mục áp dụng)
- Intent: 7/7
- Dữ liệu: 6/9, chưa đạt D1, D9 (3 vấn đề), D13 (D5, D6, D7, D12 không áp dụng)
- EEAT: 4/4
- Thương hiệu: 4/4 (T2, T4, T6, T8, T9 không áp dụng)
- Giọng văn: 6/11, chưa đạt G2, G3, G5, G10, G11
- Cấu trúc và SEO: 9/12, chưa đạt S4 (slug, 2b), S7, S10; S11 không áp dụng

## 1. Lỗi bắt buộc sửa

- [D9/D2, dòng 17 sapo, bảng dòng 49-58 (cột "Cỡ xích gợi ý" và câu dòng 58), dòng 129 kết bài] Ngưỡng "dưới 3 kg dùng 4 mm, 3-7 kg dùng 5 mm, trên 7 kg dùng 6 mm" và cột "Cỡ xích gợi ý" không có nguồn: phần C mục 2 tự ghi "mốc kinh nghiệm của người viết, không có nguồn số"; nguồn duy nhất (baobap.vn, serp/03 dòng 48) chỉ nói cỡ 4-6 mm dùng cho đèn "từ vài kg đến vài chục kg", tức không chia ngưỡng theo kg. Câu "theo kinh nghiệm thi công" trình bày một khuyến nghị kỹ thuật bịa như kinh nghiệm thật. Sapo (6-8 kg dùng 5-6 mm) và kết bài (từ 6 kg dùng 5-6 mm) còn lệch với bảng (3-7 kg dùng 5 mm) và bỏ trống khoảng 3-6 kg. Sửa (viết lại phần bị lỗi):
  - Bảng dòng 49-56: bỏ cột "Cỡ xích gợi ý", thay bằng cột "Tải cần chọn (ước tính, x1,65)": B7-100 2,8 kg; B7-150 3,3 kg; B7-200 4,3 kg; B3-100 5,4 kg; B3-150 10,6 kg; B3-200 13,2 kg (đã tính bằng Python: cân nặng x 1,1 x 1,5).
  - Dòng 58 thay bằng: "Hệ số 1,65 là cộng 10% phụ kiện và nhân 1,5 cho rung, cách tính ở phần sau. Cỡ 4-6 mm thường dùng cho đèn highbay; bạn chọn cỡ có tải làm việc ghi trên nhãn hoặc bảng của nhà cung cấp từ con số ở cột cuối trở lên."
  - Sapo dòng 17 viết lại, ví dụ: "Xích treo đèn cho highbay 100W-200W thường là cỡ 4-6 mm, nhưng cỡ cụ thể phải chọn theo cân nặng thật của đèn, không theo công suất. Cùng 150W, có mẫu nặng 2 kg và có mẫu nặng 6,4 kg. Bạn lấy cân nặng nhân khoảng 1,65 rồi chọn xích có tải làm việc từ mức đó trở lên; chất liệu và móc treo là hai chỗ còn lại dễ chọn sai." (khoảng 60 từ)
  - Kết bài dòng 129: thay câu "Cỡ xích theo cân nặng thật của đèn: dưới 3 kg dùng 4 mm, từ 6 kg trở lên dùng 5-6 mm." bằng "Cỡ xích chọn theo cân nặng thật của đèn nhân hệ số an toàn, đối chiếu với tải làm việc trên nhãn xích, không theo số W."
  - Phần C mục 2 và 8(b): bỏ dòng về cột cỡ xích gợi ý.

- [D1, dòng 77, H2 Chọn chiều dài xích theo độ cao trần] "Độ cao đáy đèn lấy theo công suất" và "Trần 8 m chỉ hợp loại 100W trở xuống, không treo được đèn 150W trở lên đúng độ cao" áp thông số của vài model cho cả mức công suất và trái nguồn: trang B3-100 ghi 5-6 m còn B7-100 ghi 6-8 m (cùng 100W khác nhau); trang B7-150 ghi xưởng cao khoảng 8-10 m, nên trần 8 m vẫn trong dải của B7-150; trang chỉ ghi "không gian nhà xưởng với độ cao khoảng ...", không nói đó là độ cao đáy đèn. Sửa: thay cả đoạn dòng 77 bằng "Độ cao lắp khác nhau theo từng model, kể cả cùng công suất: B7-100 hợp xưởng cao khoảng 6-8 m, B3-100 khoảng 5-6 m, B7-150 và B3-150 khoảng 8-10 m, B7-200 khoảng 12-14 m. Bạn lấy độ cao lắp của đúng model đang dùng để đặt đáy đèn, rồi mới tính chiều dài xích." (đã mở 6 trang sản phẩm 23/12/2026). Câu "Trần 8 m chỉ hợp..." xóa hẳn.

- [G10 (a), dòng 62, H3 Ví dụ tính tải] Câu "Ví dụ dưới đây là ước tính để chọn xích cho B3-150, hệ số là giả định của người viết:" nói về chính người viết bài. Sửa: "Ví dụ dưới đây là ước tính để chọn xích cho B3-150, hai hệ số 1,1 và 1,5 là giả định thường dùng khi chưa có bảng tải của nhà cung cấp:" hoặc gọn hơn "Ví dụ ước tính cho B3-150, hai hệ số dưới đây là giả định:".

## 2. Nên sửa để bài tốt hơn (agent chính tự sửa)

- [D9, dòng 41] "Cỡ 2-4 mm dành cho vật nhẹ như đèn thoát hiểm" mâu thuẫn với bài HLB `Bai_day-xich-treo-den-exit.md` (H3 "Cỡ 1,2 đến 2 mm hợp đèn nặng bao nhiêu", kết bài 1,6-2 mm, đèn nặng 2-3 mm). Gợi ý: "Đèn thoát hiểm nhẹ hơn nhiều nên dùng xích cỡ nhỏ hơn, có cách chọn riêng trong bài [dây xích treo đèn exit](...)." Bỏ số 2-4 mm. (-1 ở tiêu chí Dữ liệu)

- [D13, H2 Chọn chất liệu dòng 29-33, H2 Móc dòng 92-96, H2 Lỗi hay gặp dòng 120-122, FAQ cáp thép dòng 137] Trùng ý với `Bai_day-xich-treo-den-exit.md`: cùng ba lựa chọn mạ kẽm khô / inox 304 ẩm, thực phẩm / inox 316 khi clo; cùng "móc đóng kín hoặc móc S bóp kín vì móc hở dễ tuột khi rung", "không treo vào trần thạch cao, tấm lợp, ống"; cùng ba lỗi xích hở mắt, cầu trục, quạt làm đung đưa; cùng "dây thừng, dây nhựa lão hóa dưới nhiệt, đứt không báo trước". Đổi "exit" sang "highbay" các đoạn này vẫn đúng nguyên. Gợi ý ý thay thế riêng cho highbay (không đổi từ đồng nghĩa): chất liệu nói thêm khác biệt mạ kẽm điện phân (lớp mỏng, hợp xưởng khô) với mạ kẽm nhúng nóng (lớp dày, chịu ẩm tốt hơn) vì đèn highbay nặng treo lâu năm; lỗi hay gặp thay một gạch bằng lỗi riêng của highbay như để dây cấp điện căng, gánh một phần tải khi đèn đung đưa (dây điện phải để chùng, không chịu lực); FAQ cáp thép giữ ý cáp đủ tải nhưng bỏ câu dây thừng lặp bài exit, thay bằng điều kiện riêng cho đèn nặng (ví dụ đèn trên 5 kg cáp cần khóa kẹp hai đầu và không gập gấp). (-1 ở tiêu chí Dữ liệu)

- [D9, dòng 96 và dòng 112] "điểm chôn sẵn trong bê tông như bu lông nở": bu lông nở là neo khoan sau, không phải chôn sẵn. "giấy chứng nhận vật liệu (CO, CQ)": CO là chứng nhận xuất xứ, không phải chứng nhận vật liệu. Gợi ý: "điểm neo trong bê tông như bu lông nở hoặc bản mã chôn sẵn"; "yêu cầu giấy chứng nhận chất lượng (CQ) ghi rõ mác thép của lô xích, kèm chứng nhận xuất xứ (CO) nếu là hàng nhập". (-1 ở tiêu chí Dữ liệu)

- [G3, dòng 23, 58, 66 và dòng 69] "Tải làm việc" dùng từ dòng 23 nhưng tới dòng 69 mới giải thích. Gợi ý: chuyển câu "Tải làm việc là tải tối đa nhà sản xuất cho phép dùng thường xuyên, đã chia hệ số an toàn từ lực đứt." lên ngay sau câu dòng 23 ("bạn hỏi tải làm việc của từng phụ kiện..."), và xóa ở dòng 69. (-1 ở tiêu chí Giọng văn)

- [G11, dòng 137, FAQ Dùng cáp thép] "Trang sản phẩm B-series cũng nêu cả xích và cáp treo chịu lực cao." là câu báo nguồn kiểu "trang ghi". Gợi ý: xóa câu, hoặc viết "Đèn B-series cũng lắp được bằng xích hoặc cáp treo chịu lực cao." (-1 ở tiêu chí Giọng văn)

- [G2, dòng 145, FAQ Bao lâu nên kiểm tra] Câu "Đứng dưới đèn khi kiểm xích thì cần ngắt điện và có người giữ thang." lặp lưu ý an toàn đã có ở dòng 125 (giữ bản dòng 125, đúng chỗ thi công trên cao) và lập luận chưa đúng (đứng dưới đèn không phải lý do ngắt điện). Gợi ý: xóa câu; nếu muốn giữ thì "Khi kiểm, bạn làm như lúc lắp: ngắt điện đèn, dùng giàn giáo hoặc xe nâng người." (-1 ở tiêu chí Giọng văn)

- [G5, bảng dòng 104-108] Bảng giá ghi "nghìn đồng" với số lẻ "103,7" và làm tròn "38" (nguồn 38.250). Giá trong bảng ghi đủ tới đồng. Gợi ý: đổi tiêu đề cột thành "Giá một mét" và ghi "38.250-45.000 đồng", "53.000-59.000 đồng", "103.700-115.000 đồng". Câu dòng 110 giữ "khoảng 69-77 nghìn đồng", "135-150 nghìn đồng" (đã tính lại: 1,3 x 53.000 = 68.900; 1,3 x 59.000 = 76.700; 1,3 x 103.700 = 134.810; 1,3 x 115.000 = 149.500). (-1 ở tiêu chí Giọng văn)

- [S7, dòng 94 và dòng 47] Ảnh "Móc chữ J bắt vào giá treo" đặt ngay sau câu móc hở dễ tuột, trong khi móc chữ J thường là móc hở: người đọc dễ hiểu đây là cách khuyên dùng. Gợi ý: chuyển chỗ ảnh xuống sau câu "Đầu móc phía đèn bắt vào giá treo của thân đèn." và sửa nội dung ảnh, alt thành "Đầu móc bắt vào giá treo của đèn highbay, nhìn từ trên" (alt có "móc treo đèn highbay"), không khẳng định kiểu móc. Ảnh dòng 47: bỏ "model nặng 6,4 kg" khỏi phần nội dung ảnh vì ảnh không thấy được cân nặng. (-1 ở tiêu chí Cấu trúc và SEO)

- [S10, phần C mục 2 dòng 154] Nguồn giá xích ghi "bảng giá trên website vệ tinh HALEDCO (không link...)" nhưng không có URL, người duyệt không kiểm lại được. Phần C là ghi chú nội bộ, bài exit đã ghi URL ở phần C. Gợi ý: thêm URL trang đã đọc (lưu tại `nghien_cuu/Bai_xich-treo-den/serp/01-haledco.com.txt`), giữ quy tắc không nhắc trong phần B. (-1 ở tiêu chí Cấu trúc và SEO)

## 2b. Cần người dùng quyết định (không tự sửa)

- [Phần A dòng 8, slug] Slug `5-xich-treo-den-ban-chay-nhat` có 7 từ (chuẩn 3-6) và còn "5", "ban-chay-nhat" lệch nội dung (bài không còn là danh sách 5 loại bán chạy). Các phương án: (a) giữ slug cũ để `--update 2206` không đổi URL, không mất thứ hạng cũ; hạn chế: URL lệch nội dung, script cảnh báo mãi; (b) đổi sang `xich-treo-den` kèm chuyển hướng 301 từ URL cũ; hạn chế: phải cài 301 trong WordPress, thứ hạng có thể dao động vài tuần. (-1, đã tính vào điểm chờ người dùng)
- [Phần C mục 1, CTA dòng 131] HLB có bán xích, móc treo kèm đèn highbay không (câu hỏi 1 của outline, chưa có trả lời). Các phương án: (a) có bán: thêm một câu vào CTA và giá xích của HLB (cần người dùng cung cấp giá); (b) không bán: giữ CTA hiện tại chỉ tư vấn cỡ xích, cách treo. (-0, không trừ điểm, bài hiện không khẳng định HLB bán xích)

## 3. Kết quả kiểm tra cơ học

0 lỗi, 2 cảnh báo. Cảnh báo trùng câu 10 từ với DM_den-led-nha-xuong-240w dòng 45 ("đèn HLB phân phối, lắp ráp tại nhà máy HALEDCO"): cụm vai trò thương hiệu được phép lặp, dương tính giả, không trừ. Cảnh báo slug 7 từ: xếp ở 2b. Tự đọc title (S13: đúng SEO title 1 của outline, có chi tiết riêng "theo cân nặng đèn highbay": Đạt), sapo (I6: Đạt về hình thức a-d, nội dung ngưỡng kg xử lý ở lỗi bắt buộc 1), câu lộ hậu trường (G10: 1 câu dòng 62, đã ghi ở mục 1; dòng 75 "Con số 0,1 m là giả định" là ghi giả định hợp lệ; dòng 118 "chúng tôi gặp nhiều" là kinh nghiệm tư vấn, không bắt).

Đã đối chiếu: cân nặng, kích thước (Ø450xH280, Ø500xH800), độ cao lắp của B7-100, B7-150, B7-200, B3-100, B3-150, B3-200 trên 6 trang sản phẩm (23/12/2026): cân nặng và chiều cao khớp bài. Giá xích 3; 4,2; 6 mm khớp `serp/01-haledco.com.txt` dòng 45-47. Cỡ 4-6 mm và 2-4 mm (exit), cấm trần thạch cao khớp baobap.vn (serp/03 dòng 48, 49, 92). Phép tính kiểm bằng Python: 6,4 x 1,1 = 7,04; x 1,5 = 10,56; 1,7 x 1,65 = 2,805; 8 - 6,78 + 0,1 = 1,32; 10 - 9,3 + 0,1 = 0,8; giá 1,3 m đúng. Tỉ lệ 6,4/2 = 3,2 nên "chênh gấp ba lần" chấp nhận được.

## 4. Chưa kiểm tra được

- Tải làm việc thực tế của xích 4-6 mm: không mở được bảng tải của nhà sản xuất xích cỡ mm; vì vậy gợi ý sửa ở mục 1 bỏ ngưỡng kg thay vì sửa số.

## 5. Điểm làm tốt

- Ví dụ tính tải cho B3-150 và phân tích treo hai điểm (lệch vài milimét thì một sợi gánh gần hết tải) là điểm chuyên sâu bài top không có, giữ nguyên.
- Công thức chiều dài xích trừ chiều cao thân đèn kèm hai ví dụ B7-100, B3-150, câu nhắc đo lại chiều cao đèn khi nhận hàng: thực tế, dùng được ngay.
- Phép thử nam châm có giới hạn rõ (không phân biệt 304 với 201) và lời khuyên không tiết kiệm cỡ xích: đúng giọng kỹ sư tư vấn.
