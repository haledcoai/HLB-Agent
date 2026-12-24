# ĐÁNH GIÁ: bai_viet/Bai_tu-dien-chieu-sang.md

Kết luận: CẦN SỬA. Tổng điểm: 89/100. Điểm chờ người dùng: 0. Điểm tính ngưỡng: 89/100 (cần từ 95). Vòng: 1
Kết luận: CAN_SUA (điểm 89/100, điểm tính ngưỡng 89/100, cần từ 95; lỗi bắt buộc 2; vòng 1)

| Tiêu chí | Điểm | Nhận xét ngắn |
|---|---|---|
| Đáp ứng search intent | 15/15 | Sapo trả lời thẳng "bao nhiêu A" bằng ví dụ có số, đúng title đã duyệt |
| Chính xác dữ liệu và nguồn | 18/25 | Sai dòng làm việc của HLG-150H; mẫu tủ đèn đường, ngoài trời ghi như tủ chung; ví dụ thiếu giả định driver |
| Chuyên môn và EEAT | 15/15 | Dòng xung, số driver mỗi MCB, rò cộng dồn là điểm sâu bài top không có |
| Thương hiệu và tuân thủ | 15/15 | Nói rõ HLB không bán tủ, CTA đúng dịch vụ, hotline đúng |
| Giọng văn | 13/15 | Giải thích PF sai bản chất; tên hãng làm chủ thể |
| Cấu trúc và SEO | 13/15 | Câu kết H2 thiếu hoặc rỗng; sơ đồ 4 nhánh cạnh đoạn 12 nhánh |

## Checklist (mục đạt / mục áp dụng)
- Intent: 7/7
- Dữ liệu: 7/10, chưa đạt D1 (dòng 118), D9 (bảng giá, dòng 76), D4 (giả định driver); D5 Đạt về mã nhưng câu dòng 150 xếp nên sửa (ghi chung D5) (D3 hãng khác có nguồn: Đạt; D6, D7 không áp dụng)
- EEAT: 4/4
- Thương hiệu: 6/6 (T4, T6, T9 không áp dụng)
- Giọng văn: 9/11, chưa đạt G3, G11
- Cấu trúc và SEO: 10/12, chưa đạt S12, S7 (S11 không áp dụng)

Kết quả từng mục đọc tay (theo yêu cầu): S13 title Đạt (title 1 đã duyệt ở outline, có câu hỏi "bao nhiêu A?" và chi tiết "theo số đèn", bài trả lời đúng). I6 sapo Đạt: (a) câu đầu vào thẳng quyết định "chọn theo tổng công suất đèn, không theo cỡ vỏ tủ"; (b) có ví dụ 80 đèn ra 32A, 12 nhánh (điều kiện còn thiếu, ghi ở vấn đề D4 bên dưới); (c) không câu mục lục, không giới thiệu HLB; (d) đổi sang sản phẩm khác thì không còn đúng. G10 Đạt: không có câu nói về bài viết, việc tra cứu, bài top hay từ khóa; "ở phần tiếp theo" (dòng 128) là câu chuyển mục được phép.

## 1. Lỗi bắt buộc sửa

- [D1, dòng 118, H2 Aptomat nhảy khi bật đèn] "trong khi dòng làm việc chỉ vài ampe" sai so với datasheet HLG-150H: AC current 0,75 A ở 230 VAC (1,7 A ở 115 VAC). Sửa câu thành: "Driver Meanwell HLG-150H (150W) có dòng xung 65A khi bật nguội ở 230 VAC, trong khi dòng làm việc chỉ khoảng 0,75 A." Phần C bổ sung "dòng vào 0,75 A / 230 VAC" vào dòng nguồn HLG-150H.
- [D9, dòng 76, 156, 160-166, H2 Chọn loại tủ và H2 Giá tủ] Các mẫu dùng làm dẫn chứng là tủ đèn đường, ngoài trời nhưng bài ghi như tủ chiếu sáng chung cho nhà xưởng (outline đã loại đèn đường khỏi phạm vi). Đối chiếu nguồn 24/12/2026:
  - saphaco: mẫu 100A 12.870.000 là "Tủ điện chiếu sáng công cộng 3P 100A DLP3P100N24H" (bài ghi "Tủ 3 pha"); mẫu 75A 12.500.000 là "Tủ điện chiếu sáng ngoài trời 75A PLC Siemens Logo"; mẫu 60A 5.720.000 là "Tủ điện phân phối chiếu sáng ngoài trời 3P 60A LS". Chỉ mẫu 50A LS không ghi ngoài trời.
  - tudiensaigon: mẫu PLC 63A (dòng 76) là "Tủ điện chiếu sáng ngoài trời DLP-63A-DKPLC ... dùng cho đèn đường và công viên", MCCB và MCB đều 2P (một pha); số lượng "hai MCB", "hai contactor" không thấy trong bản lưu `serp/04-tudiensaigon.com.txt` (chưa kiểm tra được).
  - Dòng 166 "phần lớn do hãng thiết bị bên trong, độ dày vỏ và có hay không bộ điều khiển" là suy luận nguồn không nói (zalaa không ghi hãng thiết bị, saphaco không ghi cấu hình trong danh mục).
  Sửa (viết lại phần bị lỗi):
  - Bảng giá: ghi đúng loại tủ theo tên trên trang bán, ví dụ "Tủ chiếu sáng ngoài trời tích hợp PLC Siemens LOGO | 75A", "Tủ chiếu sáng công cộng 3 pha | 100A", "Tủ phân phối chiếu sáng ngoài trời dùng thiết bị LS | 60A", và thêm một câu dưới bảng: "Tủ đặt ngoài trời có vỏ kín hơn tủ đặt trong xưởng, nên coi giá các mẫu này là mức trên khi lập ngân sách." Hoặc bỏ các mẫu ngoài trời, thay bằng mẫu tủ đặt trong nhà có nguồn.
  - Dòng 166: bỏ vế "phần lớn do hãng thiết bị bên trong, độ dày vỏ và có hay không bộ điều khiển", thay: "Hai mẫu 100A chênh gần 5,4 triệu đồng, một mẫu dùng cho chiếu sáng công cộng, một mẫu tủ điều khiển đặt trong nhà; khi so giá, cần đặt cấu hình hai tủ cạnh nhau như hướng dẫn ở đoạn dưới." (giữ đúng loại tủ theo nguồn).
  - Dòng 76: ghi rõ "Một mẫu tủ PLC 63A dùng cho chiếu sáng ngoài trời gồm MCCB 63A, MCB ngõ ra, contactor 65A và module LOGO 230RC", bỏ số lượng "hai" nếu không xác nhận được trên trang gốc; hoặc bỏ câu này.

## 2. Nên sửa để bài tốt hơn (agent chính tự sửa)

- [D4, dòng 17 sapo, dòng 136] Kết quả 32A và 12 nhánh phụ thuộc hai giả định chưa nêu ở sapo và chưa nêu rõ ở dòng 136: PF 0,8 (với PF 0,95 aptomat tổng chỉ cần 25A, tính lại: 12.000 / (√3 x 380 x 0,95) x 1,25 = 24,0 A) và giới hạn 7 driver trên MCB C 16A là của HLG-150H, trong khi B6-150 có PF 0,8 (khác PF ≥0,95 của HLG-150H) và trang sản phẩm ghi driver "Meanwell hoặc Done". Gợi ý: sapo câu 2 thành "Với 80 đèn LED 150W hệ số công suất 0,8, aptomat tổng 3 pha cần 32A; nếu driver cho phép 7 bộ trên aptomat C 16A, chia 12 nhánh, mỗi nhánh 6-7 đèn." (giữ 40-80 từ). Dòng 136 thành "Giả sử driver trong đèn cũng cho phép tối đa 7 bộ trên aptomat C 16A như HLG-150H, xưởng 80 đèn cần 12 nhánh...". (-1 ở tiêu chí Dữ liệu)
- [D5, dòng 150, H2 Vỏ tủ] "Tủ lắp ráp theo bộ tiêu chuẩn IEC 61439-1" vừa lẫn "bộ tiêu chuẩn" với phần 1 (quy tắc chung, theo `tieu_chuan_da_kiem.csv`), vừa khẳng định mọi tủ đã lắp theo chuẩn này. Gợi ý: "Khi đặt tủ, yêu cầu đơn vị lắp ráp theo bộ IEC 61439; phần [IEC 61439-1](https://webstore.iec.ch/en/publication/32338) nêu quy tắc chung cho tổ hợp đóng cắt và điều khiển hạ áp." (-1 ở tiêu chí Dữ liệu)
- [G3, dòng 86, H2 Tính dòng điện] "PF cho biết đèn dùng bao nhiêu phần dòng vào việc phát sáng" lẫn hệ số công suất với hiệu suất; ánh sáng phát ra còn phụ thuộc hiệu suất driver và chip. Gợi ý: "PF cho biết bao nhiêu phần dòng điện thực sự tạo ra công suất cho đèn: PF càng thấp, cùng công suất thì dòng càng lớn." (-1 ở tiêu chí Giọng văn)
- [G11, dòng 125, H2 Aptomat nhảy] "hãng Meanwell cho phép tối đa 4 driver..." đặt tên hãng làm chủ thể ngoài giá, bảo hành, chứng nhận. Gợi ý: "**Giới hạn số driver mỗi nhánh:** HLG-150H chỉ nên lắp tối đa 4 bộ trên aptomat loại B 16A, hoặc 7 bộ trên loại C 16A, ở 230 VAC." (-1 ở tiêu chí Giọng văn)
- [S12, dòng 114, 140, 152] Dòng 114 (cuối H2 Tính dòng điện) kết bằng "không nội suy", không gợi sang H2 "Aptomat nhảy khi bật đèn". Gợi ý thêm: "Aptomat tổng đúng cỡ vẫn có thể nhảy ngay khi bật đèn, vì lúc đóng điện dòng không giống dòng tính ở trên." Dòng 140 "Chia xong nhóm, bạn cần quyết tiếp vỏ tủ và chỗ đặt tủ trong xưởng." và dòng 152 "Có vỏ và chỗ đặt rồi, còn lại là ngân sách cho tủ." là câu dẫn rỗng. Gợi ý dòng 140: "12 nhánh với 12 aptomat và contactor cần một vỏ tủ đủ chỗ, và vỏ đó phải chịu được bụi, ẩm của xưởng." Dòng 152: "Cấp IP, độ dày vỏ và số thiết bị bên trong cũng là ba thứ làm giá tủ chênh nhau nhiều nhất." (chỉ giữ câu này nếu đã sửa dòng 166 theo mục 1 cho khớp). (-1 ở tiêu chí Cấu trúc)
- [S7, dòng 134-136, H2 Chia nhóm mạch] Ảnh sơ đồ một sợi chia 4 nhánh đặt cạnh đoạn ví dụ 12 nhánh; phần C mục 5 ghi "bài viết 'sơ đồ minh họa cách chia nhánh'" nhưng phần B không có câu đó. Gợi ý thêm vào cuối dòng 132: "Sơ đồ dưới minh họa một tủ chia 4 nhánh; xưởng lớn hơn chỉ thêm nhánh theo cùng cách." hoặc sửa ghi chú phần C cho đúng. (-1 ở tiêu chí Cấu trúc)

## 2b. Cần người dùng quyết định (không tự sửa)

Không có. Câu hỏi mục 4 outline (HLB có đối tác cung cấp, thiết kế tủ điện không) đã ghi ở phần C mục 8, theo chỉ dẫn không trừ điểm.

## 3. Kết quả kiểm tra cơ học

`kiem_tra_bai.py --gon`: 0 lỗi, 0 cảnh báo. Không có dương tính giả cần xử lý. Link nội bộ 4 (1 về danh mục 150W), link ngoài 1 (IEC webstore); cả 6 URL trả 200 (curl 24/12/2026). Heading khớp outline đã chốt. Đã so với 6 bài top SERP, không trùng câu.

Phép tính đã tính lại bằng Python: 12.000 / (√3 x 380 x 0,8) = 22,79 A, x 1,25 = 28,49 A, aptomat 32A đúng. Bảng chọn nhanh: 5 kW 9,50/11,87 A (16A; PF 0,95 10,0 A, 10A), 10 kW 18,99/23,74 A (25A; 19,99 A, 20A), 20 kW 37,98/47,48 A (50A; 39,98 A, 40A), 40 kW 75,97/94,96 A (100A; 79,97 A, 80A): đúng. 20 kW / 150W = 133 đèn ("khoảng 130" được). 80/7 làm tròn lên 12 nhánh; 7 đèn x 150W / (220 x 0,8) = 5,97 A; 27 đèn 23,01 A, 26 đèn 22,16 A: đúng. 80 x 0,75 mA = 60 mA đúng (mức trên, đo ở 277 VAC). Giá: 12,5 / 5,72 = 2,19 lần; 12,87 - 7,5 = 5,37 triệu: đúng.

Đối chiếu nguồn: B6-150 (trang sản phẩm 24/12/2026): 150W, PF 0,8, 165-240 VAC, IP40, driver Meanwell hoặc Done: khớp. Datasheet HLG-150H (bản 2026-07-24): dòng xung 65A, 425 µs ở 230 VAC; 4 bộ MCB B 16A, 7 bộ MCB C 16A ở 230 VAC; rò <0,75 mA / 277 VAC; surge Line-Earth 4 kV, Line-Line 2 kV: khớp; AC current 0,75 A / 230 VAC: lệch với "vài ampe" (mục 1). Giá saphaco, zalaa: số khớp, mô tả loại tủ lệch (mục 1). TCVN 4255:2025 và IEC 61439-1:2020 có trong `tieu_chuan_da_kiem.csv`.

## 4. Chưa kiểm tra được

- Số lượng "hai MCB ngõ ra, hai contactor 65A" của mẫu tủ PLC 63A (dòng 76): bản lưu tudiensaigon mất cột số lượng, chưa mở được trang chi tiết.

## 5. Điểm làm tốt

- Phần dòng xung, số driver tối đa mỗi MCB, dòng rò cộng dồn lấy đúng datasheet và biến thành cách chia nhánh, là nội dung bài top không có; giữ nguyên khi sửa.
- Ví dụ tính và bảng chọn nhanh đúng số, có hệ số dự phòng ghi rõ là thói quen thiết kế chứ không phải tiêu chuẩn; không bịa tiết diện dây.
- Nói thẳng "HLB không bán tủ điện" và CTA chỉ nhận số liệu xưởng để tính đèn, chia nhóm, đúng phạm vi đã duyệt.
