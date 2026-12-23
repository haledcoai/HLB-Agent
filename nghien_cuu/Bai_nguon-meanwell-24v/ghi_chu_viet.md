## Dữ liệu cần dùng

Datasheet tải từ `https://www.meanwell.com/Upload/PDF/<series>/<series>-SPEC.PDF` (đọc bằng pypdf `extraction_mode="layout"`, 23/12/2026); bảo hành, PFC theo trang dòng `https://www.meanwell.com/productSeries.aspx?i=1`. Cột "Đúng cho" là cả dòng trừ khi ghi khác.

| Số liệu | Nguồn | Đúng cho |
|---|---|---|
| ELG-75-24: 24V, 3,15A, 75,6W, hiệu suất 88%, 180x63x35,5 mm, vào 100-305VAC, PF ≥0,95 (230VAC), vùng dòng không đổi 12-24V, Tcase -40 đến +85 độ C | ELG-75-SPEC.PDF | cả dòng ELG-75, mã -24 |
| ELG-150-24: 24V, 6,25A (tính 150W), hiệu suất 89%, 219x63x35,5 mm, Tcase -40 đến +90 độ C | ELG-150-SPEC.PDF | mã -24; trang datasheet ghi "84~150W" cho cả dòng, kiểm lại ô RATED POWER |
| ELG-240-24: 24V, 10A, 240W, hiệu suất 92%, 244x71x37,5 mm, vào 100-305VAC, PF ≥0,95 (230VAC) | ELG-240-SPEC.PDF | mã -24 |
| ELG: bảo hành 5 năm, IP67 hoặc IP65 theo hậu tố; chỉnh áp bằng biến trở chỉ bản A, AB; dimming 3 trong 1 bản B | productSeries.aspx?i=1 và datasheet | cả dòng; đọc lại bảng hậu tố trước khi nêu IP từng mã |
| HLG-185H-24: 24V, 7,8A, 187,2W, hiệu suất 93,5%, 228x68x38,8 mm, vào 90-305VAC, PF ≥0,95 (230VAC) | HLG-185H-SPEC.PDF | mã -24 |
| HLG-240H-24: 24V, 10A, 240W, hiệu suất 92,5%, 244,2x68x38,8 mm, vào 90-305VAC, PF ≥0,95 (230VAC) | HLG-240H-SPEC.PDF | mã -24, bản Blank/A/B (bản C dài 251 mm) |
| HLG-320H-24: 24V, 13,34A, 320,16W, hiệu suất 94% (230VAC), 252x90x43,8 mm, PF ≥0,95 (230VAC) | HLG-320H-SPEC.PDF | mã -24 |
| HLG: bảo hành 7 năm, IP65 hoặc IP67, Tcase -40 đến +90 độ C, không quạt | productSeries.aspx?i=1, datasheet | cả dòng HLG (C-type của HLG-320H không có IP67/IP65) |
| LRS-350-24: 24V, 14,6A, 350,4W, hiệu suất 88%, vào 90-132VAC hoặc 180-264VAC chọn bằng công tắc, 215x115x30 mm, 0,76 kg, -25 đến +70 độ C, quạt bật khi RTH3 ≥50 độ C, vỏ hở, không PFC ("Non-PFC, most economical") | LRS-350-SPEC.PDF, productSeries.aspx?i=1 | cả mã -24; trang dòng LRS không ghi bảo hành, không nêu số năm |
| LRS-350 ghi chú 10: không đạt EN61000-3-2 khi dùng trong hệ chiếu sáng nối lưới công cộng 220VAC tại EU | LRS-350-SPEC.PDF | cả dòng LRS-350; chỉ nêu "không PFC", không nêu quy định EU |
| Giá (23/12/2026, một nơi bán): LRS-350-24 561.000; ELG-75-24 587.000; ELG-150-24 765.000; ELG-240-24 930.000; HLG-185H-24 1.107.000; HLG-240H-24 1.305.000; HLG-320H-24 1.845.000 đồng | https://gialuctech.com/?s=<mã>&post_type=product (bỏ thẻ HTML) | một đơn vị bán; viết "giá khác theo nơi bán" |

Trang chưa đọc được: LPV-100 (datasheet text rỗng, bỏ), meanwell.com newsInfo.aspx?i=909 (404), codienhaiau.com, Shopee (chưa mở, trang bán hàng). Gia Lực ghi ELG-150-24 "105W": sai, datasheet là 6,25A x 24V = 150W; trong bảng giá dùng 150W.

## Link

- **Link nội bộ trong bài mới (5):**
  - https://denlednhaxuongcaocap.com/tu-van/led-driver-la-gi/ anchor "LED driver" (H2 1, lần đầu nhắc nguồn LED).
  - https://denlednhaxuongcaocap.com/tu-van/bao-gia-bo-nguon-meanwell/ anchor "cách nhận biết nguồn Meanwell chính hãng" (FAQ mua chính hãng; slug đề nghị của bài này là nguon-meanwell-chinh-hang, nếu đã đăng thì đổi URL).
  - https://denlednhaxuongcaocap.com/tu-van/dai-ly-nguon-meanwell/ anchor "đại lý nguồn Meanwell" (FAQ mua chính hãng, cùng câu hoặc câu kế).
  - https://denlednhaxuongcaocap.com/den-led-nha-xuong-100w/ anchor "đèn LED nhà xưởng 100W" (H2 1, câu nói highbay dùng driver riêng).
  - https://denlednhaxuongcaocap.com/den-led-nha-xuong-150w/ anchor "đèn LED nhà xưởng 150W" (CTA).
- **Link ngoài trong bài mới:** 0 (nguồn datasheet hãng ghi ở phần C, không link website hãng).
- **Link từ bài cũ về bài mới (3):**
  - dai-ly-nguon-meanwell (ID 5285): câu nói chọn nguồn sau khi tìm được đại lý, anchor "nguồn Meanwell 24V cho đèn LED".
  - nguon-meanwell-ha-noi (ID 5250): câu nói chọn mã nguồn trước khi mua, anchor "mã nguồn Meanwell 24V".
  - bao-gia-bo-nguon-meanwell (ID 6049, bản đang viết lại): H3 "Nguồn Meanwell 24V và 48V", anchor "7 mã nguồn Meanwell 24V".

## Lưu ý khi viết

- Đăng bằng `--update 5802` nếu người dùng chọn cập nhật; slug `nguon-meanwell-24v`; tên file bài `Bai_nguon-meanwell-24v.md`.
- Mỗi ý một chỗ: thông số và giá chỉ ở bảng H2 2; các H3 chỉ nói điểm khác biệt, hợp công trình nào, lưu ý. Cấp IP, PFC, bảo hành không lặp ở H3. Phần "điện áp không đổi và dòng không đổi" chỉ ở H2 1. Bảng sụt áp chỉ ở H2 5; H2 4 chỉ nói công thức tổng tải.
- Không dùng "rẻ nhất", "tốt nhất", "uy tín hàng đầu"; không nói đơn vị bán nào là chính hãng duy nhất; không viết "HLB sản xuất nguồn" hay "HLB hợp tác với Meanwell". Bài cũ nói LRS "tản nhiệt đối lưu": sai, LRS-350 có quạt.
- H2 1: ghi rõ ELG, HLG là nguồn "điện áp không đổi cộng dòng không đổi" (C.V.+C.C.), cấp được cho tải 24V và cũng cho tải dòng không đổi trong vùng 12-24V; không viết ELG-xx-24 là driver highbay. Đèn highbay HLB dùng nguồn dòng không đổi trong thân đèn; nguồn trong đèn theo thông tin sản phẩm, không nêu hãng nguồn ở bài này.
- Ví dụ tính H2 3 (Python, đã kiểm 23/12/2026): 8 thanh LED 20W = 160W; 160/0,8 = 200W nên chọn mã từ 240W (ELG-240-24 hoặc HLG-240H-24); dòng tải 160/24 = 6,67A. Biên tải 80% là quy ước thiết kế, ghi "quy ước", không viết thành số của hãng. Không tính MF vì không phải tính quang thông.
- Bảng sụt áp H2 5 (đồng, điện trở suất 0,0175 ohm.mm2/m, hai dây đi và về, dòng 10A): 5 m 2,5 mm2 = 0,70V (2,9%); 10 m 2,5 mm2 = 1,40V (5,8%); 10 m 4 mm2 = 0,88V (3,6%). Phía 230V cùng 240W chỉ khoảng 1,04A, tỉ lệ dòng 24V/230V = 9,6 lần (10/1,04). Ngưỡng sụt áp chấp nhận (3% hay 5%) tra tiêu chuẩn điện hạ áp công khai trước khi viết; tra không ra thì bỏ ngưỡng, chỉ nêu số đo. Tính lại bằng Python trước khi ghi vào bài.
- FAQ song song: đọc datasheet từng mã (ELG, HLG, LRS-350) xem có mục "parallel operation" hay không; không thấy thì bỏ câu hỏi, không suy đoán. FAQ chỉnh 12V: khoảng chỉnh ELG-150-24 và HLG-240H-24 đọc từ ô VOLTAGE ADJ. RANGE / ghi chú bản A; LRS-350-24 chỉnh 21,6-28,8V nên không xuống 12V.
- Cách chọn 7 mã: mọi mã 24V cấp điện áp không đổi, hãng ghi dùng cho LED (ELG, HLG) cộng LRS-350-24 là mã đã có ở bài cũ; xếp theo dòng ra tăng dần. Không lấy XLG vì là chế độ công suất không đổi, không phải nguồn 24V cố định.
- Model đèn (luân phiên): bài này không nêu model đèn; chỉ link danh mục 100W, 150W.

## Bài cũ

- Ý bỏ chi tiết: (1) NES-350-24 và ERP-350-24, hai nguồn công nghiệp (ERP chỉ vào 180-264VAC), ngoài phạm vi chiếu sáng; (2) mục "tổ ong LRS 350W 7,3A, vào 200-240VAC": 7,3A là dòng của LRS-350-48, sai cho bản 24V; (3) "Ultra-thin Switching Power Supply 89,5%": không rõ model; (4) "tản nhiệt đối lưu không khí" cho LRS-350-24: sai, có quạt; (5) giá 545.000-1.510.000 đồng năm 2022-2023: lỗi thời; (6) danh sách "12V 5A, 24V 5A, 24V 10A, 24V 12A, 24V 30A, 48A": ngoài phạm vi bài, tách theo outline mục 2; (7) "Công ty Đèn LED nhà xưởng cao cấp HLB là đơn vị có uy tín hàng đầu": từ tuyệt đối, dùng "cao cấp" như tên hãng; (8) "bên cạnh việc sản xuất": HLB phân phối; (9) "hợp tác với hãng Meanwell trong quá trình sản xuất đèn LED": chưa kiểm chứng; (10) "sản phẩm chính hãng Meanwell, đảm bảo chính sách bảo hành": bảo hành lấy ở Knowledge 1.1; (11) số hotline 0967569588 trong bài: lấy ở Knowledge 1.1; (12) "bộ nguồn là phụ kiện không thể thiếu của đèn LED": đèn highbay HLB có nguồn trong thân; (13) tiêu đề "bán chạy nhất giá rẻ 2023": từ tuyệt đối và lỗi thời; (14) thông số cổng bảo vệ chung "ngắn mạch, quá áp, quá tải, quá nhiệt" lặp 5 lần: giữ một lần cho LRS-350-24 nếu cần.
- Ảnh cũ bỏ (4): media 5804 (NES-350-24), 5803 (ERP-350-24), 5806 (Ultra-thin, không rõ model), 5807 (nguồn tổ ong LRS, nhãn đọc không rõ mã 350). Ảnh 5808 dùng lại: đã xem, watermark tên website ở giữa ảnh nên `tao-anh` cắt hoặc che; nhãn trên ảnh in "LRS-350-" nên alt chỉ tả "nguồn tổ ong Meanwell dòng LRS-350 có quạt, cổng đấu dây vít", không nêu 24V.

## Chủ đề nên viết bài riêng

- Nguồn Meanwell 24V 5A, 20A, 30A cho tủ điều khiển và máy (ngoài phạm vi chiếu sáng, chưa nên viết).
- Chọn driver dòng không đổi (HLG-C, ELG-C, HBG) cho đèn highbay tự lắp ráp: bài khác, liên quan đến dimming 0-10V, DALI.
