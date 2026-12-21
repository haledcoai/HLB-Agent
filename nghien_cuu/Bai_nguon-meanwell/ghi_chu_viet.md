## Dữ liệu cần dùng
- Nguồn hãng: meanwell.com. Trang Brand Story (https://meanwell.com/aboutStory.aspx): thành lập 1982 bởi Jerry Lin, ghi "MEAN WELL ENTERPRISES"; trang không ghi rõ trụ sở hay nước, cần tra thêm (trang giới thiệu hãng hoặc nguồn tin cậy) trước khi viết "của nước nào"; không tra được thì bỏ vế này.
- Trang tra serial: https://www.meanwell.com/serviceSN.aspx ("Product Warranty Period Check", nhập số serial, đồng ý chính sách riêng tư). Không gọi là công cụ xác thực hàng thật, chỉ là tra thời hạn bảo hành theo serial.
- Danh sách nhà phân phối chính thức: https://www.meanwell.com/distributors.aspx?c1=3&c2=81 (đọc 21/12/2026): Việt Nam có CÔNG TY TNHH ĐIỆN TỬ QALED và CÔNG TY TNHH KỸ THUẬT GIA LỰC (cùng dòng LED Driver, Open Frame, Din Rail...). Viết trung lập: "danh sách của hãng gồm ...", không nói đơn vị khác là giả.
- Cảnh báo hàng nhái của hãng: https://www.meanwell.com/newsInfo.aspx?c=4&i=909 (chưa đọc nguyên văn). Bài meanwellaustralia.com.au "watch out for fake mean well power supplies" (chỉ dùng làm gợi ý): nhãn in không nhất quán, model không có thật (LPV-200-12 vỏ kim loại), website giả danh đại lý (meanwell-china.com). Không link; nếu dùng thì ghi phần C và đọc nguyên văn trước.
- Ví dụ model: HLG-240H-48 (48V, 5A, 240W, hiệu suất khoảng 93%, vào 90-305VAC theo Arrow và catalog hãng; IP67 bản không hậu tố, IP65 bản A; bảo hành catalog hãng ghi 7 năm, một datasheet khác ghi 5 năm: đọc datasheet PDF https://www.meanwell.com/Upload/PDF/HLG-240H/HLG-240H-SPEC.PDF, không đọc được thì bỏ số năm). Tra thêm HLG, ELG, XLG, LRS-350-24 từ meanwell.com; số nào không đọc được thì bỏ.
- Giá tham khảo (SERP, 21/12/2026): LRS-350-24 khoảng 800.000 đồng (tudonghoatoancau.com); LRS-350-12 590.000-617.000 đồng (gialuctech.com). Giá HLG/ELG cho đèn nhà xưởng chưa tra: viết bài quét lại ở QALED (meanwellvn.vn), Gia Lực, potech.com.vn; ghi ngày và "giá khác theo nơi bán". Không đưa giá vào bài nếu không quét được.
- Trang HLB: BUFO4-50 (50W, 6.500 lm), mục "1.2 Nguồn LED" ghi "Nguồn hãng Meanwell" và "Nguồn hãng Done", "Khách hàng có thể yêu cầu loại hãng nguồn phù hợp với mức tài chính dự án", hệ số công suất 0,98; https://denlednhaxuongcaocap.com/den-led-nha-xuong-50w/cao-cap-50w/bufo4-50/. Bảo hành và chính sách lấy ở Knowledge 1.1, không chép số hotline từ bài cũ.
- Trang chưa đọc được: không có (4 trang SERP lưu được, dailymeanwell.com.vn và tudonghoatoancau.com quét được qua `serp --luu`; codienhaiau.com, potech.com.vn, Shopee chưa mở, đều là trang bán hàng).
- Ví dụ tính công suất (H2 3): tự tính bằng Python, biên tải nguồn 20-25% là quy ước thiết kế, ghi rõ "quy ước" nếu dùng; không viết thành số liệu của hãng. MF nếu có tính quang thông lấy ở Knowledge 8.2.

## Link
- **Link nội bộ trong bài mới (5):**
  - https://denlednhaxuongcaocap.com/tu-van/led-driver-la-gi/ anchor "LED driver" (H2 1 hoặc H3 driver và tổ ong).
  - https://denlednhaxuongcaocap.com/tu-van/dai-ly-nguon-meanwell/ anchor "đại lý nguồn Meanwell" (H3 tra serial và chọn nơi mua).
  - https://denlednhaxuongcaocap.com/den-led-nha-xuong-100w/ anchor "đèn LED nhà xưởng 100W" (H2 3, ví dụ tính).
  - https://denlednhaxuongcaocap.com/den-led-nha-xuong-150w/ anchor "đèn LED nhà xưởng 150W" (CTA).
  - https://denlednhaxuongcaocap.com/den-led-nha-xuong-50w/cao-cap-50w/bufo4-50/ anchor "đèn công nghiệp BUFO4-50" (H2 6).
- **Link ngoài trong bài mới:** 0 (nguồn hãng Mean Well ghi ở phần C, không link website hãng).
- **Link từ bài cũ về bài mới (3):**
  - nguon-meanwell-24v-350w (ID 5802): câu nói chọn nguồn 24V 350W cho đèn, anchor "nguồn Meanwell cho đèn LED nhà xưởng".
  - dai-ly-nguon-meanwell (ID 5285): câu nói mua hàng chính hãng, anchor "cách nhận biết nguồn Meanwell chính hãng".
  - nguon-meanwell-ha-noi (ID 5250): câu nói nơi bán, anchor "nguồn Meanwell chính hãng".

## Lưu ý khi viết
- Đăng bằng `--update 6049`; slug WP đề nghị `nguon-meanwell-chinh-hang` (slug người dùng đưa, đã có chuyển hướng về bài hiện tại); tên file bài `Bai_nguon-meanwell.md`.
- Chỉ nguồn LED (driver) cho đèn nhà xưởng; một câu nói nguồn tổ ong, DIN, adapter nằm ngoài bài. Không bảng giá theo từng mức điện áp.
- Bài cũ nói "tất cả nguồn Meanwell đạt IP65 trở lên" là sai (tổ ong LRS là loại hở, không phải IP65); viết cấp IP theo từng dòng đọc được từ datasheet.
- Mỗi ý một chỗ: cấp IP và môi trường chỉ ở H2 3 hoặc H3 driver và tổ ong, không lặp ở H2 2 khác; FAQ chỉ ba câu chưa có ở thân bài, bỏ câu nào mà thân bài đã trả lời.
- Không viết "HLB sản xuất nguồn"; không nói "nguồn tốt nhất", "chính hãng duy nhất". Không nêu nhà phân phối nào là duy nhất; ghi đúng "danh sách nhà phân phối trên website hãng" trong phần C.
- Cách chọn mẫu model trong bảng: model hãng ghi dùng cho LED (HLG, ELG, XLG, LRS-350-24) có công suất khớp đèn 50-240W; bảng theo công suất đèn, không theo điện áp.

## Bài cũ
- Ý bỏ chi tiết: (1) bảng giá nguồn 3V, 5V, 12V, 15V, 20V, 24V, 30V, 36V, 42V, 48V, 54V và nguồn tổ ong, giá bán lẻ đồng/bộ 2022-2023 lấy từ đại lý, lỗi thời; mục "3V" thực chất là đầu ra 3,3V; (2) danh sách tên dòng theo từng điện áp (HDR, MDR, NDR, SDR, TDR, WDR, RS, RSP, SE, MSP, HRP, HRPG...) phần lớn là nguồn gắn ray hoặc nguồn công nghiệp, ngoài phạm vi đèn nhà xưởng; (3) "Các loại nguồn đều đảm bảo chống bụi chống nước IP65 trở lên" sai; (4) "Giá thành cao hơn các loại nguồn thông thường" không kèm mốc so sánh; (5) "tổng hợp bảng báo giá bộ nguồn Meanwell chi tiết nhất", "nguồn Meanwell theo loại đèn tốt nhất": từ tuyệt đối; (6) đoạn "Nơi bán nguồn Meanwell Hà Nội" và số hotline 0967569588 (trùng bài nguon-meanwell-ha-noi; số hotline lấy ở Knowledge 1.1); (7) "công ty đèn HLB chuyên cung cấp đèn nhà xưởng cao cấp" dùng "cao cấp" như tên hãng; (8) "để lựa chọn đèn LED nhà xưởng sử dụng nguồn Meanwell chính hãng nên mua tại HLB" khẳng định chưa kiểm chứng; (9) đoạn nhận xét "Phù hợp với các loại đèn LED phổ biến", "Mức giá phong phú" không số liệu; (10) mục đánh số lặp "11" và "12" hai lần; (11) bảng 12V "429.000 - 345.000" sai thứ tự.
- Ảnh cũ bỏ (11): media 6050 (3V), 6051 (5V), 6052 (12V), 6053 (15V), 6054 (20V), 6061 (30V), 6057 (36V), 6058 (42V), 6059 (48V), 6056 (54V), 6060 (tổ ong): ảnh ghép chín bộ nguồn theo từng mức điện áp, có watermark website, minh họa nhiều dòng ngoài phạm vi. Chỉ ba ảnh 6055, 6059, 6057 đã xem trực tiếp; còn lại quyết định theo alt và mục chứa ảnh, cùng kiểu ảnh ghép.

## Chủ đề nên viết bài riêng
- Nguồn Meanwell 12V 30A, 24V 5A, 24V 10A (tìm mua theo model; bài cũ nguon-led-12v-30a, nguon-meanwell-24v-350w đã có).
- Cách chọn LED driver theo dòng và dải dimming 0-10V, DALI cho đèn nhà xưởng (led-driver-la-gi mới là kiến thức chung).
- Đại lý và nơi bán Meanwell theo tỉnh (bài đã có: Hà Nội, đại lý Việt Nam).
