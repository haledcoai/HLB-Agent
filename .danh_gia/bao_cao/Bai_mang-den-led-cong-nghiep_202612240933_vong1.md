# ĐÁNH GIÁ: bai_viet/Bai_mang-den-led-cong-nghiep.md

Kết luận: CẦN SỬA. Tổng điểm: 79/100. Điểm chờ người dùng: 0. Điểm tính ngưỡng: 79/100 (cần từ 95). Vòng: 1
Kết luận: CAN_SUA (điểm 79/100, điểm tính ngưỡng 79/100, cần từ 95; lỗi bắt buộc 3; vòng 1)

| Tiêu chí | Điểm | Nhận xét ngắn |
|---|---|---|
| Đáp ứng search intent | 12/15 | Bài đúng ý định toplist, nhưng sapo lập luận "chọn theo lumen" trái chính số liệu của nó và không nêu điểm cốt lõi (máng trần, bộ có bóng, batten) |
| Chính xác dữ liệu và nguồn | 20/25 | Phép tính đúng, giá và thông số MPE, Rạng Đông, Philips BN012C, B9-100 khớp nguồn; còn 3 khẳng định không có nguồn, thiếu lưu ý giá B9-100 |
| Chuyên môn và EEAT | 15/15 | Có ví dụ tính, độ rọi giảm theo khoảng cách, lỗi lắp thực tế, nói rõ khi nào không hợp |
| Thương hiệu và tuân thủ | 12/15 | IP mâu thuẫn trong bài, thiếu "theo thông tin công bố của hãng" cho MPE, Duhal, mục toplist không đồng đều |
| Giọng văn | 8/15 | Câu nói về chính bài (G10), lặp ý, "lumen" thay "quang thông", liệt kê trong đoạn, vài câu khó hiểu |
| Cấu trúc và SEO | 12/15 | Heading khớp outline, link 200; alt ghi vật liệu, H2 đầu thiếu câu kết, phần C nhảy số |

## Checklist (mục đạt / mục áp dụng)
- Intent: 5/6, chưa đạt I6 (gộp cả I7)
- Dữ liệu: 9/12, chưa đạt D1, D3, D4 (D5 không áp dụng)
- EEAT: 4/4
- Thương hiệu: 5/9, chưa đạt T4, T6, T8, T9 (T4 tính chung một vấn đề với T8)
- Giọng văn: 6/12, chưa đạt G2, G3, G8, G10, G11, G12
- Cấu trúc và SEO: 11/14, chưa đạt S7, S10, S12 (S14 không áp dụng)

## 1. Lỗi bắt buộc sửa

- [I6 (a), (b), (e), dòng 17, sapo] Câu đầu "có mẫu chỉ sáng 2.000 lm, có mẫu tới 5.750 lm, nên chọn theo công suất mà bỏ qua lumen thì dễ thiếu sáng" không đứng được: hai mẫu đó khác nhau chính vì công suất (20W và 50W, hiệu suất 100 và 115 lm/W), nên số liệu không chứng minh kết luận. Câu đầu toplist phải nêu điểm khiến các mẫu cùng loại khác hẳn nhau khi dùng; với bài này là máng trần, bộ có bóng, batten liền khối (chính góc khác biệt của outline), sapo hiện không nhắc. Câu 2 áp số máng cho "batten 50W", "batten 20W" nói chung (D1: số này chỉ đúng cho mẫu 5.750 lm và 2.000 lm). Sửa (đếm lại ký tự câu đầu và số từ trước khi nộp, câu đầu cần trong 150 ký tự): "Máng đèn LED công nghiệp 1,2 m có mẫu chỉ là thân máng giá 0,2 triệu đồng, có mẫu kèm sẵn 2 tuýp giá 0,6 triệu đồng, nên phải so giá cùng phạm vi. Xưởng 400 m² cần 300 lux dùng batten 50W loại 5.750 lm hết khoảng 38 máng, còn batten 20W loại 2.000 lm phải tới 108 máng. Bài viết này giúp bạn tính số máng từ quang thông và biết trần cao đến đâu thì nên đổi sang highbay." (0,2 triệu = MPE MCN, 0,6 triệu = MLT-220, đã khớp catalogue MPE trang 109, 116.) Viết lại phần bị lỗi.
- [D1, khẳng định không có nguồn, nhiều vị trí] Đã mở nguồn ghi ở phần C:
  - Duhal DLJ120 (bảng dòng 46 "không bóng", dòng 69 "vì chỉ có thân máng", dòng 109 xếp vào "máng không bóng"): trang duhalled.com không nói giá 115.000 đồng đã gồm bóng hay chưa (trang còn ghi dùng bóng 0,6 m). Sửa: ô bảng ghi "Máng chóa phản quang"; dòng 69 viết "Giá khoảng 0,1 triệu đồng là mức thấp nhất trong bảng; hỏi nơi bán giá này đã gồm tuýp chưa trước khi so với mẫu khác."; dòng 109 bỏ Duhal DLJ120 khỏi nhóm "máng không bóng" hoặc ghi kèm điều kiện đó.
  - Philips BN012C dòng 95 "lắp nổi nhanh bằng hai đầu cố định": datasheet Signify và trang dòng sản phẩm không ghi cách cố định. Sửa: bỏ vế "lắp nổi nhanh bằng hai đầu cố định", giữ "Thân và chụp bằng polycarbonate (PC) nhẹ, chỉ 0,25 kg."
  - Điện Quang dòng 81 "chóa thép ... và chóa nhôm ..., bản đơn hoặc bản đôi": trang thietbidienquang.com chỉ có 136SC (thép, đơn), 136GA (nhôm, đơn), 236GA (nhôm, đôi). Sửa: "Dòng này có bản chóa thép sơn tĩnh điện (mã SC, bản đơn) và chóa nhôm phản quang (mã GA, bản đơn và đôi), đều dài 1,2 m."
- [G10 (a), câu nói về chính bài] Sửa từng câu:
  - Dòng 21: "Trần cao hơn thì đèn highbay hợp hơn, mốc cụ thể nằm ở phần cuối bài." Thay: "Trần từ khoảng 6 m thì đèn highbay hợp hơn vì máng phải lắp quá dày mới giữ được độ rọi."
  - Dòng 41: "Bảng đặt 7 mẫu cạnh nhau theo kiểu máng, lumen, kích thước và giá bán lẻ." Thay bằng câu có thông tin, ví dụ: "Năm mẫu máng chưa có nguồn sáng nên sáng bao nhiêu tùy tuýp lắp, chỉ hai batten có quang thông cố định."
  - Dòng 53: "...nên phần sau đi từng mẫu." Thay: "Hai batten cho sẵn quang thông, còn năm mẫu đầu chỉ sáng bằng tuýp bạn lắp vào, nên với máng trần hãy tính quang thông theo tuýp định mua."
  - Dòng 57: "Các mẫu đi từ máng không bóng, qua bộ có bóng, đến batten liền khối, cũng là thứ tự..." Thay: "Máng không bóng cho bạn tự chọn tuýp, bộ có bóng mua một lần là lắp được, còn batten liền khối gọn nhất nhưng hỏng thì thay cả bộ."

## 2. Nên sửa để bài tốt hơn (agent chính tự sửa)

- [D3, dòng 142] Giá B9-100 "khoảng 2,6 triệu đồng" (API 2.550.000, một mức, khớp) chưa kèm lưu ý giá đổi theo số lượng, thời điểm đặt hàng (câu ở dòng 53 chỉ nói giá các hãng trong bảng). Gợi ý: thêm "giá thay đổi theo số lượng và thời điểm đặt hàng". (-1 ở tiêu chí Dữ liệu)
- [D4, dòng 124, 126] (1) "Batten 20W cần nhiều hơn 2,5 lần số điểm treo" trong khi 108/40 = 2,7 (108/38 = 2,8). Gợi ý: "Batten 20W cần khoảng 2,7 lần số điểm treo và đấu điện (108 so với 40)". (2) BN012C 2.000 lm là bản 4000K và 6500K (bản 3000K chỉ 1.900 lm, datasheet Signify). Gợi ý dòng 124: "Philips BN012C 20W bản 6500K (2.000 lm)". (-1 ở tiêu chí Dữ liệu)
- [T8, T4, dòng 95, 109, 113, 119, 142] Dòng 113 viết "Xưởng khô, sạch, mái kín cần tối thiểu IP40" nhưng dòng 95, 109 lại gợi ý BN012C IP20 cho xưởng sạch: mâu thuẫn. Ví dụ dòng 119 giả định xưởng có bụi trung bình (MF 0,7) nhưng so với BN012C IP20 và highbay B9-100 IP40, trong khi bụi vừa cần IP54. Khi so B9-100 với batten (dòng 142-144) chưa nêu giới hạn của B9-100. Gợi ý: dòng 113 bỏ câu "tối thiểu IP40" hoặc viết "Khu khô, kín, sạch dùng được IP20-IP40; xưởng có bụi thì từ IP54"; dòng 144 thêm "B9-100 là IP40, chỉ hợp xưởng khô sạch; xưởng có bụi trung bình như giả định này cần chọn mẫu highbay từ IP54". (-1 ở tiêu chí Thương hiệu)
- [T6, dòng 61-69, 89] MPE và Duhal không bán trên website, đoạn giới thiệu chưa có cụm "theo thông tin công bố của hãng". Gợi ý: thêm một lần ở đoạn MPE MCN (dòng 61) và Duhal (dòng 67), ví dụ "Theo thông tin công bố của hãng, hai mã này là thân máng...". (-1 ở tiêu chí Thương hiệu)
- [T9, các H3 mẫu] Mỗi mục toplist cần đủ thông số chính, giá tham khảo, hợp loại xưởng nào, lưu ý: BN012C (dòng 95) và M36 (dòng 101) không có giá (bảng cũng "-"; tra giá bán lẻ có nguồn và ghi URL, ngày ở phần C; không tra được thì giữ "-" và không nói giá); MLT-220 (dòng 89) chưa nói hợp xưởng nào; BN011C (dòng 75) chưa có lưu ý khi chọn (ví dụ: máng hở, chỉ hợp khu khô ít bụi). (-1 ở tiêu chí Thương hiệu)
- [G2, lặp ý] (1) Dòng 35 "chỉ cần một điểm treo và một lần đấu điện" và dòng 37 "dồn nhiều lumen vào một điểm nên cần ít dây và ít chân treo": giữ dòng 37, bỏ vế sau ở dòng 35. (2) Bảo hành BN012C 3 năm ở dòng 95 và FAQ dòng 170: giữ ở FAQ (đúng heading bảo hành), dòng 95 bỏ. (3) "BN012C IP20 chỉ nên đặt ở khu khô, kín" ở dòng 95 và 113: giữ dòng 113, dòng 95 chỉ nêu IP20 nghĩa là gì. (4) Lưu ý DIALux ở dòng 126, 132, 144: giữ dòng 126 (ví dụ tính), dòng 132 viết "kiểm khoảng cách hàng trên bản mô phỏng" không lặp, dòng 144 bỏ câu "Số thật cần DIALux, vì UF thay đổi theo chiều cao" hoặc gộp vào dòng 126. Bảng ý phần C chưa có dòng cho bảo hành BN012C và lưu ý DIALux, bổ sung. (-1 ở tiêu chí Giọng văn)
- [G3, thuật ngữ] "lumen" dùng thay "quang thông" ở dòng 17, 35, 37, 53, 61 ("bỏ qua lumen", "lumen trên mỗi mét", "dồn nhiều lumen", "cho sẵn lumen", "đủ lumen"): đổi sang "quang thông". UF, MF ở dòng 119 chưa giải thích: "UF 0,8 (hệ số sử dụng, phần ánh sáng tới mặt làm việc) và MF 0,7 (hệ số duy trì, phần quang thông còn lại khi đèn bám bụi)". "điện phản kháng" dòng 101 chưa giải thích. (-1 ở tiêu chí Giọng văn)
- [G8, dòng 109 và toàn thân bài] Bốn lựa chọn "Chọn ... khi ..." viết liền một đoạn, nên tách gạch đầu dòng "**Máng không bóng:** ...". Thân bài gần như không in đậm; in đậm vài con số chốt như **38 máng**, **108 máng**, **từ khoảng 6 m**, **IP54**. (-1 ở tiêu chí Giọng văn)
- [G11, dòng 140] "Catalogue Rạng Đông cho batten M36 1200/50W: ngay dưới đèn đo..." lấy tài liệu làm chủ thể câu số liệu. Gợi ý: "Với batten M36 1200/50W, độ rọi ngay dưới đèn giảm từ 945 lux ở 1 m xuống 236 lux ở 2 m, 105 lux ở 3 m và chỉ còn 59 lux ở 4 m." (-1 ở tiêu chí Giọng văn)
- [G12, câu khó hiểu] Dòng 89 "Xưởng lắp hàng trăm bộ nên hỏi lại PF với hợp đồng điện trước khi đặt." Sửa: "Xưởng lắp hàng trăm bộ nên kiểm tra mức phạt công suất phản kháng trong hợp đồng mua điện trước khi đặt." (hoặc "nên tính thêm tụ bù"). Dòng 95 "thời hạn bảo hành Philips áp cho BN012C là 3 năm" và dòng 170 "BN012C có thời hạn Philips áp là 3 năm": sửa "BN012C được Philips bảo hành 3 năm". Dòng 101 "PF chỉ 0,5 như bộ MPE ở trên" (MPE ghi trên 0,5): sửa "PF 0,5, ngang bộ MPE ở trên". (-1 ở tiêu chí Giọng văn)
- [S7, dòng 63, 85, 91, 97] Nội dung, alt ảnh ghi vật liệu và điều ảnh không thấy: "chóa sơn tĩnh điện" (MCN), "chóa nhôm phản quang" (ĐQ), "LED tube nhôm" (MLT), "thân polycarbonate", "cho kho và xưởng sạch" (BN012C). Gợi ý: chỉ tả hình, ví dụ "Máng đèn công nghiệp MPE MCN-120 dài 1,2 m", "Đèn batten Philips BN012C 20W dạng thanh dài". (-1 ở tiêu chí Cấu trúc)
- [S12, H2 "Máng đèn LED công nghiệp: ba kiểu máng và chỗ dùng"] H2 kết ở dòng 37 bằng ý bố trí hàng đèn, không có câu chốt dẫn sang bảng so sánh. Gợi ý thêm sau dòng 37: "Biết kiểu máng và cách bố trí rồi, điều còn lại là mỗi hãng cho quang thông, kích thước và giá ra sao." (viết kèm thông tin, tránh câu dẫn rỗng). (-1 ở tiêu chí Cấu trúc)
- [S10, phần C] Đánh số nhảy từ mục 2 sang 4 (thiếu mục 3, ví dụ "Link chưa xác minh: không có"). Mục 4 chỉ có 2 đề xuất thật (dòng đầu là URL bài mới, không phải đề xuất), cần ít nhất 3 hoặc ghi rõ vì sao ít hơn. (-1 ở tiêu chí Cấu trúc)

## 2b. Cần người dùng quyết định (không tự sửa)

Không có mục mới. Phần C mục 8 của bài đã liệt kê sẵn 3 câu hỏi (chỉ gợi ý highbay HLB, xử lý bài cũ 3797, dùng ảnh trang hãng khác); không trừ điểm.

## 3. Kết quả kiểm tra cơ học

0 lỗi, 10 cảnh báo. Cả 10 cảnh báo là "model MCN-120, MCN-220, MLT-220 không có trong CSV": đúng, vì đây là máng MPE, HLB không bán; đã đối chiếu catalogue MPE 2026 (trang 108, 109, 116): MCN 1230 x 170/182 mm, giá 189.900 và 208.100 đồng; MLT-220 2 x 20W, 559.200 đồng, 30.000 giờ, 160 độ, Ra trên 80, PF trên 0,5; tuýp LT8 20W 1.850 lm 268.500 đồng, 10W 950 lm; MWP từ 391.500 đồng, không kèm bóng và tăng phô. Khớp bài. Không phải lỗi.
Tự đọc: title (S13) Đạt, là title 1 đã duyệt trong outline, có số 7 mẫu, 5 hãng; sapo (I6) Chưa đạt (mục 1); G10 Chưa đạt (mục 1).

## 4. Chưa kiểm tra được

- Giá bán lẻ Philips BN012C và Rạng Đông M36 1200/50W: không tra trong lượt này; bài để "-" là hợp lệ.
- Cấp IP của MPE MWP: catalogue trang 116 không có chữ IP trong phần text trích được (có thể nằm trong ảnh); bài đã viết "Hỏi cấp IP của đúng mã trước khi mua", chấp nhận.

Đã kiểm: B9-100 (CSV, API: 100W, 13.000 lm, góc 90/120, IP40, 2.550.000 đồng một mức), BN012C (datasheet Signify: 20W, 1.900 lm bản 3000K, 100 lm/W, PF 0,9, IP20, 1.174 x 28,4 x 35,7 mm, 0,246 kg; trang dòng: 2.000 lm bản 4000K/6500K, bảo hành 3 năm), Rạng Đông M36 (catalogue 2025: 50W, 150-250V, PF 0,5, 5.250/5.750 lm, 35.000 giờ, 1184 x 68 x 36 mm, độ rọi 945/236/105/59 lux), BN011C (denled.com: 174.000-262.000 đồng giá bán, 327.000 giá gốc, chênh có chóa khoảng 70.000 đồng), Điện Quang IF01 (140.000, 290.000, 320.000 đồng, ballast từ), Duhal DLJ120 (115.000 đồng, chóa inox, "máng heo"). Phép tính: 37,3 lên 38 (lưới 40), 107,1 lên 108, 16,5 lên 17 (lưới 20), 2.000W, 5 W/m², 2.160W, 745.100 đồng đều đúng. 5 link nội bộ trả 200.

## 5. Điểm làm tốt

- Ví dụ tính 400 m² đủ giả định, MF 0,7 có lý do, làm tròn lên rồi bố trí lưới, so luôn với batten 20W và highbay cùng giả định: giữ nguyên.
- Dùng lưới độ rọi catalogue (945 xuống 59 lux từ 1 đến 4 m) để chứng minh mốc đổi sang highbay: điểm chuyên sâu bài top không có.
- Phần so giá "cùng tính hoặc cùng không tính tuýp" (dòng 27) và cảnh báo tăng phô ở Điện Quang IF01 rất thực tế cho người mua.
