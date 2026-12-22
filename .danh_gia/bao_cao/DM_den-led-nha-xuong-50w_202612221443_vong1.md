# ĐÁNH GIÁ DANH MỤC: DM_den-led-nha-xuong-50w.md

Kết luận: CẦN SỬA. Tổng điểm: 87/100. Điểm chờ người dùng: 0. Điểm tính ngưỡng: 87/100 (cần từ 95). Vòng: 1
Kết luận: CAN_SUA (điểm 87/100, điểm tính ngưỡng 87/100, cần từ 95; lỗi bắt buộc 1; vòng 1)

| Tiêu chí | Điểm | Nhận xét ngắn |
|---|---|---|
| Chính xác dữ liệu và kỹ thuật | 21/25 | Giá, IP, góc chiếu, tuổi thọ, số đếm khớp 17/17. Khối trên gán IP54 cho "nhiều bụi" (BB); bảng chọn để lắp ráp ở lưới thưa; FAQ điện năng nói "chưa tính hao driver" |
| Giúp chọn mua | 19/20 | Bảng chọn theo trần, bảng so sánh, nói rõ khi nào 50W không đủ và khi nào cần IP65. Đoạn màu ánh sáng chỉ liệt kê, không gợi ý chọn |
| SEO và technical | 13/15 | Đúng danh mục cha, title 58, meta 154, H2 đúng outline, 5 link sống. Thiếu từ khóa phụ lowbay/highbay 50w trong chữ; một câu dẫn link mô tả sai trang đích |
| Gọn, đúng phạm vi | 7/10 | Hai câu rỗng ở khối trên, 5 câu 31-34 từ, thân bài không in đậm; giá trong câu chưa viết theo triệu đồng; alt ảnh B7-50 gọi là lowbay |
| Thương hiệu, giọng văn | 13/15 | Bảo hành đúng thời hạn, Philips theo từng model. Cụm "đèn của hãng" mơ hồ; mục "Phạm vi" bảo hành áp chung mọi hãng |
| Mời mua hàng (CTA) | 14/15 | CTA đủ hotline, Zalo, email, Liên hệ, nói gửi gì nhận gì. DIALux miễn phí cần kích thước xưởng và độ rọi yêu cầu, CTA chỉ xin diện tích |

## Checklist (mục đạt / mục áp dụng)
- Dữ liệu và kỹ thuật: 9/11, chưa đạt K1, K2 (D7 không áp dụng vì danh mục có 17 sản phẩm)
- Giúp chọn mua: 5/6, chưa đạt C2
- SEO và technical: 6/8, chưa đạt S4, S7
- Gọn: 4/6, chưa đạt G4, G6
- Thương hiệu, giọng văn: 4/6, chưa đạt T2, T3
- Mời mua hàng: 3/4, chưa đạt A3

## 1. Lỗi bắt buộc sửa

- [Khối trên, đoạn 1, câu 3] (K2, du_lieu, -2) "trong đó có dòng IP54 cho khu vực nhiều bụi" là gợi ý sai cấp IP: IP54 (chống bụi một phần) hợp **bụi vừa**; bụi nhiều cần IP65 (`cham_chung.md` mục 5: khô sạch IP40, bụi vừa IP54, bụi nhiều IP65). Câu này còn mâu thuẫn với chính H2 IP54 của trang ("IP54... hợp xưởng có bụi vừa"; "Xưởng gỗ, dệt, xi măng, bột... cần IP65 trở lên"). Sửa: viết lại đoạn 1 khối trên, gộp luôn sửa ở mục 2 (bỏ câu rỗng, thêm từ khóa phụ, ngắt câu 33 từ):

  > Đèn LED nhà xưởng 50w hợp với xưởng nhỏ, kho và khu lắp ráp có trần thấp, treo ở độ cao khoảng 3-5 m. Danh mục gồm đèn highbay 50w, đèn lowbay 50w và đèn công nghiệp 50w của Philips, Rạng Đông, Điện Quang. Đi cùng ba hãng này là 14 model HLB phân phối, trong đó 4 model BUFO đạt IP54 cho khu vực bụi vừa hoặc có nước bắn.

  Đoạn 2 khối trên (bỏ câu "Mỗi mẫu đều có giá niêm yết và thông số riêng."):

  > Gửi kích thước xưởng, chiều cao trần và số lượng qua hotline 0967569588 (có Zalo), chúng tôi tư vấn model phù hợp và báo giá theo số lượng.

  Khối trên mới: 99 từ (đã đếm bằng Python), câu 20-28 từ, từ khóa chính vẫn ở câu đầu.

## 2. Nên sửa (agent chính tự sửa)

- [H2 "Cách chọn...", bảng chọn dòng 3-4 m và đoạn ngay dưới bảng] (K2) Bảng ghi "Kho, hầm xe, xưởng lắp ráp nhẹ" với 16-25 m² mỗi đèn. Ước tính bằng Python với 4.570-5.310 lm, UF 0,8, MF 0,8 cho ra khoảng 117-212 lux, hợp kho và hầm xe nhưng thường thiếu cho khu lắp ráp. Câu "50W không đủ khi... công việc cần độ rọi cao như lắp ráp linh kiện nhỏ" cũng chưa chính xác: đặt đèn 50W dày hơn vẫn là một cách xử lý. Không thêm mức lux vì chưa có nguồn đã đối chiếu. Gợi ý: ô Ghi chú dòng 3-4 m đổi thành "Kho, hầm xe, lối đi". Câu ở đoạn dưới bảng thay bằng: "50W không đủ khi trần trên 6 m hoặc khi mỗi đèn phải phủ hơn 25 m². Xưởng lắp ráp cần sáng hơn kho nên phải đặt đèn 50W dày hơn lưới 4-5 m hoặc chọn công suất lớn hơn, lúc đó bạn nên xem [đèn LED nhà xưởng 80w](https://denlednhaxuongcaocap.com/den-led-nha-xuong-80w/)." (-1 du_lieu)
- [FAQ "Đèn nhà xưởng 50w tiêu thụ bao nhiêu điện mỗi tháng?", câu 1] (K1) "chưa tính phần hao nhỏ của driver" dễ gây hiểu sai: công suất ghi trên bộ đèn liền driver là công suất tiêu thụ của cả bộ. Câu 1 còn dài 32 từ. Gợi ý: "Một bộ đèn 50W bật 12 giờ mỗi ngày dùng khoảng 18 kWh mỗi tháng (0,05 kW x 12 giờ x 30 ngày, ước tính theo công suất ghi trên đèn)." Câu cuối (33 từ) tách thành: "Xưởng chạy 2-3 ca thì nhân theo số giờ bật thực tế. Sau đó nhân với đơn giá điện trong hợp đồng của xưởng để ra tiền điện." (-1 du_lieu)
- [H2 "Cách chọn...", đoạn "Về màu ánh sáng..."] (C2) Đoạn chỉ liệt kê dải nhiệt độ màu của từng hãng, chưa nói xưởng nào chọn màu nào, nên khách phải tự đoán. Dòng cuối đoạn còn thừa dấu cách. Gợi ý viết lại: "Xưởng sản xuất và kho thường chọn ánh sáng trắng 5500-6700K để nhìn rõ chi tiết, mẫu nào trong danh mục cũng có mức này. Cần ánh sáng trung tính 4000K thì có Rạng Đông HB02L; khu cần ánh sáng dịu như văn phòng trong xưởng chọn ánh sáng vàng 2700-3500K (dòng BUFO, B-series, B8 DX), 3200K (Philips BNX-50) hoặc 3000K (Rạng Đông HB02L)." Đối chiếu `san_pham.json`: Philips 6500K/3200K, Điện Quang 6500K/2700K, Rạng Đông 6500K/4000K/3000K, mẫu HLB 2700-3500K, 5500-6700K. (-1 chon_mua)
- [Toàn phần B] (S7) Từ khóa phụ outline "đèn lowbay 50w", "đèn highbay 50w" đếm bằng Python trên chữ phần B (bỏ dòng [ẢNH]) ra 0 lần, chỉ có trong alt. Khối trên hiện viết "đèn highbay, lowbay và đèn công nghiệp 50w". Gợi ý: dùng câu khối trên ở mục 1 (đã có cả hai cụm), không chèn thêm chỗ khác. (-1 seo)
- [H2 "Giá đèn LED nhà xưởng 50w...", đoạn 1, câu 3] (S4) "Muốn tra giá theo hãng ở nhiều mức công suất" mô tả sai trang đích. Bài /tu-van/bao-gia-den-led-nha-xuong-50w/ chỉ nói 50W (title trang: "Bảng giá đèn Led nhà xưởng 50W..."). Gợi ý: "Muốn xem bảng giá đèn 50W xếp theo từng thương hiệu, bạn đọc bài [bảng giá đèn LED nhà xưởng 50W các thương hiệu](https://denlednhaxuongcaocap.com/tu-van/bao-gia-den-led-nha-xuong-50w/)." (-1 seo)
- [Khối trên, H2 "Cách chọn...", FAQ 1] (G4) Câu và cách trình bày:
  - Khối trên có 2 câu rỗng: "Đây là mức công suất đủ sáng mà không phải đầu tư công suất lớn." và "Mỗi mẫu đều có giá niêm yết và thông số riêng." Bỏ cả hai, theo câu viết sẵn ở mục 1.
  - Có 5 câu dài 31-34 từ (chuẩn 15-30): khối trên câu 3 (33 từ, đã xử lý ở mục 1); FAQ 1 có 2 câu (32, 33 từ, đã xử lý ở mục K1 trên); H2 chọn, đoạn 1, câu 2 (34 từ); H2 chọn, đoạn Ra, câu 1 (33 từ). Tách hai câu còn lại:
    - "Ở độ cao này, khoảng cách giữa hai đèn thường là 4-5 m. Mỗi đèn vì vậy phủ khoảng 16-25 m² (ước tính theo lưới đèn, chưa tính độ rọi yêu cầu của từng loại xưởng)."
    - "Xưởng cần phân biệt màu nên chọn chỉ số hoàn màu Ra từ 80 trở lên (Ra theo thang 100, càng cao màu càng đúng). Philips và Rạng Đông đạt 80, Điện Quang trên 80."
  - Thân bài ngoài mục bảo hành không có chữ in đậm, khách lướt khó bắt ý. In đậm 3-5 ý chính, ví dụ "**50W không đủ khi trần trên 6 m**", "**IP54 hợp xưởng có bụi vừa hoặc có nước bắn**", "**cần IP65 trở lên**".

  (-1 gon)
- [H2 "Giá...", đoạn 1, câu 1] (G4) Giá trong câu viết đủ đến đồng ("từ 289.000 đến 3.740.000 đồng"). `cham_chung.md` mục 6: giá trong câu viết theo triệu đồng một chữ số thập phân, giá đủ đến đồng để ở bảng. Gợi ý: "Toàn bộ 17 mẫu trong danh mục có giá từ khoảng 0,3 đến 3,7 triệu đồng mỗi bộ (giá tham khảo tại thời điểm 22/12/2026)." (-1 gon)
- [H2 "Cách chọn...", ảnh 1] (G6, R1) Alt "đèn lowbay 50w cho nhà xưởng trần thấp" và mô tả "dùng cho nhà xưởng trần thấp" nói điều ảnh không cho thấy. Website gọi model này là "Đèn LED công nghiệp B7-50", không gọi là lowbay (trong danh mục, chỉ B8 DX-50 mang tên lowbay). Gợi ý: `[ẢNH: Đèn LED công nghiệp B7-50 công suất 50W | alt: Đèn LED công nghiệp B7-50 công suất 50W | tên file: den-led-cong-nghiep-b7-50-cho-xuong-tran-thap.jpg]`. Alt ảnh BUFO1-50 ("cho khu vực bụi") cũng nên đổi thành "Đèn LED nhà xưởng BUFO1-50 công suất 50W, cấp IP54". (-1 gon)
- [H2 "So sánh...", đoạn "Chọn Điện Quang..."; H2 kết, câu 3] (T3) Cụm "đèn của hãng" dùng riêng cho Philips, Rạng Đông. Điện Quang cũng là hãng, và cụm này ngầm đặt các dòng HLB phân phối ra ngoài nhóm có thương hiệu. Câu chọn dòng HLB cũng chưa nêu giới hạn ngay tại chỗ. Gợi ý:
  - "Chọn Philips BNX-50 hoặc Rạng Đông HB02L khi muốn mua theo thương hiệu Philips, Rạng Đông, cần Ra 80 và thêm màu 3200K, 4000K hoặc 3000K. Chọn dòng BUFO, B-series, B8 DX khi cần nhiều kiểu chóa, góc chiếu, IP54 hoặc tuổi thọ công bố 50.000-65.000 giờ, đổi lại Ra trên 70."
  - Câu kết thay "còn cần đèn của hãng thì chọn Philips BNX-50 hoặc Rạng Đông HB02L" bằng "còn muốn mua theo thương hiệu Philips hoặc Rạng Đông thì chọn BNX-50 hoặc HB02L".

  (-1 thuong_hieu)
- [H2 "Bảo hành...", gạch đầu dòng "Phạm vi"] (T2) Phạm vi "driver và chip LED, cần giấy tờ bảo hành" là chính sách của dòng BUFO, B-series, B8 DX (Knowledge 1.1), nhưng câu đang viết chung cho mọi hãng. Gợi ý: "- **Phạm vi (dòng BUFO, B-series, B8 DX):** linh kiện driver (bộ nguồn) và chip LED, cần giấy tờ bảo hành. Đèn Philips, Rạng Đông, Điện Quang bảo hành theo chính sách của từng hãng." (-1 thuong_hieu)
- [H2 kết, đoạn CTA] (A3) Theo Knowledge mục 1, HLB tính DIALux miễn phí "khi khách gửi kích thước nhà xưởng và độ rọi yêu cầu", nhưng CTA chỉ xin diện tích. Gợi ý: "Bạn gửi cho HLB kích thước xưởng (dài x rộng), chiều cao trần, môi trường (khô, bụi, ẩm), số lượng và mức độ rọi mong muốn nếu có. HLB gửi lại đề xuất model, báo giá theo số lượng và bố trí đèn tính bằng DIALux miễn phí." (-1 cta)

## 2b. Cần người dùng quyết định

Không có.

## 3. Kết quả kiểm tra cơ học

`python tools/kiem_tra_bai.py danh_muc/DM_den-led-nha-xuong-50w.md --gon`: 0 lỗi, 4 cảnh báo. Khối trên 110 từ, khối dưới 1.548 từ, 5 link nội bộ, 0 link ngoài, có link Liên hệ, đã so với 5 bài top SERP.
- Dòng 87 "Philips bảo hành theo từng model, không viết chung 24 tháng" là dương tính giả: câu trong bài đã ghi đúng "Philips bảo hành theo từng model".
- Dòng 105, 109, 113 "H3 FAQ không có trong outline": outline ghi FAQ dạng gạch đầu dòng. FAQ 1 và FAQ "đặt cấu hình" khớp ý outline. FAQ "thay đèn cao áp" được thay bằng FAQ đổi công suất, lý do (không có nguồn hãng) đã ghi ở phần C. Lệch ở FAQ chỉ là cảnh báo và có lý do đúng quy tắc không bịa, nên không trừ điểm.
- Tự kiểm thêm: SEO title 58 ký tự, meta 154 ký tự (đếm bằng Python). Từ khóa chính đứng đầu meta. 6 link (gồm Liên hệ) đều trả 200, không bị chuyển hướng (curl -L).

Đối chiếu dữ liệu (Python trên `san_pham.json`):
- 17 sản phẩm: Philips 1, Rạng Đông 1, Điện Quang 1, HLB 14. IP54 có 4 (BUFO1-4), IP40 có 13.
- HLB IP40 có 10 model, giá 748.000-3.400.000. BUFO giá 2.550.000-3.740.000. Cả danh mục 289.000-3.740.000. Khớp bài.
- Góc chiếu: Philips 120, Rạng Đông 110, Điện Quang 120, B8 DX 120, các B khác 90/120, BUFO 60/90/120. Khớp bảng.
- Tuổi thọ 30.000 / 25.000 / 20.000 / 50.000-65.000, Ra 80 / 80 / >80 / >70. Khớp.
- Phép tính 20.000/(12 x 365) = 4,57; 50.000/(12 x 365) = 11,42; 0,05 x 12 x 30 = 18 kWh. Đúng.
- Phần A khớp `danh_muc.json` (ID 84, link, slug). Từ khóa không có tên hãng nên viết cho danh mục cha là đúng Bước 0.
- Ý sai của nội dung cũ (130 lm/W, 65000 giờ, tiết kiệm 70%, CRI > 85, ISO, chiết khấu 45%, 30+ mẫu, Duhal, Daxinco, hotline 0332599699, dự án) không còn trong phần B.

## 4. Chưa kiểm tra được

- Không mở lại từng trang sản phẩm trong phiên chấm. Giá, thông số đối chiếu theo `san_pham.json` và `san_pham.md` đọc 22/12/2026; phần C ghi đã đối chiếu API cửa hàng, khớp 17/17.
- Mức lux cho khu lắp ráp: chưa có giá trị đã đối chiếu trong `tieu_chuan_da_kiem.csv` (TCVN 7114-1:2008 ghi là chưa đối chiếu bảng lux). Vì vậy gợi ý ở mục 2 không thêm số lux.
- Ngoài phạm vi trang này: bài blog /tu-van/bao-gia-den-led-nha-xuong-50w/ đang có title "... | Ưu đãi 45%", vướng quy tắc không nhắc % giảm giá. Bài này đã link về danh mục. Nên đưa vào danh sách sửa bài blog.

## 5. Điểm làm tốt

- Mọi giá, IP, góc chiếu, tuổi thọ, Ra và số đếm khớp nguồn. Phần C ghi rõ chênh lệch trên website (quang thông 6500 lm, PF của HB02L, bảo hành Philips) và không dùng các số này.
- Bảng chọn theo chiều cao trần có điều kiện, và có hàng "Trên 6 m" nói thẳng khi nào 50W không đủ. Mục IP nói rõ IP65 không có trong danh mục 50W, giúp khách tự loại phương án (C3, C5).
- So sánh 5 dòng cùng tiêu chí, có kết luận "Chọn A khi...", nêu cả giới hạn Ra trên 70 của dòng HLB.
- Bỏ đúng FAQ thay đèn cao áp vì không có nguồn, thay bằng câu hỏi đổi công suất có thật ở Knowledge 1.1.
- CTA đủ kênh, nói rõ khách gửi gì và nhận gì. Phân vai với hai bài blog rõ ràng, có link qua lại.
