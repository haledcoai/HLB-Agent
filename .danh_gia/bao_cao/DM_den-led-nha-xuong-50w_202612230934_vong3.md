# ĐÁNH GIÁ DANH MỤC: DM_den-led-nha-xuong-50w.md

Kết luận: ĐẠT. Tổng điểm: 99/100. Điểm chờ người dùng: 0. Điểm tính ngưỡng: 99/100 (cần từ 95). Vòng: 3
Kết luận: DAT (điểm 99/100, điểm tính ngưỡng 99/100, cần từ 95; lỗi bắt buộc 0; vòng 3)

So với lần trước: 99 -> 99, lý do chính: hai câu bỏ ngày gắn với giá đã đúng quy tắc 23/12/2026; 3 câu dài của vòng 2 chưa sửa (-1 gon).

Chế độ: kiểm lại. `phieu_duyet.py khac` báo 2/135 dòng đổi, heading không đổi, nên chỉ chấm hai câu đã sửa và vấn đề cũ. Tiêu chí không liên quan giữ điểm vòng 2.

| Tiêu chí | Điểm | Nhận xét ngắn |
|---|---|---|
| Chính xác dữ liệu và kỹ thuật | 25/25 | Không còn ngày gắn với giá ở phần A, B. Giá khớp API 17/17 |
| Giúp chọn mua | 20/20 | Giữ điểm vòng 2 |
| SEO và technical | 15/15 | Giữ điểm vòng 2 |
| Gọn, đúng phạm vi | 9/10 | Còn 3 câu 31-33 từ như vòng 2 |
| Thương hiệu, giọng văn | 15/15 | Giữ điểm vòng 2 |
| Mời mua hàng (CTA) | 15/15 | Giữ điểm vòng 2 |

## Checklist (mục đạt / mục áp dụng)
- Dữ liệu và kỹ thuật: 11/11 (D7 không áp dụng; vòng này kiểm lại D3, D4)
- Giúp chọn mua: 6/6
- SEO và technical: 8/8
- Gọn: 5/6, chưa đạt G4 (độ dài câu)
- Thương hiệu, giọng văn: 6/6
- Mời mua hàng: 4/4

## Kiểm phần đã đổi

- [H2 "So sánh các dòng...", câu dẫn bảng] "...theo cùng tiêu chí, giá là giá niêm yết.": Đạt. Knowledge 3.2 cho gọi giá đang bán là giá niêm yết.
- [H2 "Giá đèn LED nhà xưởng 50w...", câu 1] "...từ khoảng 0,3 đến 3,7 triệu đồng mỗi bộ, thay đổi theo số lượng và thời điểm đặt hàng.": Đạt. Khoảng giá khớp 289.000-3.740.000 đồng, lời nhắc đúng quy tắc giá.
- Vấn đề cũ `cau-qua-dai`: chưa sửa, xem mục 2.

## 1. Lỗi bắt buộc sửa

Không có.

## 2. Nên sửa (agent chính tự sửa)

- [H2 "Cách chọn...", đoạn dưới bảng, câu 3; H2 "Chọn đèn LED nhà xưởng 50w nào...", đoạn 1, câu 3; FAQ "Đèn nhà xưởng 50w tiêu thụ bao nhiêu điện mỗi tháng?", câu 1] (G4) Ba câu dài 33, 31 và 33 từ, chuẩn là 15-30 từ. Gợi ý thay:
  - Dòng 37, câu "Xưởng lắp ráp cần sáng hơn kho nên phải đặt..." thay bằng: "Xưởng lắp ráp cần sáng hơn kho, nên đặt đèn 50W dày hơn lưới 4-5 m. Nếu muốn giữ lưới thưa, bạn chọn công suất lớn hơn như [đèn LED nhà xưởng 80w](https://denlednhaxuongcaocap.com/den-led-nha-xuong-80w/)."
  - Dòng 101, câu "Ngân sách hạn chế thì..." thay bằng: "Ngân sách hạn chế thì chọn Điện Quang LEDBU10-50, mẫu có giá thấp nhất trong danh mục. Muốn mua theo thương hiệu Philips hoặc Rạng Đông thì chọn BNX-50 hoặc HB02L."
  - Dòng 109, hai câu đầu thay bằng: "Một bộ đèn 50W bật 12 giờ mỗi ngày dùng khoảng 18 kWh mỗi tháng (0,05 kW x 12 giờ x 30 ngày). Mức này ước tính theo công suất ghi trên đèn, xưởng lắp 10 bộ thì khoảng 180 kWh."

  (-1 gon)

Góp ý thêm, không trừ điểm: dòng 47 lặp chữ "giá là giá". Đọc gọn hơn nếu viết: "Bảng dưới so sánh giá niêm yết và cấu hình của ba model Philips, Rạng Đông, Điện Quang với hai nhóm HLB."

## 2b. Cần người dùng quyết định

Không có.

## 3. Kết quả kiểm tra cơ học

`python tools/kiem_tra_bai.py danh_muc/DM_den-led-nha-xuong-50w.md --gon`: 0 lỗi, 6 cảnh báo, đều đã xét ở vòng 2.
- Dòng 61 (BNX-50 ghi IP54, 65.000 giờ): dương tính giả, câu đó nói về dòng BUFO, B-series, B8 DX. Bảng ghi đúng BNX-50 là IP40, 30.000 giờ.
- Dòng 89 (Philips bảo hành theo từng model): bài đã viết đúng như vậy.
- Dòng 107, 111, 115 (H3 FAQ ngoài outline): outline ghi FAQ dạng gạch đầu dòng, lý do đổi câu hỏi đã ghi ở phần C.
- Tìm bằng Python trên phần A, B: không còn ngày, tháng, năm gắn với giá hay thông số.
- Giá đọc lại từ API cửa hàng ngày 23/12/2026: 17 sản phẩm, khớp 17/17 với `san_pham.json`.
- Tính lại: 20.000 giờ = 4,6 năm, 50.000 giờ = 11,4 năm (12 giờ/ngày); 18 kWh/tháng. Đều đúng.

## 4. Chưa kiểm tra được

- Script không mở được 5 link nội bộ trong lần chạy này, và vòng này không kiểm lại bằng cách khác. Các link không đổi, vòng 1 đã kiểm trả về 200.
- Các đoạn không đổi giữ kết quả vòng 1 và vòng 2, không chấm lại.

## 5. Điểm làm tốt

- Bỏ ngày gọn, câu vẫn đủ chủ ngữ và có lời nhắc giá thay đổi theo số lượng, thời điểm đặt hàng.
- Ngày đọc dữ liệu vẫn giữ ở phần C, đúng chỗ.
