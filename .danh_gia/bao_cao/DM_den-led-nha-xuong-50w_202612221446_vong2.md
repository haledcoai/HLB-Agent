# ĐÁNH GIÁ DANH MỤC: DM_den-led-nha-xuong-50w.md

Kết luận: ĐẠT. Tổng điểm: 99/100. Điểm chờ người dùng: 0. Điểm tính ngưỡng: 99/100 (cần từ 95). Vòng: 2
Kết luận: DAT (điểm 99/100, điểm tính ngưỡng 99/100, cần từ 95; lỗi bắt buộc 0; vòng 2)

So với lần trước: 87 -> 99, lý do chính: đã sửa lỗi bắt buộc IP54 ở khối trên và 11/11 mục nên sửa; chỉ còn 3 câu dài 31-33 từ (-1 gon).

Chế độ: kiểm lại (vòng 2). `phieu_duyet.py khac` báo 19/135 dòng đổi, heading không đổi, nên chỉ chấm các đoạn đã sửa. `kiem_tra_bai.py` chạy cả file.

| Tiêu chí | Điểm | Nhận xét ngắn |
|---|---|---|
| Chính xác dữ liệu và kỹ thuật | 25/25 | Khối trên đã gán IP54 cho "bụi vừa hoặc có nước bắn". Bảng chọn bỏ lắp ráp khỏi lưới thưa. FAQ điện năng đã bỏ ý hao driver. Màu ánh sáng khớp `san_pham.json` 17/17 |
| Giúp chọn mua | 20/20 | Đoạn màu ánh sáng giờ nói xưởng nào chọn màu nào và mẫu nào có màu đó |
| SEO và technical | 15/15 | "đèn highbay 50w", "đèn lowbay 50w" đã có trong chữ khối trên. Câu dẫn link bài báo giá đã mô tả đúng trang đích |
| Gọn, đúng phạm vi | 9/10 | Đã bỏ câu rỗng, in đậm 3 ý chính, giá viết theo triệu đồng, alt ảnh đúng. Còn 3 câu 31-33 từ |
| Thương hiệu, giọng văn | 15/15 | Bỏ cụm "đèn của hãng". Phạm vi bảo hành đã tách theo dòng HLB và theo từng hãng |
| Mời mua hàng (CTA) | 15/15 | CTA đã xin kích thước (dài x rộng) và mức độ rọi, khớp điều kiện DIALux ở Knowledge mục 1 |

## Checklist (mục đạt / mục áp dụng)
- Dữ liệu và kỹ thuật: 11/11 (D7 không áp dụng)
- Giúp chọn mua: 6/6
- SEO và technical: 8/8
- Gọn: 5/6, chưa đạt G4 (độ dài câu)
- Thương hiệu, giọng văn: 6/6
- Mời mua hàng: 4/4

## Kiểm từng vấn đề vòng 1

| # | Nhãn | Mức | Tình trạng |
|---|---|---|---|
| 1 | muc-ip-chua-theo-moi-truong | BB | Đã sửa. Khối trên: "4 model BUFO đạt IP54 cho khu vực bụi vừa hoặc có nước bắn", khớp H2 IP54 và `san_pham.json` (BUFO1-4 IP54) |
| 2 | khuyen-nghi-thieu-dieu-kien | NS | Đã sửa. Ô ghi chú dòng 3-4 m là "Kho, hầm xe, lối đi". Đoạn dưới bảng nói xưởng lắp ráp cần đặt dày hơn hoặc lên công suất |
| 3 | kien-thuc-chung-chua-chinh-xac | NS | Đã sửa. FAQ ghi "ước tính theo công suất ghi trên đèn". 0,05 x 12 x 30 = 18 kWh (tính lại bằng Python) |
| 4 | mau-anh-sang-chua-goi-y-chon | NS | Đã sửa. Đối chiếu: Philips 3200/6500K, Điện Quang 2700/6500K, Rạng Đông 3000/4000/6500K, 14 model HLB 2700-3500K và 5500-6700K. Câu "mẫu nào trong danh mục cũng có mức này" (5500-6700K) đúng, vì 6500K nằm trong dải này |
| 5 | tu-khoa-phu-chua-dat | NS | Đã sửa. Khối trên có "đèn highbay 50w", "đèn lowbay 50w" |
| 6 | link-sai-ngu-canh | NS | Đã sửa. "Muốn xem bảng giá đèn 50W xếp theo từng thương hiệu..." |
| 7 | cau-rong-lap-cho | NS | Đã sửa. Bỏ hai câu rỗng ở khối trên, tách câu Ra và câu lưới đèn, in đậm 3 ý chính. Độ dài câu còn sót, xem mục 2 |
| 8 | dinh-dang-so-khong-nhat-quan | NS | Đã sửa. "từ khoảng 0,3 đến 3,7 triệu đồng" (289.000 và 3.740.000 làm tròn đúng) |
| 9 | mo-ta-anh-ghi-dieu-khong-thay | NS | Đã sửa. Alt ảnh B7-50 và BUFO1-50 theo đúng gợi ý |
| 10 | chon-hang-thieu-can-cu | NS | Đã sửa ở cả H2 so sánh và H2 kết |
| 11 | bao-hanh-ap-chung | NS | Đã sửa. "Phạm vi (dòng BUFO, B-series, B8 DX)...", hãng khác theo chính sách từng hãng |
| 12 | cta-thieu-dieu-kien-dialux | NS | Đã sửa. CTA xin "kích thước xưởng (dài x rộng)... và mức độ rọi mong muốn nếu có" |

## 1. Lỗi bắt buộc sửa

Không có.

## 2. Nên sửa (agent chính tự sửa)

- [H2 "Cách chọn...", đoạn ngay dưới bảng, câu 3; H2 "Chọn đèn LED nhà xưởng 50w nào...", đoạn 1, câu 3; FAQ "Đèn nhà xưởng 50w tiêu thụ bao nhiêu điện mỗi tháng?", câu 1] (G4) Còn 3 câu dài hơn chuẩn 15-30 từ (đếm bằng Python): 33, 31 và 33 từ. Hai câu đầu lấy nguyên từ câu gợi ý của vòng 1, nên đây là lỗi ở gợi ý của người chấm. Câu FAQ dài thêm vì giữ "30 ngày". Gợi ý thay (đã đếm từ):
  - Dòng 37, thay câu "Xưởng lắp ráp cần sáng hơn kho nên phải đặt đèn 50W dày hơn lưới 4-5 m hoặc chọn công suất lớn hơn, lúc đó bạn nên xem [đèn LED nhà xưởng 80w](...)." bằng: "Xưởng lắp ráp cần sáng hơn kho, nên đặt đèn 50W dày hơn lưới 4-5 m. Nếu muốn giữ lưới thưa, bạn chọn công suất lớn hơn như [đèn LED nhà xưởng 80w](https://denlednhaxuongcaocap.com/den-led-nha-xuong-80w/)." (16 + 17 từ)
  - Dòng 101, thay câu "Ngân sách hạn chế thì Điện Quang LEDBU10-50 là mức giá thấp nhất... thì chọn BNX-50 hoặc HB02L." bằng: "Ngân sách hạn chế thì chọn Điện Quang LEDBU10-50, mẫu có giá thấp nhất trong danh mục. Muốn mua theo thương hiệu Philips hoặc Rạng Đông thì chọn BNX-50 hoặc HB02L." (17 + 14 từ)
  - Dòng 109, thay hai câu đầu bằng: "Một bộ đèn 50W bật 12 giờ mỗi ngày dùng khoảng 18 kWh mỗi tháng (0,05 kW x 12 giờ x 30 ngày). Mức này ước tính theo công suất ghi trên đèn, xưởng lắp 10 bộ thì khoảng 180 kWh."

  (-1 gon)

## 2b. Cần người dùng quyết định

Không có.

## 3. Kết quả kiểm tra cơ học

`python tools/kiem_tra_bai.py danh_muc/DM_den-led-nha-xuong-50w.md --gon`: 0 lỗi, 6 cảnh báo. Khối trên 99 từ, khối dưới 1.634 từ, 5 link nội bộ, 0 link ngoài, có link Liên hệ, đã so với 5 bài top SERP.
- Dòng 61 "BNX-50: cấp bảo vệ IP54" và "BNX-50: tuổi thọ 65000": dương tính giả. Câu thứ ba của đoạn nói về "dòng BUFO, B-series, B8 DX", không nói về BNX-50. Bảng so sánh ghi đúng BNX-50 là IP40, 30.000 giờ.
- Dòng 89 "Philips bảo hành theo từng model": dương tính giả, bài đã viết đúng như vậy.
- Dòng 107, 111, 115, H3 FAQ "không có trong outline": như vòng 1, outline ghi FAQ dạng gạch đầu dòng, lý do thay FAQ cao áp đã ghi ở phần C. Không trừ điểm.
- Đối chiếu thêm: khoảng giá 0,3-3,7 triệu đồng khớp 289.000-3.740.000; "4 model BUFO" và "14 model HLB" khớp `san_pham.json`. Ý "khu lắp ráp" ở khối trên không mâu thuẫn với thân bài, vì thân bài chỉ thêm điều kiện đặt đèn dày hơn.

## 4. Chưa kiểm tra được

- Vòng 2 chỉ chấm phần đã sửa. Các đoạn không đổi giữ kết quả vòng 1 (giá, góc chiếu, tuổi thọ, link đã kiểm 200 ở vòng 1).
- Ngoài phạm vi trang (nhắc lại vòng 1): bài blog /tu-van/bao-gia-den-led-nha-xuong-50w/ có title "... | Ưu đãi 45%". Nên đưa bài này vào danh sách sửa.

## 5. Điểm làm tốt

- Sửa đủ 12/12 vấn đề vòng 1, câu chữ đúng nguồn. Đoạn màu ánh sáng giờ vừa gợi ý chọn vừa khớp từng model.
- Khối trên gọn 99 từ, nói ngay danh mục có gì, cấp IP nào cho môi trường nào, gửi gì để nhận báo giá.
- Phần so sánh nêu cả điểm đổi lại (Ra trên 70) của dòng HLB, đặt các hãng ngang nhau, không còn cụm "đèn của hãng".
