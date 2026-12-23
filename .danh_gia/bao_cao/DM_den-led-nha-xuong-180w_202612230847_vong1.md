# ĐÁNH GIÁ DANH MỤC: DM_den-led-nha-xuong-180w.md

Kết luận: CẦN SỬA. Tổng điểm: 87/100. Điểm chờ người dùng: 1. Điểm tính ngưỡng: 88/100 (cần từ 95). Vòng: 1
Kết luận: CAN_SUA (điểm 87/100, điểm tính ngưỡng 88/100, cần từ 95; lỗi bắt buộc 1; vòng 1)

| Tiêu chí | Điểm | Nhận xét ngắn |
|---|---|---|
| Chính xác dữ liệu và kỹ thuật | 19/25 | Giá, số đếm, phép tính, chính sách đúng nguồn; sai nghĩa IP40 ở H2 IP; gợi ý COB/SMD chưa đúng bản chất góc chiếu; ghi chú bảng gán đặc điểm chung cho một model; dòng "dưới 6 m" trỏ sang 150w mâu thuẫn DM 150w |
| Giúp chọn mua | 19/20 | Bảng chọn theo trần, bảng 6 model, kết theo trường hợp tốt; xưởng bụi, ẩm và xưởng cần Ra cao chưa được chỉ hướng cụ thể |
| SEO và technical | 15/15 | Phần A khớp danh_muc.json, title 61 ký tự, meta 155 ký tự, heading đúng outline, link 200 OK |
| Gọn, đúng phạm vi | 6/10 | Câu dẫn khối dưới lặp khối trên; 3 câu trên 30 từ; 2 H2 thiếu câu kết dẫn ý; alt ảnh ghi điều không nhìn thấy |
| Thương hiệu, giọng văn | 15/15 | Vai trò HLB đúng, bảo hành 24 tháng, không câu cấm, xưng hô đúng |
| Mời mua hàng (CTA) | 13/15 | Khối trên, kết đủ kênh; CTA DIALux thiếu kích thước và độ rọi; H2 giá nói "cách nhận báo giá" nhưng không có kênh liên hệ tại chỗ |

## Checklist (mục đạt / mục áp dụng)
- Dữ liệu và kỹ thuật: 8/11, chưa đạt K1, K2, D2 (D7 không áp dụng: danh mục có 6 sản phẩm); D2 còn một điểm chờ người dùng (kích thước)
- Giúp chọn mua: 5/6, chưa đạt C3
- SEO và technical: 8/8
- Gọn: 3/7, chưa đạt G3, G4, G5, G6
- Thương hiệu, giọng văn: 5/5 (T3 không áp dụng: danh mục chỉ một dòng HLB)
- Mời mua hàng: 2/4, chưa đạt A3, A4

## 1. Lỗi bắt buộc sửa

- [H2 "Lắp đèn nhà xưởng 180w ở xưởng bụi, ẩm, nóng: lưu ý IP40", câu đầu, dòng 81] (K1) "IP40 chỉ chặn vật rắn lớn" là sai: chữ số 4 của IP40 là chống vật rắn từ 1 mm trở lên (IEC 60529), không phải "vật rắn lớn" (vật rắn lớn là cấp 1, trên 50 mm). Câu này còn mâu thuẫn với dòng 63 của chính bài ("chống vật rắn từ 1 mm"). Sửa: thay câu đầu bằng
  > IP40 chặn vật rắn từ 1 mm trở lên, không chặn nước và không kín bụi mịn. Cả 6 model đều IP40, nên chỉ hợp xưởng khô, sạch, mái kín như kho thành phẩm, xưởng lắp ráp.

## 2. Nên sửa (agent chính tự sửa)

- [Khối trên câu 2 dòng 16; H2 so sánh đoạn đầu dòng 48; kết, gạch đầu dòng 3 dòng 105] (K2) Bài gắn "chiếu sáng tập trung" cho COB và "chiếu sáng rộng" cho SMD, rồi khuyên COB "hợp khu vực làm việc có chi tiết nhỏ" và "cần ánh sáng dồn xuống khu vực thao tác". Góc chiếu do chóa quyết định, mà cả 6 model đều có chóa 90 độ và 120 độ (dòng 26 bài đã nói đúng); B2-B5 lắp chóa 90 độ cũng dồn sáng xuống. "Hợp chi tiết nhỏ" không có nguồn (việc chi tiết cần độ rọi, Ra, ít chói; bài blog `den-led-highbay-la-gi` còn ghi COB dễ chói hơn khi nhìn thẳng). Gợi ý:
  - Khối trên câu 2: "B1 và B11 dùng chip COB gom sáng thành vài khối lớn, B2, B3, B4 và B5 dùng chip SMD rải đều, tất cả cùng quang thông 23.400 lm."
  - Dòng 48: "Chip COB gom ánh sáng vào vài khối chip lớn (B1 có 4 mắt, B11 có 3 chip), mỗi khối rất sáng nên dễ chói hơn khi nhìn thẳng. Chip SMD gồm nhiều chip nhỏ rải đều trên bảng mạch, ánh sáng trải đều trên mặt đèn. Góc chiếu do chóa quyết định, cả 6 model đều có chóa 90 độ và 120 độ."
  - Kết, gạch 3: "**Muốn kiểu chip COB chiếu rọi tập trung:** B1-180 hoặc B11-180 (4,1-4,2 triệu đồng), chọn chóa theo chiều cao ở bảng trên."
  (-1 ở du_lieu)

- [H2 so sánh: bảng cột Ghi chú dòng 55, 57; câu dòng 65; phần C dòng 130] (D2) Ghi chú gán đặc điểm chung thành điểm riêng của một model:
  - B11-180 "chóa sâu 90 độ hoặc chóa nông 120 độ": trang B1, B2, B3, B4, B5 đều có mục chóa nông 120 độ, chóa sâu 90 độ (mở 23/12/2026). Phần C dòng 130 "chỉ ghi cho B11-180 theo trang sản phẩm" là sai, sửa luôn.
  - B2-180 "Thân nhôm đúc nguyên khối": trang B3-180 cũng ghi "đúc nguyên khối".
  - Dòng 65 "B3 và B2 nặng hơn gần gấp đôi": so B4 là 1,84-1,92 lần, so B5 chỉ 1,56-1,62 lần (tính bằng Python).
  Gợi ý: ghi chú B11 đổi thành "3 chip COB, giá cao nhất"; ghi chú B2 để "-"; dòng 65 thay bằng "Cùng là SMD, B4 (3,8 kg) và B5 (4,5 kg) nhẹ hơn nên dễ treo hơn, B2 (7 kg) và B3 (7,3 kg) nặng khoảng 1,6-1,9 lần. Giá là yếu tố tiếp theo cần tính." Sửa dòng 130 phần C cho khớp. (-1 ở du_lieu)

- [H2 chọn theo trần, bảng dòng "Dưới 6 m" dòng 30] (K2) Dòng này trỏ khách trần dưới 6 m sang danh mục 150w, nhưng DM 150w (đã ĐẠT, đang ở Trang nháp) ghi "Dưới 6 m: 150W thường dư, sàn dễ chói. Nên xem đèn LED nhà xưởng 120w". Khách bấm sang sẽ gặp lời khuyên ngược. DM 150w còn ghi 6-8 m là "tầm chiều cao phổ biến của 150W". Gợi ý:
  - Dòng "Dưới 6 m": "Thường thừa: sàn sáng gắt dưới đèn, tốn điện. Xem [đèn LED nhà xưởng 120w](https://denlednhaxuongcaocap.com/den-led-nha-xuong-120w/)" (link trả 200, kiểm 23/12/2026).
  - Dòng "6-8 m": "Dùng được khi xưởng cần độ rọi cao, bố trí thưa; nhu cầu thông thường xem [đèn LED nhà xưởng 150w](https://denlednhaxuongcaocap.com/den-led-nha-xuong-150w/)".
  Giữ tổng link nội bộ 2-6 theo `kiem_tra_bai.py`. (-1 ở du_lieu)

- [H2 IP40 đoạn 2 câu cuối dòng 83; FAQ 2 câu cuối dòng 117] (C3) Khi danh mục không hợp, bài chưa chỉ hướng dùng được: "hãy xem các danh mục công suất khác trên website và lọc theo cấp IP" vừa chung chung vừa sai thực tế (trang danh mục chỉ có ô sắp xếp, không có bộ lọc IP). Danh mục 150w và 200w có model IP54 (dòng BUFO) và IP65 (Philips, Rạng Đông), cũng có model Ra 80 (`loc_san_pham.py`, CSV 15/12/2026). Không nêu tên model ngoài danh mục (D1), chỉ nói danh mục. Gợi ý:
  - Dòng 83 câu cuối: "Gặp các môi trường này, xem danh mục [đèn LED nhà xưởng 150w](https://denlednhaxuongcaocap.com/den-led-nha-xuong-150w/) và [200w](https://denlednhaxuongcaocap.com/den-led-nha-xuong-200w/), nơi có model IP54 và IP65 ghi rõ ở bảng thông số từng sản phẩm."
  - FAQ 2, hai câu cuối: "Cả 6 model ở đây có Ra trên 70, đủ cho kho và xưởng cơ khí thô. Xưởng cần phân biệt màu như in ấn, may mặc nên chọn đèn Ra từ 80, có ở một số model của danh mục 150w và 200w."
  (-1 ở chon_mua)

- [Câu dẫn khối dưới dòng 22, câu 2] (G3) "Với 23.400 lm mỗi bộ, đèn 180W hợp nhất với xưởng trần cao và diện tích rộng" lặp ý khối trên câu "hợp xưởng ... diện tích từ 1000 m² trở lên, trần cao". Giữ ở khối trên, thay câu ở khối dưới bằng: "Mỗi bộ 180W cho 23.400 lm, nên chiều cao treo và khoảng cách giữa các đèn quyết định sàn đủ sáng hay không." (-1 ở gon)

- [3 câu trên 30 từ] (G4) Gợi ý tách:
  - Dòng 85 (32 từ): "Xưởng có nguồn nhiệt như lò sấy, lò đúc thì treo đèn cách xa nguồn nhiệt, chừa khoảng thoáng quanh thân tản nhiệt. Hãy gửi điều kiện lắp đặt cho HLB trước khi chọn model."
  - Dòng 93 (33 từ): "Sau 15 ngày, trong thời hạn bảo hành, HLB sửa chữa hoặc thay linh kiện lỗi trong khoảng 10-15 ngày. Chi phí tháo lắp và vận chuyển khi bảo hành do HLB chịu."
  - Dòng 101 (33 từ): "Xưởng trần dưới 6 m nên xem công suất nhỏ hơn, trần trên 13 m nên xem công suất lớn hơn. Xưởng ẩm, nhiều bụi cần model có cấp IP cao hơn IP40."
  Sau khi tách, mỗi đoạn vẫn 2-4 câu (đã đếm). (-1 ở gon)

- [Cuối H2 giá dòng 75; cuối H2 bảo hành dòng 97] (G5) H2 giá kết bằng "Giá luôn ghi theo từng model, nên sau khi chọn được model ở mục trên, báo giá sẽ nhanh hơn", không dẫn sang H2 IP40; H2 bảo hành kết bằng câu giao hàng, không có câu chốt. Gợi ý:
  - Thay câu cuối dòng 75 (gộp luôn sửa A4 bên dưới): "Để nhận báo giá theo số lượng, khách hàng chỉ cần gửi model quan tâm và số bộ qua hotline 0967569588 (Zalo cùng số). Trước khi chốt model, hãy kiểm tra môi trường lắp, vì cả 6 model đều IP40."
  - Thêm cuối H2 bảo hành (thành đoạn 2 câu với câu giao hàng, hoặc đoạn mới cùng câu khác): "Chính sách giống nhau cho cả 6 model, nên chọn model chỉ cần dựa vào chiều cao trần, môi trường và ngân sách."
  (-1 ở gon)

- [Ảnh dòng 44, 77] (G6) Mô tả, alt ghi điều ảnh không cho thấy: "dùng cho xưởng trần cao", "chọn theo chiều cao trần" (B3-180), "giá tham khảo" (B2-180). Ảnh là ảnh sản phẩm website. Gợi ý: dòng 44 mô tả "Đèn LED nhà xưởng 180w model B3-180", alt "Đèn LED nhà xưởng 180w B3-180"; dòng 77 alt "Đèn LED nhà xưởng 180w B2-180". Giữ tên file. (-1 ở gon)

- [Kết, đoạn CTA dòng 107] (A3) Dịch vụ DIALux theo Knowledge mục 1 cần "kích thước nhà xưởng và độ rọi yêu cầu"; bài chỉ xin "diện tích". Gợi ý câu đầu: "Gửi cho HLB kích thước xưởng (dài x rộng), chiều cao trần, độ rọi mong muốn nếu có, môi trường (khô, ẩm hay nhiều bụi) và số lượng." (-1 ở cta)

- [H2 "Giá đèn LED nhà xưởng 180w và cách nhận báo giá theo số lượng", dòng 75] (A4) Heading hứa "cách nhận báo giá" nhưng đoạn không có kênh liên hệ, khách phải kéo xuống cuối trang. Sửa bằng câu viết sẵn ở mục G5 ngay trên (có hotline, Zalo). (-1 ở cta)

## 2b. Cần người dùng quyết định

- [H2 so sánh, dòng thông số chung dòng 61] Cả 6 trang sản phẩm đều ghi kích thước "Ø500 x H800 (mm)" dù cân nặng từ 3,8 kg (B4) tới 8 kg (B1) và kiểu thân khác nhau (đế vuông, đế tròn, 3 trụ). Nhiều khả năng trang sản phẩm dùng chung một mẫu, nhưng chỉ HLB biết kích thước thật. Phương án: a) giữ "Ø500 x H800 mm" theo trang sản phẩm; b) bỏ kích thước khỏi dòng thông số chung cho tới khi người dùng xác nhận kích thước từng model (và sửa trang sản phẩm). (-1, đã tính vào điểm chờ người dùng)

## 3. Kết quả kiểm tra cơ học

`python tools/kiem_tra_bai.py danh_muc/DM_den-led-nha-xuong-180w.md --gon`: 0 lỗi, 3 cảnh báo.
- 3 cảnh báo "Heading không có trong outline" cho 3 H3 FAQ (dòng 111, 115, 119): dương tính giả, outline mục 4 ghi 3 câu hỏi FAQ dạng gạch đầu dòng, cùng nội dung và thứ tự.
- Khối trên 92 từ, không H1, link nội bộ 5, link ngoài 0, CTA Liên hệ 1. Title 61 ký tự, meta 155 ký tự (đếm lại bằng Python).
- Tính lại bằng Python: 23.400 x 0,8 x 0,7 / 64 = 204,75 (205 lux), / 49 = 267,4 (267 lux); 1.000 / 64 = 15,6 (16 đèn), 1.000 / 49 = 20,4 (21 đèn); 0,18 kW x 10 h x 26 ngày = 46,8 kWh; 23.400 / 180 = 130 lm/W. Đều đúng.
- Giá 6 model, số đếm "6 model", khoảng giá 1,7-4,2 triệu (SMD 1,7-3,2, COB 4,1-4,2), "dưới 2,5 triệu" khớp `san_pham.md`. Cân nặng, điện áp vào (B1 165-265 VAC, 5 model còn lại 90/120-295 VAC), nhiệt độ màu 2700-3500K và 5500-6700K, 4 mắt COB (B1), 3 chip COB (B11), bộ nguồn trên thân (B3), độ cao 10-13 m, khoảng cách 7-8 m khớp 6 trang sản phẩm mở 23/12/2026.
- Chính sách (bảo hành 24 tháng, 15 ngày đổi mới còn tem, 10-15 ngày xử lý, phí 10% đổi theo nhu cầu kèm điều kiện còn mới, giao miễn phí trên 5 triệu trong 10 km Xuân Đỉnh, hàng mẫu tối đa 2, chiết khấu không nêu mức, danh sách hãng chip và nguồn) khớp Knowledge 1, 1.1. Bảng IP khớp file 1 mục 5.3.
- 6 link nội bộ, Liên hệ đều trả 200, không chuyển hướng.

## 4. Chưa kiểm tra được

- Không có. SERP đã đọc (`serp_bao_cao.md`, 5 file trang top): intent chọn mua, trang top chưa có bảng chọn theo trần; bố cục bài phục vụ đúng intent.

## 5. Điểm làm tốt

- Bảng chọn theo chiều cao trần có cả hai chiều "thừa" và "thiếu", kèm ước tính độ rọi có giả định UF, MF rõ ràng và câu nhắc tính DIALux: đây là góc trang top chưa có.
- Bảng 6 model 5 cột, gọn trên điện thoại; thông số chung nói một lần, không lặp ở từng dòng.
- Nội dung cũ sai đã bỏ sạch (65000 giờ, 85Ra, chiết khấu 25-45%, bảng ghi nhầm 150w, hotline cũ), phần C ghi đủ lý do.
- Phát hiện và xử lý đúng chỗ trang B11-180 ghi nhầm "700-3500K" và B1-180 khác dải điện áp.
- Chính sách bảo hành, đổi trả viết đúng cả hai điều kiện (hàng lỗi còn tem; đổi theo nhu cầu còn mới, chưa dùng).
