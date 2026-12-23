## Dữ liệu cần dùng

| Số liệu | Nguồn | Đúng cho |
|---|---|---|
| Giá nguồn tổ ong 12V 5A 110.000 đ, 10A 155.000 đ, 15A 175.000 đ, 20A 275.000 đ, 30A 320.000 đ, 40A 450.000 đ; siêu mỏng 60W 80.000 đ, 200W 190.000 đ, 300W 220.000 đ | https://athaco.vn/bang-gia-nguon-led-day-12v-cac-loai (đọc 23/12/2026) | Nguồn thương hiệu AThaco, chưa VAT; viết thành khoảng giá thị trường, không nêu tên nhà bán |
| Giá siêu mỏng 12V 10A (100W) 120.000 đ, 12,5A (150W) 150.000 đ | https://dailydenled.vn/nguon-led-12v-10a-125a-20a-30a-sieu-mong-220 | Nguồn siêu mỏng, một nhà bán; chỉ dùng để thấy khoảng giá |
| Giá Meanwell LRS-350-12 (348W, 12V, 29A) | https://gialuctech.com/?s=LRS-350-12&post_type=product (con số giá chưa đọc rõ, mở lại khi viết) | Chỉ LRS-350-12 |
| LRS-350, LRS-200, LRS-100 có sẵn bản 12V, có quạt (LRS-350), IP vỏ lưới, điện áp vào 230V | https://www.meanwell.com/Upload/PDF/LRS-350/LRS-350-SPEC.PDF (cùng đường dẫn cho LRS-200, LRS-100). pypdf đọc lộn, đối chiếu V x A = W | Từng model; đọc dòng điện, nhiệt độ làm việc, quạt bật ở nhiệt độ nào khi viết |
| HLG-120H, HLG-240H: vào 90-305VAC, ra 12V đến 54V, IP65 hoặc IP67, không quạt, nhiệt độ vỏ -40 đến +80 (120H) hoặc +90 (240H), hiệu suất đến 93,5% | https://www.meanwell.com/Upload/PDF/HLG-240H/HLG-240H-SPEC.PDF và HLG-120H | Cả dòng; IP65 hay IP67 tùy bản, hiệu suất là mức tối đa |
| Điện trở suất đồng 0,0175 ohm mm2/m; công thức sụt áp V = 2 x I x R x L / S | Công thức vật lý, tính lại bằng Python khi viết bảng khoảng cách dây | Dây đồng, 2 dây dương và âm |
| MF, hệ số dự phòng 20-25%, giới hạn 80% tải | Knowledge 8.2 và quy tắc kỹ thuật chung; không có trang cụ thể | Dùng để giải thích, không nêu tên nguồn |

Trang chưa đọc được: ledtruongan.com/nguon-led-12v (chỉ lấy 116 từ), shopee.vn (chặn), ledxanh.vn (chỉ là danh mục).

## Link

- Link nội bộ trong bài mới (3-5):
  - "nguồn Meanwell cho đèn nhà xưởng" -> https://denlednhaxuongcaocap.com/tu-van/bao-gia-bo-nguon-meanwell/ (H3 nguồn kín IP67)
  - "cách đấu LED vào nguồn 12V" -> https://denlednhaxuongcaocap.com/tu-van/cach-dau-led-nguon-12v/ (H2 lỗi hay gặp, hoặc FAQ)
  - "nguồn LED 12V 30A" -> https://denlednhaxuongcaocap.com/tu-van/nguon-led-12v-30a/ và "nguồn LED 12V 40A" -> https://denlednhaxuongcaocap.com/tu-van/nguon-led-12v-40a/ (H2 bảng chọn nhanh, dòng ghi chú dưới bảng)
  - Link danh mục (1): "đèn LED nhà xưởng" -> https://denlednhaxuongcaocap.com/den-led-nha-xuong-100w/ (CTA hoặc FAQ highbay; chưa có danh mục nguồn 12V)
- Link ngoài: 0.
- Link từ bài cũ về bài mới: sau khi bài ID 2602 được viết lại thì không cần. Bài ID 5222 và 5225 thêm câu đầu bài dẫn về bài này (anchor "chọn nguồn 12V theo công suất và dây"); bài ID 4870 (cách đấu) thêm ở mục lưu ý khi lắp (anchor "tính công suất nguồn 12V trước khi đấu"); bài ID 6049 (Meanwell) thêm ở phần giải thích 12V (anchor "nguồn 12V cho tải phụ trong xưởng").

## Lưu ý khi viết

- Phạm vi: chỉ tải 12V phụ trong xưởng, kho (LED dây báo hiệu, hộp lối thoát, tủ điều khiển, camera). Không nói trang trí, biển quảng cáo, karaoke. Câu "đèn highbay 220V không dùng nguồn 12V" nói một lần ở sapo hoặc H2 đầu, FAQ chỉ dẫn ngắn.
- Ví dụ tính 20 m LED dây: lấy W/m phổ biến (ví dụ 14,4 W/m SMD5050 60 LED/m) và ghi lý do; kiểm lại bằng Python: 20 x 14,4 = 288 W; chia 0,8 ra 360 W; 360/12 = 30 A.
- Bảng sụt áp: dây đồng 1,5; 2,5; 4; 6 mm2, dòng 5, 10, 20, 30 A, chiều dài 2, 5, 10 m, mức sụt áp chấp nhận 3-5%; tính bằng Python rồi ghi công thức.
- Ngưỡng "18 lần" ở H2 sụt áp: 220/12 = 18,3; viết "gần 18 lần".
- H2 giá: viết "khoảng giá thị trường tham khảo 23/12/2026", không ghi tên nhà bán, không link. Không gọi là giá niêm yết, không nêu giá HLB (HLB chưa có dòng nguồn 12V trong CSV, chờ câu hỏi 1).
- Nguồn tổ ong, quạt: ghi nhiệt độ môi trường tối đa và ngưỡng bật quạt của LRS-350 theo datasheet, không viết chung cho mọi tổ ong.
- Từ khóa phụ giữ: gắn tự nhiên vào heading và câu, không nhồi.
- H3 "nguồn kín IP67": nếu không đọc được model chống nước cụ thể ngoài HLG thì chỉ dùng HLG-120H, HLG-240H.
- Cách chọn mẫu: tổ ong Meanwell LRS và driver HLG vì có datasheet công khai.
- Tiêu đề phần C: ghi nguồn đã tra ở bảng trên, bảng ý theo heading.

## Bài cũ (ID 2602)

Ý bỏ chi tiết:
- Sai hoặc lỗi thời: giá 2022-2024 cho từng mức A; hiệu suất 80-90% và nhiệt độ -20 đến +70 ghi chung mọi loại; kích thước ghi chung; "chống quá tải 100-125%" ghi chung; "đạt RoHS, CE" không có chứng từ; "bảo hành 12 tháng" của nhà bán khác; đoạn "adapter 22V sang 12V 30A" (chữ sai); mô tả nhà bán "HALEDCO nhập khẩu nguồn chính hãng Meanwell, Philips" không có trong Knowledge; "đạt IP65 đến IP68" ghi chung cho nguồn 40A.
- Ngoài phạm vi: biển quảng cáo, karaoke, màn hình LED, trang trí cây, camera dân dụng, nguồn 5V, nguồn 24V (dùng một ý ở H3 24V), nguồn LED âm trần 9-12V, mỗi cụm 12V 400W, 33A, mini, 60A; phần "Cách đấu LED nguồn 12V" (đã có bài riêng ID 4870); dòng cuối "Top 11 đèn chóa nhà xưởng", "xích treo đèn".
- Cấu trúc keyword lặp: 12 mục cùng khuôn "Thông số, ứng dụng, báo giá".

Ảnh bài cũ bỏ: 2605 (biển quảng cáo, ngoài phạm vi), 2606 (nguồn 60A, ngoài phạm vi), 2607 (ngoài trời, mô tả không rõ chỗ lắp), 2608 (sơ đồ đấu nối, thuộc bài cách đấu). Giữ 2603, 2604. Cả hai có watermark tên website; kiểm tra khi `tao-anh`.

## Chủ đề nên viết bài riêng

- Cách đấu nguồn LED 12V: đã có (ID 4870), chỉ link.
- Nguồn LED 12V 30A, 40A: đã có (ID 5222, 5225).
- Nguồn LED 24V cho xưởng: chưa có bài, thuộc intent khác; dữ liệu có sẵn từ bài Meanwell.
