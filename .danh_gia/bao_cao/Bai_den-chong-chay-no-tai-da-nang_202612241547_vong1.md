# ĐÁNH GIÁ: bai_viet/Bai_den-chong-chay-no-tai-da-nang.md

Kết luận: CẦN SỬA. Tổng điểm: 90/100. Điểm chờ người dùng: 0. Điểm tính ngưỡng: 90/100 (cần từ 95). Vòng: 1
Kết luận: CAN_SUA (điểm 90/100, điểm tính ngưỡng 90/100, cần từ 95; lỗi bắt buộc 1; vòng 1)

| Tiêu chí | Điểm | Nhận xét ngắn |
|---|---|---|
| Đáp ứng search intent | 13/15 | Đúng ý định "mua ở đâu", nhưng sapo không có gì riêng của Đà Nẵng, đổi sang Hà Nội vẫn đúng nguyên |
| Chính xác dữ liệu và nguồn | 22/25 | Chính sách HLB đúng nguyên văn Knowledge; còn gộp bụi với Zone 1/2 và nhóm IIA-IIC, câu gioăng chưa có nguồn, một ý trùng bài Philips |
| Chuyên môn và EEAT | 15/15 | Bộ 6 câu hỏi, bảng so báo giá, ba kênh mua là điểm riêng, bài top chưa có |
| Thương hiệu và tuân thủ | 14/15 | Vai trò HLB nói đúng, CTA đúng dịch vụ; link 100W ngầm hiểu là mẫu IP65 |
| Giọng văn | 12/15 | Mạch lạc, giọng tư vấn; còn câu lấp chỗ ở kết bài, FAQ lặp thân bài, vài câu sai ngữ pháp |
| Cấu trúc và SEO | 14/15 | Heading khớp outline, link 5 (đều 200), FAQ đúng chỗ; một câu kết H2 rỗng |

## Checklist (mục đạt / mục áp dụng)
- Intent: 6/7, chưa đạt I6
- Dữ liệu: 6/9, chưa đạt D9 (2 vấn đề), D13 (D1, D2, D3, D4, D12 không áp dụng: bài không nêu model, giá, phép tính)
- EEAT: 4/4
- Thương hiệu: 4/5, chưa đạt T8 (T2, T4, T6, T9 không áp dụng)
- Giọng văn: 8/11, chưa đạt G1, G2, G12 (G6 không áp dụng)
- Cấu trúc và SEO: 11/12, chưa đạt S12 (S14 không áp dụng)

## 1. Lỗi bắt buộc sửa

- [I6 (d), (e), sapo dòng 17] Sapo không có chi tiết nào riêng của Đà Nẵng: đổi "Đà Nẵng" thành "Hà Nội" thì cả 4 câu vẫn đúng nguyên (outline bài Hà Nội đang làm cũng có sapo "đòi chứng nhận Ex theo từng model"). Câu "Bài viết này giúp bạn chọn kênh mua, gửi sáu câu hỏi và so báo giá cùng điều kiện" chỉ nêu cách làm, chưa nêu lợi ích. Sửa: viết lại sapo, gắn rủi ro với việc mã Ex đặc thù ở Đà Nẵng thường phải đặt từ ngoài tỉnh (bảng dòng 25 đã nói), và nêu lợi ích. Gợi ý (79 từ, câu đầu khoảng 115 ký tự; chạy lại `kiem_tra_bai.py` để kiểm 40-80 từ):
  "Mua đèn chống cháy nổ tại Đà Nẵng, rủi ro lớn nhất là nhận đèn thiếu hồ sơ Ex đúng mã, nhất là mã đặt từ ngoài tỉnh. Hồ sơ Ex là chứng nhận đèn dùng được ở khu có hơi, khí, bụi cháy. Hãy chọn nhà bán theo hồ sơ từng mã, không theo giá. Sáu câu hỏi gửi trước khi chuyển tiền giúp bạn nhận đúng đèn có hồ sơ, dù mua tại chỗ hay đặt xa."
  (Vế "người xử lý bảo hành" đã có ở H2 Tiêu chí nên rút khỏi sapo để giữ dưới 80 từ.)

## 2. Nên sửa để bài tốt hơn (agent chính tự sửa)

- [D9, H2 "Câu hỏi nên hỏi nhà bán", câu 1 dòng 46 và câu 3 dòng 48] Câu 1 hỏi "hơi, khí hoặc bụi cháy" rồi chỉ cho chọn Zone 1 hay Zone 2, câu 3 chỉ nêu nhóm IIA, IIB, IIC. Zone 1/2 và nhóm II là cho khí (IEC 60079-10-1 trong `tieu_chuan_da_kiem.csv` ghi "phân vùng khí nguy hiểm"); khu bụi cháy phân vùng và nhóm khác. Câu 1 còn dài 40 từ. Gợi ý: câu 1 "**Khu lắp:** trong khu có hơi, khí hay bụi cháy gì, và hồ sơ phân vùng của cơ sở xếp khu vào vùng nào. Với khí, Zone 1 là khí có thể xuất hiện thỉnh thoảng khi vận hành bình thường, Zone 2 là chỉ xuất hiện hiếm và trong thời gian ngắn." Câu 3 thêm "với khu có khí" sau "nhóm IIA, IIB hay IIC"; không thêm mã vùng bụi khi chưa có nguồn trong `tieu_chuan_da_kiem.csv`. (-1 ở tiêu chí Dữ liệu)
- [D9, FAQ "Xưởng gần biển ở Đà Nẵng...", dòng 113] "hơi muối ăn mòn vỏ đèn và làm hỏng gioăng theo thời gian": ăn mòn vỏ, ốc vít kim loại là kiến thức chung, nhưng "làm hỏng gioăng" chưa có nguồn (phần C mục 2 cũng tự ghi chưa có nguồn; outline dặn tra không ra thì bỏ). Gợi ý: "Cần hỏi nhà bán thêm vật liệu vỏ, gioăng và ốc vít, vì hơi muối ăn mòn vỏ và ốc vít kim loại theo thời gian." và bỏ câu cuối lặp ý vật liệu vỏ, thay bằng "Hãng nào có kết quả thử nghiệm chống ăn mòn thì xin gửi kèm hồ sơ Ex." Giữ trả lời trong 40-80 từ. (-1 ở tiêu chí Dữ liệu)
- [D13, H2 "Lỗi hay gặp", đoạn "Thay bóng LED vào chụp cũ" dòng 81] Trùng ý bài `Bai_den-chong-chay-no-philips.md` dòng 170 ("bóng LED tuýp Philips không biến chụp huỳnh quang chống nổ cũ thành bộ đèn LED chống nổ, vì chụp được chứng nhận cùng bóng và driver ban đầu"). Giữ lỗi theo outline nhưng viết theo góc mua hàng của bài này: nhà bán chào bóng LED rời "lắp vừa chụp cũ" với giá rẻ hơn bộ đèn; cách nhận ra (báo giá chỉ ghi bóng, không ghi mã bộ đèn và số chứng nhận) và câu cần hỏi lại (chứng nhận có ghi đúng bóng này cho chụp đang dùng không). Bỏ câu giải thích chung đã có ở bài Philips. (-1 ở tiêu chí Dữ liệu)
- [T8, FAQ "Đèn nhà xưởng IP65 dùng được ở kho sơn không?", dòng 109] "Khu không có hơi, bụi cháy thì đèn IP65 vẫn hợp, ví dụ đèn LED nhà xưởng 100W" ngầm hiểu danh mục 100W là đèn IP65; trang danh mục (mở 24/12/2026) có cả IP40, IP54, IP65 (B7-100, B8-100, B9-100 IP40; Rạng Đông BD HB03L 290/100W IP65). Cũng không có lý do chọn 100W. Gợi ý: "Khu không có hơi, bụi cháy thì dùng đèn nhà xưởng thường, chọn cấp IP theo mức bụi và ẩm của khu, ví dụ các mẫu ở danh mục [đèn LED nhà xưởng 100W](...) có cả IP40, IP54 và IP65." (-1 ở tiêu chí Thương hiệu)
- [G1, kết bài dòng 101] "Dạng đèn cũng quyết định nơi mua, vì mỗi kênh có sẵn một số kiểu." là câu lấp chỗ, không có căn cứ, và hai link sau không nói kênh nào có kiểu nào. Gợi ý thay cả đoạn: "Trước khi hỏi nhà bán, chốt dạng đèn để báo giá cùng mã: khu cần đèn dạng máng thì xem [đèn chống cháy nổ 1m2](...), khu trần cao thì xem [đèn LED highbay chống cháy nổ](...)." (-1 ở tiêu chí Giọng văn)
- [G2, FAQ] FAQ 1 dòng 109 lặp lý do "IP65 không có nhãn Ex" đã nói ở dòng 79 (H2 Lỗi hay gặp giữ bản đầy đủ); FAQ 3 dòng 117 lặp "Hàng giao từ kho Hà Nội" của dòng 89 (H2 HLB giữ). Gợi ý: FAQ 1 mở "Không, nếu kho sơn được xác định là vùng nguy hiểm do hơi dung môi và bụi sơn. Khi đó cần đèn có nhãn Ex hợp nhóm khí và cấp T của dung môi, không chỉ đèn kín bụi nước." rồi giữ câu ai xác định vùng và câu khu không có hơi, bụi cháy (đã sửa theo mục T8). FAQ 3 bỏ "Hàng giao từ kho Hà Nội", giữ "HLB không có điểm bán tại Đà Nẵng" và hotline, kiểm lại trả lời từ 40 từ. Bảng ý phần C: thêm cụm "kho Hà Nội" đang nằm ở 2 H2. (-1 ở tiêu chí Giọng văn)
- [G12, các câu sai ngữ pháp] Chép nguyên câu kèm câu sửa:
  - Dòng 36: "đèn Ex hỏng ở khu nguy hiểm không tự thay được bằng người không có chuyên môn" -> "đèn Ex hỏng ở khu nguy hiểm phải do người có chuyên môn tháo lắp, xưởng không tự thay."
  - Dòng 109: "còn IP65 không có nhãn Ex" (IP65 là cấp bảo vệ, không phải đèn) -> đã xử lý trong câu sửa FAQ 1 ở mục G2.
  - Dòng 103: "Chúng tôi gợi ý loại đèn và danh sách hồ sơ cần xin nhà bán, liên hệ qua Zalo hoặc hotline 0967569588." (hai vế ghép bằng dấu phẩy, vế sau không chủ ngữ) -> "Chúng tôi gợi ý loại đèn và danh sách hồ sơ cần xin nhà bán; bạn liên hệ qua Zalo hoặc hotline 0967569588."
  - Bảng dòng 25, ô Rủi ro: "Hồ sơ của lô hàng này không khớp mã đang bán" -> "Hồ sơ đưa ra không khớp mã của lô hàng giao".
  (-1 ở tiêu chí Giọng văn)
- [S12, cuối H2 "Lỗi hay gặp", dòng 85] "Biết các lỗi trên rồi, câu hỏi còn lại là nếu đặt từ Hà Nội thì HLB hỗ trợ xưởng ở Đà Nẵng đến đâu." là câu dẫn rỗng, H2 thiếu câu chốt ý. Gợi ý: "Ba lỗi này đều tránh được nếu bộ hồ sơ được đòi đủ trước khi nhận hàng, kể cả khi đặt từ một nhà bán ở xa như HLB tại Hà Nội." (-1 ở tiêu chí Cấu trúc)

## 2b. Cần người dùng quyết định (không tự sửa)

- [H2 "HLB giao hàng và hỗ trợ xưởng ở Đà Nẵng thế nào", dòng 91; CTA dòng 103; FAQ 3] Câu hỏi 2 của outline chưa được trả lời: HLB có nhận báo giá đèn chống cháy nổ cho khách Đà Nẵng không, chính sách bảo hành có áp cho đèn Ex không. Placeholder `[CẦN BỔ SUNG]` hợp lệ (thông tin nội bộ). Các phương án: a) có nhận báo giá: CTA thêm "gửi yêu cầu báo giá", H2 HLB viết HLB là một nguồn mua kèm chính sách áp cho đèn Ex; b) không: bỏ placeholder, giữ HLB chỉ tư vấn chọn nhà bán và hồ sơ như bản hiện tại. (-0, không trừ điểm)
- [Ảnh tem-nhan-ex-tren-than-den-chong-no.jpg, dòng 57] Ảnh tem Ex dự kiến lấy từ trang hãng Paragon (hãng khác). Các phương án: a) dùng ảnh trang hãng, che tên hãng; b) người dùng gửi ảnh tem Ex thật; c) bỏ chỗ ảnh này. (-0, không trừ điểm)

## 3. Kết quả kiểm tra cơ học

`kiem_tra_bai.py --gon`: 0 lỗi, 2 cảnh báo.
- Slug 7 từ: bỏ qua, bài viết lại ID 4157 giữ URL (outline ghi rõ).
- H2 "mua ở đâu cho đúng" chưa có ảnh: bỏ qua, mục Ảnh outline đã duyệt chỉ đặt ảnh ở H2 "Câu hỏi nên hỏi nhà bán".
Tự đọc: title (S13) Đạt, là title 1 outline đã duyệt, có "3 kênh, 6 câu cần hỏi" và bài làm đúng điều title hứa; sapo (I6) Chưa đạt (d), (e) như mục 1, (a), (b), (c) Đạt; G10 Đạt, đọc từng câu phần B không thấy câu nói về bài, việc tra cứu, bài top hay từ khóa.
Đối chiếu dữ liệu: chính sách dòng 89 khớp Knowledge mục 1, 1.1 (đổi mới trong 15 ngày còn nguyên tem nhãn, sửa hoặc thay linh kiện, 10-15 ngày, HLB chịu phí tháo lắp và vận chuyển, giao toàn quốc từ kho Hà Nội, không nêu số ngày). "Website HLB không đăng bán đèn chống cháy nổ" khớp CSV (0 dòng "chống cháy nổ", "chống nổ") và file tổng hợp 08/12/2026. "HLB không có điểm bán tại Đà Nẵng" khớp Knowledge (chỉ có văn phòng, trụ sở, kho ở Hà Nội). IEC 60529, TCVN 4255, Zone 1/2 có trong `tieu_chuan_da_kiem.csv`. Hotline đúng. 5 link nội bộ trả 200 (kiểm 24/12/2026). Bài không có phép tính, giá, thông số model.

## 4. Chưa kiểm tra được

- Không có mục checklist nào ở trạng thái chưa kiểm tra.
- Ghi chú cho bài sau: outline đề xuất bài "đèn chống cháy nổ tại Hà Nội" có H2 "8 câu hỏi cần hỏi nơi bán" và "Lỗi hay gặp khi mua đèn chống cháy nổ" cùng ý với bài này. Khi viết bài Hà Nội cần chọn câu hỏi và lỗi khác (D13), không chép bộ sáu câu hỏi và ba lỗi của bài Đà Nẵng.

## 5. Điểm làm tốt

- Bảng ba kênh mua (dòng 23-27) và bảng mục phải có trong báo giá (dòng 65-71): cụ thể, dùng được ngay, bài top chưa có; giữ nguyên khi sửa.
- Chính sách HLB viết đúng nguyên văn Knowledge, không thêm điều kiện; vai trò HLB với đèn Ex nói thẳng, không hứa bán.
- Bộ sáu câu hỏi gửi bằng chữ qua Zalo, email, kèm lý do "làm căn cứ khi có tranh chấp": kinh nghiệm thực tế rõ.
