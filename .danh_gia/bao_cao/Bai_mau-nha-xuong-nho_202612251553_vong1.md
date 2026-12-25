# ĐÁNH GIÁ: bai_viet/Bai_mau-nha-xuong-nho.md

Kết luận: CẦN SỬA. Tổng điểm: 92/100. Điểm chờ người dùng: 0. Điểm tính ngưỡng: 92/100 (cần từ 95). Vòng: 1
CHƯA GHI ĐƯỢC PHIẾU: `phieu_duyet.py ghi` từ chối vì `kiem_tra_bai.py` còn 1 LỖI "Trùng câu chữ 45% với Bai_mau-nha-xuong-200m2". Theo lời giao, lỗi này không tính vào điểm (file tiền nhiệm, người dùng quyết). Script không có cách loại trừ, nên phiếu chỉ ghi được sau khi xử lý file `bai_viet/Bai_mau-nha-xuong-200m2.md` (xem 2b). Agent chấm không sửa hay chuyển file đó vì vai trò chỉ đọc.

Lệnh ghi phiếu dự kiến (chạy lại sau khi hết LỖI, cần chạy `kiem_tra_bai.py` trên bản mới; nếu bài đã sửa thì chấm vòng 2):
`python tools/phieu_duyet.py ghi bai_viet/Bai_mau-nha-xuong-nho.md --che-do du --diem 92 --diem-cho 0 --loi-bat-buoc 0 --vong 1 --tieu-chi "intent=15,du_lieu=23,eeat=14,thuong_hieu=14,giong_van=12,cau_truc=14"` kèm 9 `--van-de` ở các mục 2, 2b dưới đây.

| Tiêu chí | Điểm | Nhận xét ngắn |
|---|---|---|
| Đáp ứng search intent | 15/15 | Sapo trả lời thẳng kiểu xưởng phổ biến, đoạn trả lời nhanh 58 từ có số đèn kèm điều kiện |
| Chính xác dữ liệu và nguồn | 23/25 | Giá, thông số, QCVN 22, ngưỡng PCCC, đơn giá xây đều khớp nguồn; phép tính đúng. Định nghĩa chỉ số phòng sai, lý do UF 0,6 không áp được cho bảng 300-500m2 |
| Chuyên môn và EEAT | 14/15 | Lỗi hay gặp, lưu ý chiếu sáng theo từng kiểu nhà tốt; trường hợp 1 chưa chọn góc chiếu dù bài dặn ghi góc chiếu khi đặt hàng |
| Thương hiệu và tuân thủ | 14/15 | Vai trò HLB, CTA đúng; tính số đèn B2-50 (IP40) cho xưởng bụi |
| Giọng văn | 12/15 | Hai câu nối sai logic, ý "tính từ đầu kẻo sửa sau tốn" lặp, không in đậm con số chính |
| Cấu trúc và SEO | 14/15 | Heading khớp outline, 5 link sống; phần C thiếu mục link chưa xác minh |

## Checklist (mục đạt / mục áp dụng)
- Intent: 6/6 (I4 đạt, outline đã duyệt đổi từ khóa)
- Dữ liệu: 9/11, chưa đạt D9, D4 (D6, D7, D12 không áp dụng; D13 trùng file tiền nhiệm không tính theo lời giao, trùng với bài khác chỉ là câu giá theo Knowledge 3.2, đạt)
- EEAT: 3/4, chưa đạt E1
- Thương hiệu: 4/5, chưa đạt T8 (T4, T6, T9 không áp dụng)
- Giọng văn: 9/12, chưa đạt G2, G8, G12/G13 (G6 không áp dụng)
- Cấu trúc và SEO: 12/13, chưa đạt S10 (S11 không áp dụng)

## 1. Lỗi bắt buộc sửa
- Không có (LỖI trùng 45% với file tiền nhiệm không tính theo lời giao, xem 2b).

## 2. Nên sửa để bài tốt hơn (agent chính tự sửa)
- [D9, dòng 231, H3 "Ví dụ tính số đèn cho xưởng 10 x 20 m"] "Chỉ số phòng là tỷ lệ giữa diện tích sàn và chiều cao treo đèn" sai: chỉ số phòng là dài x rộng chia (chiều cao treo x (dài + rộng)), không phải diện tích chia chiều cao. Gợi ý thay cả đoạn dòng 231: "Cả hai ví dụ lấy UF = 0,6, thấp hơn mức 0,8 thường giả định, vì xưởng chỉ rộng 10 m mà trần cao 5-8 m nên chỉ số phòng nhỏ. Chỉ số phòng tính từ chiều dài, chiều rộng xưởng và chiều cao treo đèn; xưởng càng hẹp so với chiều cao treo thì chỉ số càng nhỏ, ánh sáng rơi lên tường càng nhiều thay vì xuống sàn." (-1 ở tiêu chí Dữ liệu)
- [D4, dòng 267, H3 "Số đèn ước tính cho xưởng 100m2, 300m2 và 500m2"] Bảng ghi "tính theo điều kiện của trường hợp 1" và giữ UF 0,6, nhưng lý do chọn 0,6 ở dòng 231 là "xưởng chỉ rộng 10 m", không đúng cho 12-20 m; trường hợp 1 cũng là trần 5 m và B2-50, còn dòng 300, 500m2 là trần 6-8 m và BUFO2-100. Gợi ý thay câu dòng 267: "Nếu đất không đúng 200m2, bảng dưới cho số đèn ở ba quy mô còn lại, cùng mức 300 lux, MF 0,8 cho xưởng sạch, và giữ UF 0,6 để ước lượng thiên về đủ sáng vì trần 6-8 m vẫn cao so với chiều rộng 12-20 m." (phép tính trong bảng giữ nguyên, đã kiểm: 9,62; 14,42; 24,04). (-1 ở tiêu chí Dữ liệu)
- [E1, dòng 239, Trường hợp 1 bước 2] Ghi "góc chiếu 90 hoặc 120 độ" mà không chọn, trong khi lỗi 1 ở dòng 281 dặn phải ghi góc chiếu khi đặt hàng và trường hợp 2 có chọn. Gợi ý: "2. Đèn: B2-50, công suất 50W, quang thông 6.500 lm, góc chiếu 90 hoặc 120 độ, chọn 120 độ cho trần 5 m để vùng sáng các đèn chồng lên nhau trên lưới 3 x 7." (-1 ở tiêu chí EEAT)
- [T8, dòng 243 và dòng 275] Dòng 233 nói B2-50 (IP40) chỉ hợp xưởng khô sạch, nhưng dòng 243 vẫn tính "bụi trung bình (MF 0,7) cần 22 đèn, nhiều bụi như xưởng mộc (MF 0,6) cần 26 đèn" cho chính B2-50, tức gợi ý dùng IP40 ở xưởng bụi. CSV có 4 mẫu 50W IP54 cùng 6.500 lm (BUFO1-50, BUFO2-50, BUFO3-50, BUFO4-50), không có mẫu 50W IP65. Gợi ý thay câu cuối dòng 243: "Nếu xưởng bụi trung bình, bạn đổi sang mẫu 50W IP54 cùng 6.500 lm như BUFO2-50 và tính với MF 0,7 thì cần 22 đèn. Xưởng nhiều bụi như xưởng mộc cần đèn IP65 và tính lại với MF 0,6 theo quang thông của mẫu đó." Dòng 275 sửa thành: "Bụi trung bình hay nhiều bụi thì chọn đèn IP54 hoặc IP65 và tính lại với MF 0,7 hoặc 0,6 như ví dụ trên, số đèn sẽ tăng." Ghi BUFO2-50 vào phần C (URL, 6.500 lm, IP54). (-1 ở tiêu chí Thương hiệu)
- [G12/G13, dòng 27 và dòng 176] Hai câu nối sai logic. Dòng 27: "Cùng là mẫu nhà xưởng 100m2, 300m2 hay 500m2, tỷ lệ dài rộng khác nhau vẫn cho luồng hàng và lưới đèn khác nhau." ("cùng là" đi với ba diện tích khác nhau). Sửa: "Cùng một diện tích, dù 100m2, 300m2 hay 500m2, tỷ lệ dài rộng khác nhau sẽ cho luồng hàng và lưới đèn khác nhau." Dòng 176: "...chiếm khoảng 25-35% tổng chi phí, vì vậy nên để thêm 5-10% ngân sách cho phát sinh." (tỷ lệ hoàn thiện không phải lý do của khoản dự phòng). Sửa: "Phần hoàn thiện gồm điện nước cơ bản, chiếu sáng, thông gió và cửa thường chiếm khoảng 25-35% tổng chi phí. Ngoài các khoản trên, bạn nên để thêm 5-10% tổng ngân sách cho phát sinh." (-1 ở tiêu chí Giọng văn)
- [G2, dòng 17, 42, 114, 279] Ý "tính từ lúc thiết kế, để sau sửa tốn" nhắc ở sapo (dòng 17), H2 thiết kế (dòng 114), H2 đèn (dòng 190), lỗi hay gặp (dòng 279), cộng các câu riêng ở dòng 124, 149. Giữ dòng 17, 124, 149, 190 (mỗi chỗ có nội dung riêng). Dòng 114 sửa thành: "Năm việc dưới đây dễ bị bỏ sót lúc thiết kế: mái, nền, thông gió, phòng cháy và điện." Dòng 279 bỏ vế ", và phần lớn tránh được nếu tính từ lúc thiết kế". Ngoài ra câu đầu dòng 42 "Phần lớn xưởng nhỏ xây mới dùng khung thép tiền chế vì dựng nhanh và dễ mở rộng." gần như chép câu đầu sapo; sửa: "Khung thép tiền chế hợp xưởng 1 tầng cần dựng nhanh, ngân sách hạn chế hoặc muốn nối thêm nhịp sau này." Bảng ý phần C chưa có dòng cho ý này, thêm một dòng "Tính chiếu sáng từ lúc thiết kế | sửa sau khi xây xong; đi lại dây | Bố trí đèn cho nhà xưởng nhỏ". (-1 ở tiêu chí Giọng văn)
- [G8, toàn bài] Đoạn văn không in đậm con số chính nào, chỉ có nhãn danh sách. Gợi ý in đậm: dòng 19 "**20-21 đèn 50W**", "**6 đèn 100W**"; dòng 243 "**21 đèn**" (sau "chọn 3 hàng x 7 đèn ="); dòng 255 "**6 đèn**"; dòng 233 "**chỉ hợp xưởng khô, sạch**". Không in đậm thêm chỗ khác. (-1 ở tiêu chí Giọng văn)
- [S10, phần C] Thiếu mục link chưa xác minh (đánh số nhảy từ 2 sang 4). Thêm: "**3. Link chưa xác minh:** không có; 5 link nội bộ mở được (mã 200) ngày 25/12/2026." (-1 ở tiêu chí Cấu trúc)

## 2b. Cần người dùng quyết định (không tự sửa)
- [file `bai_viet/Bai_mau-nha-xuong-200m2.md`] Bài mới trùng 45% câu chữ với file tiền nhiệm (cùng bài 3603, cùng URL). `kiem_tra_bai.py` báo LỖI nên `phieu_duyet.py` không cho ghi phiếu, kể cả khi bài đạt điểm. Các phương án: a) xóa hoặc chuyển file tiền nhiệm ra khỏi `bai_viet/` (ví dụ thư mục lưu trữ) vì bài mới thay thế nó, rồi chạy lại `kiem_tra_bai.py` và chấm; b) giữ file và viết lại phần trùng của bài mới (tốn công, không cần vì hai file là một bài). (-0, không trừ điểm theo lời giao)

## 3. Kết quả kiểm tra cơ học
- 1 LỖI: trùng 45% với Bai_mau-nha-xuong-200m2 (đã xác nhận có trùng, là file tiền nhiệm, không tính theo lời giao, xem 2b).
- 1 CẢNH BÁO: câu "Giá thực tế nằm giữa hai mức, tùy số lượng và thời điểm đặt hàng" (dòng 261) giống bài khác: câu theo nguyên văn Knowledge 3.2, bỏ qua, dương tính giả.
- Tự đọc: title (S13) đạt, là title 1 đã duyệt ở outline, có chi tiết 100-500m2 và số đèn; sapo (I6) đạt cả (a)-(e): câu đầu trả lời kiểu phổ biến kèm lý do, câu giữa nêu kiểu mái, dầm, gác lửng quyết định chỗ treo đèn, một câu "Bài viết này giúp bạn..." nêu cách làm và lợi ích; G10 đạt, không có câu lộ hậu trường ("Khi tư vấn cho các xưởng 200-300m2, chúng tôi hay gặp..." là kinh nghiệm tư vấn, "Một số đơn vị thi công công bố..." là thông tin thị trường có ích).

## 4. Chưa kiểm tra được
- Định nghĩa chỉ số phòng (dòng 231): đánh giá theo công thức chuẩn K = (D x R) / (H x (D + R)), chưa mở nguồn văn bản nên xếp nên sửa, gợi ý câu không dùng công thức.
- Luật Xây dựng 135/2025/QH15 về miễn giấy phép (FAQ 3): bài chỉ nêu chung, không ghi điều khoản; chưa mở bản gốc, không bắt lỗi.

Đã kiểm: giá B2-50 (1.215.450 / 2.225.759 đồng) và BUFO2-100 (3.570.000 đồng) qua API wc/store; thông số hai model qua CSV 25/12/2026; QCVN 22:2016/BYT trên atld.vn (đủ 8 dòng bảng và 300/500 lux văn phòng); ngưỡng PCCC trong PDF Nghị định 347/2026/NĐ-CP mục 9d, 10; đơn giá Vĩnh Tường (2,5-3,5; 3,5-4,5; 4,5-5,5; hoàn thiện 25-35%; dự phòng 5-10%) và Wedo (1,5-2,2; 2,6-3,4; 30.000 đồng/m2; 2-3 tuần); mọi phép tính bằng Python (19,23/20; 21,98/22; 25,64/26; 5,49/6; 9,62; 14,42; 24,04; 5,25 và 3 W/m²; tiền đèn; điện năng; bảng chi phí); 5 link nội bộ trả 200.

## 5. Điểm làm tốt
- Mỗi kiểu nhà có một lưu ý chiếu sáng riêng, cụ thể (dầm bê tông che sáng, khu dưới gác lửng, đèn trên lối đi kho kệ, mái vòm dùng dây treo chỉnh cao độ): giữ nguyên.
- Ví dụ tính đủ giả định, MF theo môi trường kèm số đèn khi đổi MF, làm tròn lên rồi chia lưới, có lưu ý DIALux.
- Phần chi phí nói rõ là nhân thẳng, nêu vì sao khoảng giá rộng và dặn hỏi phạm vi báo giá.
