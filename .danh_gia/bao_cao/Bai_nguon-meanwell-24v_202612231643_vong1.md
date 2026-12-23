# ĐÁNH GIÁ: bai_viet/Bai_nguon-meanwell-24v.md

Kết luận: CẦN SỬA. Tổng điểm: 88/100. Điểm chờ người dùng: 2. Điểm tính ngưỡng: 90/100 (cần từ 95). Vòng: 1
Kết luận: CAN_SUA (điểm 88/100, điểm tính ngưỡng 90/100, cần từ 95; lỗi bắt buộc 2; vòng 1)

| Tiêu chí | Điểm | Nhận xét ngắn |
|---|---|---|
| Đáp ứng search intent | 13/15 | Trả lời đúng ý định, nhưng sapo đổi "Meanwell" sang hãng khác vẫn đúng nguyên và câu đầu mâu thuẫn thân bài (I6) |
| Chính xác dữ liệu và nguồn | 22/25 | 7 mã khớp datasheet, giá khớp nơi bán, phép tính đúng; sai bản có biến trở của HLG-320H (D1), trùng ý hai bài cùng loạt (D13) |
| Chuyên môn và EEAT | 15/15 | Có điểm chuyên sâu top chưa có: vùng dòng không đổi 12-24V, bảng sụt áp 24V, ELG-150 giảm còn 105W khi điện yếu, công tắc 115V |
| Thương hiệu và tuân thủ | 15/15 | Không link hãng, hotline đúng, CTA đủ gửi gì nhận gì |
| Giọng văn | 11/15 | PFC chưa giải thích, một đoạn 5 câu, viết "mm2", kết bài liệt kê 6 trường hợp trong một đoạn |
| Cấu trúc và SEO | 12/15 | Câu kết hai H2 là câu dẫn rỗng; 2 heading đã chốt lệch nội dung (chờ người dùng) |

## Checklist (mục đạt / mục áp dụng)
- Intent: 5/6, chưa đạt I6 (I4 có việc chờ người dùng, ghi ở 2b, không trừ điểm)
- Dữ liệu: 10/12, chưa đạt D1, D13 (D5 không áp dụng)
- EEAT: 4/4
- Thương hiệu: 6/6 (T2, T4, T6 không áp dụng: không nêu mốc năm, không so hãng đèn)
- Giọng văn: 7/11, chưa đạt G3, G5, G8 (G5 có hai vấn đề)
- Cấu trúc và SEO: 11/12, chưa đạt S12 (S11 không áp dụng); 2 việc heading chờ người dùng ở 2b

Ghi chú các mục tự đọc theo yêu cầu: S13 (title) Đạt: có chi tiết riêng "7 mã từ 75W đến 350W theo dòng ra", không trùng khuôn bài nguồn 12V, nguồn Meanwell. G10 Đạt: đọc từng câu phần B, không có câu nói về bài viết, việc tra cứu, bài top hay từ khóa; "ở phần sau" (dòng 29) là câu chuyển mục được phép. I6: Chưa đạt, chi tiết ở mục 1.

## 1. Lỗi bắt buộc sửa

- [I6, dòng 17, sapo] Sapo trả lời (a) Có: câu đầu vào điều người mua hay nhầm (nguồn 24V không thay driver đèn highbay), đúng kiểu "Hãng, linh kiện" ở `viet.md` 2.1. (b) Có: chia 0,8, 10A 10 m dây 2,5 mm² mất gần 6%. (c) Có: không mục lục, không dồn mã. **(d) Không:** đổi "Nguồn Meanwell 24V" thành "Nguồn Inventronics 24V" hay "Nguồn Done 24V" thì cả 3 câu vẫn đúng nguyên, sapo không có chi tiết nào riêng của Meanwell. Ngoài ra câu đầu "chỉ cấp được cho tải điện áp không đổi" mâu thuẫn dòng 27 (ELG, HLG cấp được cả tải dòng không đổi 12-24V). Sửa: thay cả sapo bằng (77 từ, đã đếm):
  "Nguồn Meanwell 24V hợp thanh, module LED 24V trong xưởng; dòng ELG, HLG cấp thêm được cho tải dòng không đổi 12-24V nhưng vẫn không thay được driver của đèn highbay. Chọn mã có công suất bằng tổng tải chia 0,8, đặt nơi bụi thì dùng ELG, HLG vỏ kín thay cho LRS có quạt. Dây 24V dài thì tính sụt áp: tải 10A cách nguồn 10 m trên dây 2,5 mm² mất gần 6% điện áp."
  Sửa sapo xong thì kiểm lại G2: ý "LRS có quạt, nơi bụi" đã có ở H3 LRS, sapo chỉ tóm một vế là được.

- [D1, dòng 123, FAQ "Nguồn 24V chỉnh xuống 12V..."] Câu "riêng ELG, HLG chỉ bản A, AB (HLG-240H thêm bản C) mới có biến trở" sai với HLG-320H: datasheet HLG-320H ghi VOLTAGE ADJ. RANGE "Adjustable for A/C-Type only" (bản A, C; không có AB). Đúng với ELG-75, ELG-150, ELG-240, HLG-185H (A/AB) và HLG-240H (A/AB/C). Sửa: thay vế đó bằng "Ở ELG, HLG không phải bản nào cũng có biến trở: ELG và HLG-185H có ở bản A, AB, HLG-240H ở bản A, AB, C, HLG-320H ở bản A, C." Câu trả lời sau sửa vẫn dưới 80 từ nếu bỏ chữ "riêng". Thêm nguồn vào phần C mục 2 (dải chỉnh áp, bản có biến trở: datasheet từng dòng).

## 2. Nên sửa để bài tốt hơn (agent chính tự sửa)

- [D13, dòng 119 FAQ "Hai nguồn 24V đấu song song..." và dòng 75 H3 LRS-350-24] Trùng ý bài cùng loạt: (1) FAQ song song gần như bài `Bai_nguon-led-12v.md` dòng 181 đổi 12V thành 24V (nguồn điện áp cao hơn gánh gần hết, chia tải hai nhóm mỗi nhóm một nguồn; script bắt 11 từ liền nhau). (2) "Quạt hút không khí... không treo trần xưởng gỗ, xi măng hay dệt" trùng ý và trùng cả danh sách ngành với `Bai_nguon-meanwell.md` dòng 51. Gợi ý ý thay thế, có căn cứ datasheet:
  (1) FAQ: "Không. ELG, HLG chuyển sang giữ dòng khi tải vượt định mức, nên nguồn có điện áp ra cao hơn sẽ chạy kịch dòng định mức (10A với ELG-240-24) suốt ca, nguồn kia chỉ gánh phần dư, và nguồn chạy đầy tải liên tục nóng hơn hẳn. Bảy mã trong bảng không có chức năng chia dòng. Cần hơn 10A thì tách thanh LED thành hai cụm có nguồn riêng, hoặc lên HLG-320H-24."
  (2) Dòng 75 thay hai câu đầu bằng: "Khoảng 48W hao tổn ở đầy tải tỏa ngay trong tủ, nên tủ đặt LRS-350-24 cần quạt hút có lưới lọc và khe thoát gió; tủ kín không quạt sẽ nóng dần theo ca." Giữ câu công tắc 115V và câu 15A. Sửa bảng ý phần C dòng 188 và 191 theo cụm nhận diện mới. (-1 ở tiêu chí Chính xác dữ liệu và nguồn)

- [G3, dòng 43 bảng và dòng 73 H3 LRS] "PFC" dùng hai lần chưa giải thích (dòng 33 chỉ giải thích PF). Gợi ý: thêm vào cuối câu PF ở dòng 33: "PFC là mạch nâng hệ số công suất bên trong nguồn; ELG, HLG có mạch này, LRS-350-24 thì không." (-1 ở tiêu chí Giọng văn)

- [G5, dòng 61, H3 "ELG-240-24 hay HLG-240H-24 cùng 10A"] Đoạn 5 câu, 78 từ (quy tắc 2-4 câu). Gợi ý: tách thành hai đoạn: đoạn 1 gồm câu chiều dài 244 mm, câu hiệu suất 0,5 điểm phần trăm và câu 90VAC; đoạn 2 gồm hai câu tuổi thọ HLG 62.000 giờ ở 75 độ C, ELG 50.000 giờ ở 70 độ C. (-1 ở tiêu chí Giọng văn)

- [G5 định dạng, dòng 17, 69, 98, 105] Viết "mm2" và "ohm.mm2/m". Gợi ý: đổi thành "mm²" ở mọi chỗ (dòng 17 "2,5 mm²", dòng 69 "2,1 mm²", dòng 98 bốn tiêu đề cột) và "Ω.mm²/m" ở dòng 105, thống nhất với bài nguồn 12V. (-1 ở tiêu chí Giọng văn)

- [G8, dòng 111 kết bài; cả bài] Kết bài liệt kê 6 trường hợp chọn mã trong một đoạn văn (từ 3 ý phải dùng gạch đầu dòng "**Tên mục:** mô tả"); cả bài chỉ có 1 chỗ in đậm. Gợi ý: giữ câu mở "Tóm lại, **nguồn Meanwell 24V cho đèn LED chọn theo tổng tải chia 0,8 và chỗ đặt nguồn**:" rồi xuống dòng:
  - **Cụm thanh LED nhỏ:** ELG-75-24 hoặc ELG-150-24.
  - **Tải khoảng 150W chạy liên tục:** HLG-185H-24.
  - **Tải quanh 10A:** ELG-240-24 ở chỗ mát, HLG-240H-24 ở chỗ nóng hoặc khó lên bảo trì.
  - **Tải đến khoảng 250W:** HLG-320H-24.
  - **Có tủ điện sạch, cần giá thấp:** LRS-350-24.
  In đậm thêm 2-3 ý chính ở thân bài, ví dụ "chia cho 0,8" (dòng 83), "dòng qua chip không còn được kiểm soát" (dòng 23), "đặt nguồn sát cụm tải" (dòng 107). (-1 ở tiêu chí Giọng văn)

- [S12, dòng 29 cuối H2 "Nguồn Meanwell 24V dùng cho tải LED nào" và dòng 79 cuối H2 "7 nguồn Meanwell 24V..."] Hai câu kết là câu dẫn rỗng; dòng 79 còn ngược thứ tự ("chọn được mã rồi" mới "cộng tải để biết cần mã nào"). Gợi ý: dòng 29 thay bằng "Tải đã là loại 24V điện áp không đổi thì 7 mã dưới đây khác nhau ở dòng ra, vỏ kín hay hở và thời hạn bảo hành." Dòng 79 thay bằng "Mã nào vừa với xưởng phụ thuộc tổng công suất thanh LED đang lắp và phần dự phòng cho nguồn, nên cần cộng tải trước khi đặt hàng." (-1 ở tiêu chí Cấu trúc và SEO)

## 2b. Cần người dùng quyết định (không tự sửa)

1. [H3 "HLG-185H-24 cho tải gần 190W" và H3 "HLG-320H-24 cho tải trên 13A", heading đã chốt ở outline] Hai heading gọi công suất, dòng định mức của nguồn là "tải", trái quy ước 80% của chính bài: thân bài ghi HLG-185H-24 cho tải thực khoảng 150W, HLG-320H-24 cho tải đến khoảng 250W (khoảng 10,4A), và HLG-320H-24 chỉ ra tối đa 13,34A nên không cấp được "tải trên 13A" theo quy ước 80%. Các phương án: a) đổi thành "HLG-185H-24 cho tải khoảng 150W" và "HLG-320H-24 13,34A cho tải đến 250W"; b) đổi thành "HLG-185H-24 7,8A, giữa 150W và 240W" và "HLG-320H-24 thay hai nguồn 10A"; c) giữ heading như outline. (-1, đã tính vào điểm chờ người dùng)
2. [H2 "Nhận báo giá nguồn Meanwell 24V cùng HLB", dòng 109-113] Heading hứa báo giá nguồn nhưng CTA chỉ hứa "trả mã nguồn đề xuất" và báo giá đèn (outline câu hỏi 4, phần C mục 8 vẫn chờ). Các phương án: a) HLB có bán nguồn rời: giữ heading, thêm vào CTA "kèm báo giá nguồn Meanwell 24V"; b) HLB không bán nguồn rời: đổi H2 thành "Nhận tư vấn chọn nguồn Meanwell 24V cùng HLB". (-1, đã tính vào điểm chờ người dùng)
3. [Phần C mục 8, outline câu hỏi 1] Cập nhật bài ID 5802 và đổi slug thành `nguon-meanwell-24v` (giữ chuyển hướng), hay đăng bài mới. Việc này quyết định trước khi đăng nháp, không ảnh hưởng câu chữ bài. (-0)

## 3. Kết quả kiểm tra cơ học

`kiem_tra_bai.py --gon`: 0 lỗi, 25 cảnh báo.
- 24 cảnh báo "Model ELG-75/ELG-150/ELG-240/LRS-350 không có trong CSV": bỏ qua, dương tính giả. Đây là nguồn Mean Well, không phải đèn HLB bán; đã đối chiếu từng mã với datasheet hãng (meanwell.com/Upload/PDF/<dòng>/<dòng>-SPEC.PDF): dòng ra, công suất, hiệu suất (ELG-75-24 88%, ELG-150-24 89%, HLG-185H-24 93,5%, ELG-240-24 92%, HLG-240H-24 92,5%, HLG-320H-24 94% ở 230VAC, LRS-350-24 88%), dải điện áp vào, PF ≥0,95 ở 230VAC, kích thước 180/219/244/244,2 mm, tuổi thọ HLG >62.000 giờ ở 75 độ C, ELG-240 >50.000 giờ ở 70 độ C, ELG-150-24 105W khi vào 100-180VAC, dây ra 14AWG của HLG-320H 12-30V, dải chỉnh áp FAQ đều khớp. Bảo hành ELG 5 năm, HLG 7 năm khớp trang series Mean Well (productSeries.aspx?i=519).
- 1 cảnh báo câu giống bài HLB: dòng 119 (11 từ, Bai_nguon-led-12v) đã xếp vào D13 ở mục 2; dòng 73 (10 từ, "phạt công suất phản kháng tùy hợp đồng mua điện", Bai_den_highbay_la_gi) là cụm diễn đạt ngắn, không trùng ý, bỏ qua.
- Giá: 6 mã khớp trang sản phẩm Gia Lực (765.000; 930.000; 587.000; 1.107.000; 1.305.000; 1.845.000 đồng); LRS-350-24 Gia Lực có hai trang sản phẩm, 561.000 đồng có trong kết quả tìm kiếm, bài đã có câu "thay đổi theo nơi bán".
- Phép tính (Python): bảng sụt áp 16 ô đúng (U = 10 x 0,0175 x 2L / S); 160 / 0,8 = 200W; 160 / 24 = 6,67A; 160 / 187,2 = 85%; 160 / 240 = 67%; hao tổn LRS-350-24 47,8W, HLG-320H-24 20,4W; 10 / 1,5 = 6,7 lần; chênh giá ELG-240-24 và HLG-240H-24 375.000 đồng (khoảng 0,4 triệu). 5 link nội bộ trả 200.

## 4. Chưa kiểm tra được

- "Bảy mã trong bảng không có chức năng chia dòng" (dòng 119): datasheet 7 dòng không ghi chức năng song song (Mean Well ghi rõ ở dòng nào có); chưa mở user manual từng dòng. Không xếp lỗi.

## 5. Điểm làm tốt

- Phân biệt rõ nguồn điện áp không đổi với driver đèn highbay, thêm chi tiết ELG, HLG có vùng dòng không đổi 12-24V: giữ nguyên H2 đầu.
- Mọi thông số đúng từng mã 24V (không lấy số "up to" của cả dòng), kể cả ELG-150-24 tụt còn 105W khi điện vào thấp: giữ cách tra này.
- Bảng sụt áp và lời khuyên "kéo dây 230V dài, giữ dây 24V ngắn" có số, dùng được ngay tại công trình.
