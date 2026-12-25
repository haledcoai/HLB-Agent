## Bản đang chạy của bài 3603 và việc cần so lại
- Bản trên website (sửa lần cuối 16/12/2026, đọc lại 25/12/2026) là bản viết lại "mẫu nhà xưởng 200m2" (nháp 8524, ĐẠT 98) cộng phần cuối chưa dọn của bài 2020. File repo `bai_viet/Bai_mau-nha-xuong-200m2.md` không có phần này. Cần so lại khi viết: website có thêm (1) dòng ">> Nên sử dụng hệ thống chiếu sáng bằng đèn LED nhà xưởng 50w..." sau H3 gác lửng; (2) đoạn "Ngoài các mẫu trên... nhà xưởng 2 tầng, nhà xưởng tiền chế" và "Bản vẽ nhà xưởng nhỏ phải bảo đảm thể hiện đầy đủ các thông số..."; (3) 8 H3 "Bản vẽ số 1 đến số 8" kèm mục lục ở đầu bài; (4) ảnh 3604 cuối bài.
- Link Drive trong khối bản vẽ trông như placeholder, không dẫn tới file thật: banve12m, banve30m, banvenhaxuongcocautruc, banvecaddiennhaxuong, banvenhaxuongdongian; "Bản vẽ số 5, 7, 8" chỉ ghi "xem chi tiết tại đây", "download tại đây" không có link. Xóa hết khi cập nhật. Bài bản vẽ đã có ở 6131, trong bài mới đặt một link nội bộ tới đó.
- Bài đang chạy bị lỗi mục lục tự động hiển thị 8 mục "Bản vẽ số" dưới H2 "Nên chọn mẫu nào và bố trí đèn ra sao"; bản mới không còn H3 này nên mục lục tự hết.

## Ý bài cũ: Giữ và Bỏ
- Giữ: toàn bộ phần đã ĐẠT 98 (xem bảng Giữ ở `serp_bao_cao.md`). Đổi "200m2" thành "nhỏ" trong heading, giữ các ví dụ 200m2 và 10 x 20 m làm ví dụ chính.
- Bỏ (12 ý): 8 mục "Bản vẽ số 1-8" (link giả, ngoài phạm vi, đã có bài 6131); đoạn "Bản vẽ nhà xưởng nhỏ phải bảo đảm..." (chung chung, cùng nhóm bản vẽ); link/câu "Xem thêm: Xây nhà xưởng có cầu trục - 5 điều quan trọng nhất" (bài đó nằm ngoài chủ đề chiếu sáng, chưa mở được); câu "Ngoài các mẫu trên..." (dẫn thừa, bài 2 tầng đã có link riêng); dòng ">> Nên sử dụng..." (quảng cáo xen giữa, thay bằng link nội bộ đúng chỗ).
- Ảnh cũ bỏ: 3604 (2020, sơ đồ kết cấu kiểu PowerPoint, chữ Anh Việt lẫn nhau, nhãn "cửa thoát hiểm" bị cắt, chất lượng 600x448, có tên website làm hình mờ; chỉ khớp với khối bản vẽ đã bỏ). 8526 (sơ đồ bố trí đèn, ghi nhãn BUFO4-50 và BUFO4-100; làm lại với B2-50 và BUFO2-100 cho khớp luân phiên model). 8531 (lưới 8 ảnh, tiêu đề "8 mẫu nhà xưởng 200m2 phổ biến"): đổi chữ thành "nhỏ" nếu tao-anh làm lại được, nếu không thì bỏ ảnh này.

## Dữ liệu cần dùng
| Số liệu | Nguồn | Đúng cho |
|---|---|---|
| B2-50: 50W, 6.500 lm, góc 90/120 độ, IP40, Ra trên 70, giá 1.215.450 đến 2.225.759 đồng | https://denlednhaxuongcaocap.com/den-led-nha-xuong-50w/cao-cap-50w/b2-50/ (mở lại trang trước khi viết) | Riêng B2-50 |
| BUFO2-100: 100W, 13.000 lm, góc 60/90/120 độ, IP54, giá 3.570.000 đồng | https://denlednhaxuongcaocap.com/den-led-nha-xuong-100w/cao-cap-100w/bufo2-100/ (mở lại trang) | Riêng BUFO2-100 |
| Chi phí xây nhà xưởng, chi phí thiết kế, thời gian thi công | Bản viết 16/12 dùng nguồn Vĩnh Tường (30/06/2026, vinhtuong.com/chi-phi-xay-nha-xuong-200m2) và Wedo (wedo.vn/danh-sach-5-mau-nha-xuong-200m2-dep-nhat-kem-bao-gia/) | Xưởng 200m2; muốn mở sang 100-500m2 thì quy theo đơn giá một mét vuông của chính hai nguồn này, không tự nhân suy ra. Tìm thêm một nguồn cho 100m2 và 500m2 nếu có, không có thì chỉ ghi đơn giá |
| Độ rọi theo QCVN 22:2016/BYT | https://www.atld.vn/law/473/content | Văn phòng, công sở; đối chiếu thêm bản chính thức |
| Ngưỡng thẩm định PCCC, miễn giấy phép công trình cấp IV | Nguồn thứ cấp đã ghi ở phần C bài 16/12 (nhansu.vn, luatvietnam.vn, hticlaw.vn) | Chung; không ghi số hiệu luật, nghị định |
| Hệ số MF 0,8 / 0,7 / 0,6; UF 0,6 | Knowledge 8.2; UF 0,6 do chỉ số phòng nhỏ (xưởng rộng 10 m, trần 5-8 m) | Các ví dụ 200m2 và bảng 100/300/500m2 |

Trang chưa đọc được: wedo.vn, vinhtuong.com chưa mở lại trong lượt này (bản 16/12 đã đọc); mở lại khi viết, không mở được thì giữ số cũ và ghi nguồn ở phần C.

## Link
Link nội bộ trong bài mới (5, đã mở được, HTTP 200 ngày 25/12/2026):
- https://denlednhaxuongcaocap.com/tu-van/ban-ve-nha-xuong-nho/ (anchor "bản vẽ nhà xưởng nhỏ", H3 Kích thước hay gặp theo từng diện tích)
- https://denlednhaxuongcaocap.com/tu-van/mau-nha-xuong-2-tang/ (anchor "mẫu nhà xưởng 2 tầng", H3 Nhà xưởng 2 tầng)
- https://denlednhaxuongcaocap.com/tu-van/3-cach-treo-den-nha-xuong/ (anchor "cách bố trí đèn nhà xưởng", cuối H3 Lỗi chiếu sáng hay gặp)
- https://denlednhaxuongcaocap.com/den-led-nha-xuong-50w/ (danh mục, anchor "đèn LED nhà xưởng 50W", H3 Chọn công suất đèn theo chiều cao trần)
- https://denlednhaxuongcaocap.com/den-led-nha-xuong-100w/ (danh mục, anchor "đèn LED nhà xưởng 100W", cùng H3)

Link ngoài trong bài mới: 0. Nguồn chi phí chỉ ghi tên nguồn trong bài khi cần, không đặt link.

Link từ bài cũ về bài này (đặt đoạn tự nhiên, anchor "mẫu nhà xưởng nhỏ"): 6131 (https://denlednhaxuongcaocap.com/tu-van/ban-ve-nha-xuong-nho/, đoạn mở đầu); 3674 (/tu-van/mau-nha-xuong-don-gian/, cuối bài, anchor "mẫu nhà xưởng nhỏ 100-500m2 kèm số đèn"); 3641 (/tu-van/mau-nha-xuong-2-tang/, đoạn nói xưởng nhỏ); 3676 (/tu-van/ban-ve-nha-xuong-18m/, cuối bài); 2151 (/tu-van/3-cach-treo-den-nha-xuong/, anchor "ví dụ tính số đèn cho xưởng nhỏ"). Bài "Nhà xưởng là gì" (3592) thêm link khi bài đó xong.

## Lưu ý khi viết
- Đổi tên hãng làm chủ thể: bản 16/12 viết "Wedo đưa ví dụ...", "Bảng giá tham khảo năm 2025 của Wedo", "Theo công bố của Wedo", vi phạm quy tắc viết như bài tư vấn (11/12/2026). Viết số liệu thẳng, nguồn chỉ ghi ở phần C.
- Giữ nội dung đã đạt, chỉ thêm: bảng kích thước 100-500m2 ở H3 đầu; chuyển bảng số đèn 100/300/500m2 vào H3 riêng trong H2 bố trí đèn; đổi nhãn model. Tính lại bằng Python với B2-50 và BUFO2-100: 100m2: 30.000/3.120 = 9,6 (10 đèn); 300m2: 90.000/6.240 = 14,4 (15 đèn); 500m2: 150.000/6.240 = 24,0 (25 đèn). Kiểm lại số 21 đèn (3 x 7) và 6 đèn (2 x 3). Bỏ "Ra 90" vì B2-50 chỉ ghi Ra trên 70; không đưa Ra vào ví dụ.
- Kho bụi trung bình đã dùng MF 0,7 với IP54 là hợp; xưởng sạch dùng B2-50 IP40, ghi rõ chỉ hợp xưởng sạch, ít bụi, ẩm.
- Câu đầu bài có "mẫu nhà xưởng nhỏ", không chứa "200m2". Ví dụ 200m2 giữ ở H3 tính số đèn và FAQ điện.
- Mỗi ý một chỗ: bảng BTCT/khung thép nằm ở H3 H2 đầu; H3 "bê tông cốt thép" trong 8 mẫu chỉ nói riêng điểm dầm bê tông ảnh hưởng đèn. Thông gió/chống nóng chỉ ở H3 riêng, mẫu mái tôn dẫn ngắn.
- Phần lỗi chiếu sáng: bản cũ có "Các cách treo và khoảng cách lắp được hướng dẫn chi tiết trong bài cách bố trí đèn" giữ lại thành link.
- Bài top số 1 (haledco.com) là trang của HALEDCO, 99+ mẫu; không chép cấu trúc. Văn bản 8 bài top ở `serp/`, `kiem_tra_bai.py` kiểm chép bài.

## Chủ đề nên viết bài riêng
- "Mẫu nhà xưởng 2 tầng", "mẫu nhà xưởng đơn giản", "bản vẽ nhà xưởng nhỏ": đã có bài 3641, 3674, 6131 (các bài này mới chỉ cập nhật 16/12, chưa rõ đã chỉnh nội dung hay chỉ thêm link).
- "Nhà xưởng là gì": đang có outline, bài khác.
