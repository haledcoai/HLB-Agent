---
name: kinh-nghiem-cham-danh-muc
description: Kinh nghiệm thực tế khi chấm DM_*.md (dương tính giả của script, chỗ hay sót, cách kiểm nhanh)
metadata:
  type: project
---

- Script báo "0.6" sai định dạng số ở câu có từ khóa chính: dương tính giả khi outline chốt giữ nguyên dạng từ khóa ("0.6m").
- Script báo FAQ H3 "không có trong outline" khi outline ghi câu hỏi FAQ dạng gạch đầu dòng: đối chiếu tay, thường là dương tính giả.
- Danh mục đề xuất: URL dự kiến có thể bị WordPress chuyển 301 sang bài blog cùng slug ở /tu-van/ (kiểm bằng curl -L -w url_effective); nhắc ghi vào phần C.
- Hay sót: bảng chọn của danh mục mâu thuẫn với bài blog anh em đã đăng (ví dụ bài 1m2): luôn so bảng chọn với Bai_*.md cùng nhóm.
- Hay sót: từ khóa phụ outline chỉ nằm trong tên file ảnh, alt, không có trong chữ: đếm bằng Python trên phần B.
- Câu gợi ý viết sẵn ở vòng trước phải tự đếm từ (~20) và so với khối trên trước khi đưa, tránh vòng sau tự bắt lỗi chính câu mình gợi ý.
- Hay sót (100w, 22/12): giải thích IP40 sai ("vật rắn lớn"); đổi trả theo nhu cầu bỏ điều kiện còn mới, chưa dùng; bảng chọn trần mâu thuẫn câu "trên X m xem công suất khác".
- Danh mục có thể chứa model công suất khác (B11-50 trong 100w): so số đếm bài với lưới, xếp 2b.
- Script báo "X lm/đồng ghi cho model Y" ở câu khoảng giá hoặc chênh lệch (A đến B, chênh tới X): thường dương tính giả, tính lại.
- Hay sót: bảng chọn theo trần liệt kê model theo góc chiếu nhưng sót model có nhiều mức góc (vd HB03L 45/60/90/120): so từng dòng với --tra.
- Hay sót: "rửa vòi áp lực cần IP65" (IP65 chỉ tia nước, tia mạnh cần IP66); giá trong câu phải viết triệu đồng 1 số lẻ.
- Trang sản phẩm B-series: phần mô tả ghi "hệ số công suất nguồn 0.98" nhưng bảng thông số và CSV ghi ">0,95"; bắt khi bài ghi 0,98 (DM 80w, 22/12/2026).
- Trang sản phẩm có mục "Lưu ý" (vd B1-80 khuyên chóa nông 120 độ): so với gợi ý chọn model của bài. Kích thước, cân nặng nằm ở dòng 181-184 khi tách text trang.
- Vòng 2 hay sót: agent sửa thân bài nhưng quên câu tương ứng ở H2 kết (mốc trần, lý do chọn hãng); luôn đọc lại kết dù `khac` không báo đổi.
- Python -I bỏ qua PYTHONIOENCODING; in tiếng Việt dùng `python -X utf8`.
- Kiểm HTML thật khi nghi lỗi định dạng: python -c "import sys;sys.path.insert(0,'tools');import danh_muc;print(danh_muc.noi_dung('<file>')[2][:400])".
- Bảng chọn theo trần: kiểm thêm mỗi dòng có model IP65 không (xưởng bụi ở tầm trần "đúng tầm" hay bị bỏ trống).
- Lệnh nhanh: kiem_tra_bai.py --gon; curl các link nội bộ; phieu_duyet.py nhan trước khi đặt nhãn.
- phieu_duyet.py ghi: lặp cờ --van-de cho từng vấn đề (một cờ nhiều giá trị bị báo unrecognized arguments).
- Vòng 2: agent sửa thêm câu vào đoạn (quy số bộ, tách câu dài) hay làm đoạn thành 5 câu; đếm câu mỗi đoạn đã đổi (DM 80w, 22/12).
- Script báo "BNX-50: IP54/65000" ở câu "Chọn A khi..., chọn dòng HLB khi cần IP54..." là dương tính giả (gán nhầm model trong cùng dòng).
- Hay sót (DM 50w, 22/12): khối trên gán IP54 cho "nhiều bụi" (đúng là bụi vừa); giá trong câu chưa viết triệu đồng; CTA DIALux thiếu kích thước, độ rọi.
- Hay sót (DM 150w, 23/12): câu "Chọn A khi..." so giá IP54 với IP65 sai (Philips IP65 rẻ hơn BUFO); luôn so từng lý do chọn hãng với giá thật của hãng kia.
- Câu khối trên viết sẵn để gợi ý: không gộp "nhiều bụi hoặc ẩm" vào "IP54, IP65"; tách bụi vừa IP54, bụi nhiều/ẩm IP65 (DM 150w vòng 2 tự bắt lỗi câu mình gợi ý).
- Hay sót (DM 200w, 23/12): kết/bảng ở mốc trần "cận trên" gợi ý cả model lm thấp nhất; lý do "Chọn Rạng Đông" bị Philips rẻ hơn cùng Ra lấn át (tìm điểm riêng thật, vd 4000K).
- Danh mục con trong danh_muc.json có thể rỗng (dien-quang-200w): curl tìm "Không tìm thấy sản phẩm" trước khi bắt lỗi thiếu hãng.
- Khối trên câu "mỗi model ghi giá, IP... để bạn lọc": trang danh mục chỉ có ô sắp xếp, không bộ lọc; kiểm HTML (curl -A Mozilla, tìm orderby/widget_layered).
- Hay sót (DM 240w, 23/12): bảng góc chiếu gán 120 độ cho trần 8-12 m, "120 độ làm tối giữa hai đèn" (ngược: góc hẹp mới tối giữa); so Bai_cach-chon dòng 73-91.
- Câu gợi ý viết sẵn về bảo hành: không mở bằng "lắp đúng môi trường khô..." (thêm điều kiện ngoài file 2, T2); DM 240w vòng 2 tự bắt lỗi câu mình gợi ý.
- Gợi ý "trên X m xem công suất lớn hơn": so lm của danh mục đích (250W chỉ hơn 240W 4%); kiểm "dưới X m" với danh mục công suất kế cận.
- Hay sót (DM 180w, 23/12): dòng "dưới X m" trỏ sang DM công suất thấp hơn mà chính DM đó lại khuyên xuống nữa; grep bảng chọn DM anh em (danh_muc/DM_*.md).
- B-series: mọi trang đều có chóa 90/120, "đúc nguyên khối" (B2, B3), kích thước Ø500 x H800 dùng chung; ghi chú bảng gán riêng một model là sai.
- Hay sót: "COB tập trung, SMD rộng" rồi khuyên COB cho khu thao tác; góc chiếu do chóa, ghi K2 NS.
- Quy tắc D4 (23/12/2026): ngày gắn với giá/thông số trong phần B là BB; ngày ở phần C (nguồn) không tính. Grep "/20" trong phần B. Bỏ cụm "Giá tham khảo tại thời điểm X:" hay để lại câu đầu H2 thiếu chủ ngữ ("Thấp nhất là...").
- "Giá niêm yết" gắn với giá sau khuyến mãi (website còn giá gốc gạch ngang) là đúng Knowledge 3.2, không bắt lỗi; lấy giá cả danh mục nhanh: API wc/store/v1/products?category=<term id>&per_page=50.
- Chú giải "(cấp bảo vệ chống bụi, chống nước)" không đặt ngay sau IP40 (số 0 là không chống nước); FAQ ghi "như bảng ở trên" thì kiểm bảng có đúng cột đó không (DM 150w vòng 4).
- Gợi ý tách câu dài: đếm luôn số câu của cả đoạn sau khi tách (quá 4 thì gợi ý tách đoạn); DM 50w vòng 4 tự bắt lỗi câu mình gợi ý.
- Bỏ mức tối thiểu 100 sản phẩm (23/12/2026): kiểm thêm FAQ có lời mời gửi cấu hình, số lượng dự kiến (Knowledge mục 1).
- Đổi cấp IP của model (DM 240w vòng 6: IP40 sang IP54): rà cả chỗ không ghi IP, gồm hệ số bảo trì ở FAQ diện tích (bụi vừa 0,7), câu tóm H2 kết, câu kết H2 IP.
- Tách đoạn khi sửa (DM 240w vòng 7) hay để lại đoạn 1 câu: đếm câu cả hai đoạn sau khi tách (2-4 câu).
- Đổi riêng SEO title (50w-100w vòng 6, 23/12): title nêu tên hãng, dòng thì so với nhóm model đông nhất trong bài (hay sót B-series); phần C hay còn ghi title cũ, số ký tự cũ; thử title gợi ý bằng tieu_de.trung_khuon.
- Đổi bảng sang hai cột giá (180w, 200w, 23/12/2026): ghi chú "Giá thấp nhất" trùng tên cột; phần C hay còn giá cao nhất, tỷ lệ, ngày CSV cũ.
- Đổi sang hai mức giá (120w, 150w, 23/12): hay sót khoảng giá cũ ở phần C, tỷ lệ "gấp X lần" lấy giá cao nhất chia giá thấp nhất của hai model, và "trong bảng" ở H2 không có bảng. B6-B9, BUFO 150W chỉ có một mức giá.
- Thêm câu "HLB tìm model hãng khác" (100w, 120w vòng 9, 23/12): hay thành đoạn một câu hoặc làm đoạn IP dồn 4 mức; xem câu mời có gộp với câu kết H2, mức IP có gạch đầu dòng không.
- Đổi heading H2 cấp IP (50w, 80w vòng 9, 23/12): hay sót câu kết H2 liền trước còn dẫn theo heading cũ ("khi nào chọn IP54") và khối trên còn ghi "hợp xưởng khô" cho cả công suất.
- Bỏ giới hạn IP theo hàng đang đăng (180w, 240w, 23/12/2026): hay quên khối trên ("dòng đèn 180W hợp kho khô, sạch") và FAQ lặp câu đặt cấp IP; script không bắt "1000 m²", "m2", grep tay.

**Why:** rút từ lần chấm DM_den-chong-chay-no-0-6m vòng 1 (25/11/2026).
**How to apply:** dùng ở bước kiểm tra cơ học và đối chiếu dữ liệu của mỗi lần chấm danh mục.
- Viết lại để hết trùng câu chữ (150w vòng 9, 23/12): hay sinh câu sai kiến thức ("số đèn không suy ra từ m²", "góc rộng đỡ chói", "ánh sáng vàng đỡ mỏi mắt"), câu dẫn bảng tả sai cột giá, đoạn 5 câu/1 câu; đọc từng câu mới.
- Đếm câu bằng regex tách theo dấu ":" đếm thừa câu (định nghĩa "Độ rọi (lux) là...: ..."); đọc lại tay đoạn báo 4-5 câu.
- Danh mục một model (300w, 23/12/2026): kiểm chú giải linh kiện ở FAQ (chấn lưu khác bộ kích), MF có khớp môi trường IP của đèn không, phép so hai công suất có chung tầm treo không (đối chiếu bảng trần DM 200w, 240w).
- Hay sót (DM 250w, 23/12): câu giải thích chênh giá hai model gán cho IP dù cả hai cùng IP; FAQ "dùng hai mẫu cho hai khu" ghép model khác tầm treo; cct B1/B2/B4 là 5000-6700K, các B khác 5500.
- Vòng 2 (DM 250w): agent tách câu gợi ý gộp thành câu riêng làm đoạn 5 câu, rút câu dài chưa đủ 30 từ; đếm lại bằng Python. cct Philips/Rạng Đông không có trong CSV, curl trang tìm "\d{4}K".
- Lấy thông số trang sản phẩm nhanh: script tải 10 trang, in dòng sau nhãn "Điện áp vào/Góc mở/Kích thước/Cân nặng" (giá trị ô nằm dòng kế).
- Viết lại hết trùng (200w vòng 9, 23/12): so câu mới với câu cũ trong `khac` để bắt thông tin bị rơi (ghi chú "tính từ số công bố", gợi ý trắng/vàng, môi trường ở danh sách gửi) và câu "mỗi model một mức" (kiểm trường cct trong san_pham.json).
- Cập nhật thêm sản phẩm (DM 200w, 30/12): agent sửa số đếm đủ nhưng hay quên bảng theo trần và câu "Chọn hãng A khi..."; so từng mẫu mới (góc, lm, giá) với gợi ý cũ. san_pham.md có thể tạo từ CSV cũ, lấy bảng thông số trực tiếp từ trang.
