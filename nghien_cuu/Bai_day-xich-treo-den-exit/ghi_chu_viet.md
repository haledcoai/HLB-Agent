## Dữ liệu cần dùng

Không có model đèn nhà xưởng HLB trong bài. Các số dưới đây đã đọc ngày 23/12/2026; số nào ghi "tra khi viết" thì agent viết phải tra được nguồn mới dùng, không tra được thì bỏ (không placeholder).

| Số liệu | Nguồn | Đúng cho |
|---|---|---|
| Dây xích treo trần đèn Exit P3205, giá 666.000 VND đã VAT, màu xám, tương thích đèn Exit PEXM27U | https://paragon.com.vn/shop/day-xich-treo-tran-den-exit-p3205/ | Chỉ phụ kiện P3205 của Paragon cho PEXM27U (trang mô tả còn nhầm "đế pát gắn tường"). Hãng HLB không bán |
| Cỡ xích 1,2 / 1,6 / 1,8 / 2 / 3 / 4,2 / 6 mm và giá theo mét (2 mm: 21.600-27.000 đ/m, đã VAT 10%; 1,6 mm: 10.600-15.000 đ/m) | Trang tư vấn xích treo đèn exit của website vệ tinh HALEDCO (tra cứu, SERP vị trí 2, không link, không nhắc trong bài) | Báo giá một đơn vị bán, cùng bảng với bài tổng hợp trên blog; đối chiếu thêm Shopee và Giang Nam trước khi ghi "khoảng giá thị trường" |
| Xích inox 304 phi 2 (2 mm) bán trên Shopee | https://shopee.vn/ (tìm "Dây xích inox 304 phi 2 treo đèn", mở trang đầu SERP); trang chưa mở được giá | Một gian hàng; chỉ dùng để đối chiếu khoảng giá |
| Giang Nam: xích treo đèn exit, bảo hành 12 tháng, giá liên hệ | https://www.giangnamvietnam.com/san-pham/xich-treo-den-exit/ | Một đơn vị bán, không có số tải. Không dùng làm số liệu giá |
| Độ rọi tối thiểu đường thoát nạn, vị trí biển chỉ dẫn, độ cao lắp: TCVN 13456:2022 (phương tiện chiếu sáng sự cố và biển chỉ dẫn thoát nạn) | https://www.canhsatpccc.gov.vn/Portals/0/VBPL/Tieuchuan_PCCC/11.%20TCVN%2013456%202022%20Ph%C6%B0%C6%A1ng%20ti%E1%BB%87n%20chi%E1%BA%BFu%20s%C3%A1ng%20s%E1%BB%B1%20c%E1%BB%91.pdf (đọc bằng curl rồi pypdf, trích đúng điều khoản) | Mã TCVN 13456 chưa có trong `tieu_chuan_da_kiem.csv`: thêm một dòng có link nguồn và ngày rồi mới dùng. Không tra được điều khoản về xích hoặc độ cao thì bỏ ý, đừng ghi |
| Trọng lượng đèn exit (một mặt, hai mặt, có pin) | Trang hãng Paragon (PEXM27U, mã khác), Kentom, đại lý đèn exit đọc được | Tra khi viết. Nhiều trang không ghi kg: nếu chỉ tra được 2-3 mẫu thì ví dụ tính ghi rõ là mẫu cụ thể, không ghi "đèn exit thường nặng X kg" |
| Tải làm việc (WLL) hoặc tải phá hủy xích inox 1,2-2 mm | Tra catalog hãng xích, bảng tải xích inox/mạ kẽm | Tra khi viết. Bài cũ và bài top ghi "chịu dưới 2 kg" không có nguồn: không chép. Không tra được thì ví dụ tính chỉ dùng hệ số an toàn làm giả định, ghi "ước tính" |

Trang chưa đọc được hoặc đọc không đủ: Shopee (trang động, không có giá trong bản lưu), thuvienphapluat.vn, lawnet.vn (chuyển hướng). Trang capthepmienbac.com.vn bị lỗi mã hóa nên chỉ đọc được phần đầu, giá 6.000 đ/m không rõ cỡ.

## Link

**Link nội bộ trong bài mới (4 link):**
- Danh mục: "đèn LED nhà xưởng 100W" https://denlednhaxuongcaocap.com/den-led-nha-xuong-100w/ (đặt ở H2 kết bài, câu nói HLB tư vấn chiếu sáng xưởng).
- Bài Tư vấn: "3 cách treo đèn nhà xưởng" https://denlednhaxuongcaocap.com/tu-van/3-cach-treo-den-nha-xuong/ (đặt ở H3 xích exit khác xích highbay, khi nói treo đèn highbay có cách riêng).
- Bài Tư vấn: "7 bước thi công đèn nhà xưởng" https://denlednhaxuongcaocap.com/tu-van/7-buoc-thi-cong-den-nha-xuong/ (đặt ở H2 5 bước treo, nhắc làm việc trên cao).
- Bài Tư vấn: "đèn LED highbay" https://denlednhaxuongcaocap.com/tu-van/den-led-highbay-la-gi/ (nếu cần giải thích highbay ở H3 xích exit khác xích highbay). Chỉ chọn một trong hai bài treo/highbay nếu bài đọc thấy lặp.

**Link ngoài trong bài mới:** 0-1. Chỉ khi dẫn TCVN 13456:2022 ở FAQ về PCCC, link tới văn bản của Cục Cảnh sát PCCC (canhsatpccc.gov.vn) nếu mở được; không link trang bán hàng, không link Paragon.

**Link từ bài cũ về bài mới (3 bài, đề xuất):**
- https://denlednhaxuongcaocap.com/tu-van/3-cach-treo-den-nha-xuong/: câu "Đèn exit nhẹ hơn nhiều và dùng xích riêng." anchor "dây xích treo đèn exit".
- https://denlednhaxuongcaocap.com/tu-van/7-buoc-thi-cong-den-nha-xuong/: ở bước treo đèn, câu nhắc lối thoát hiểm, anchor "xích treo đèn exit".
- https://denlednhaxuongcaocap.com/tu-van/thiet-ke-chieu-sang-nha-xuong/: ở phần chiếu sáng sự cố, anchor "chọn cỡ xích treo đèn exit". Đọc bài cũ trước khi đề xuất, bỏ nếu không có chỗ hợp.

## Lưu ý khi viết

- Slug giữ `chon-day-xich-treo-den-exit` (bài cũ ID 2197, đăng bằng `--update 2197`). Tiêu đề mới theo SEO title người dùng chọn.
- Bài cũ sai ở chỗ "ngắt điện toàn tòa nhà" khi treo đèn exit: viết "ngắt nhánh cấp điện cho đèn exit và báo ban quản lý xưởng vì đèn exit nối nguồn thoát hiểm". Đèn exit thường có pin sạc nên sau khi ngắt điện vẫn còn nguồn trong đèn: kiểm tra cách nhà sản xuất hướng dẫn, chỉ ghi nếu tra được.
- Ví dụ tính tải (H3 Ví dụ tính tải): trọng lượng đèn lấy từ một mẫu đã tra được; chia 2 sợi; hệ số an toàn là giả định của người viết ghi rõ "ước tính"; kết quả chỉ để chọn cỡ, không thay hồ sơ kỹ thuật. Kiểm lại phép tính bằng Python.
- Giá (H2 giá): theo mét, một chữ số thập phân khi viết trong câu không áp (giá nghìn đồng); ghi đơn vị "nghìn đồng một mét". Là khoảng giá thị trường từ nhiều đơn vị, không gắn ngày trong bài; ngày và nguồn để phần C. Hai mức thấp nhất và cao nhất chỉ áp cho giá từ website HLB, bài này không có.
- Không nói "đạt chuẩn PCCC" cho xích nếu không có văn bản nêu. FAQ PCCC chỉ viết điều đã trích được từ TCVN 13456:2022; không trích được thì bỏ câu hỏi đó và thay bằng câu hỏi khác thân bài chưa trả lời.
- Không mở bài kiểu giới thiệu đèn exit (bài cũ làm vậy); câu đầu trả lời chọn xích. Không giới thiệu HLB trước H2 đầu.
- Mỗi ý một chỗ: tải và đầu móc xích exit vs highbay chỉ ở H3 1.2; tải cỡ xích ở H2 3; chiều dài và móc ở H2 4; lỗi hay gặp chỉ gồm lỗi chưa có ở H2 1-5 (xích hở mắt, một sợi chịu hết tải, treo gần cầu trục, gió quạt làm đèn đung đưa); FAQ không nhắc lại.
- Phạm vi: HLB không bán đèn exit và xích. Không nêu tên HLB là nơi bán, không "HLB có xích". Tên hãng (Paragon) chỉ ở giá và ảnh phụ kiện.

## Bài cũ (ID 2197)

Ý bỏ chi tiết và lý do:
- Bảng giá "xích inox 25.000-80.000 đ/m, mạ kẽm 35.000-110.000, sắt 65.000-150.000": ghi "tổng hợp từ nhiều nguồn", không nguồn, khoảng rộng, không theo cỡ. Thay bằng giá theo cỡ và chất liệu có nguồn.
- "Chịu lực khoảng 2 kg trở xuống" và "chịu được 20 kg": không nguồn, không điều kiện thử.
- "Xích hợp kim nhôm": không có nguồn kỹ thuật, nhôm không dùng làm xích treo đèn thoát hiểm.
- "Xích inox 304 là loại bán chạy nhất", "inox cao cấp", "thẩm mỹ cao", "bền đẹp": quảng cáo chưa kiểm chứng, tính từ đứng một mình.
- "Ngắt điện toàn tòa nhà" ở bước 2: sai mức, đèn exit chỉ cần ngắt nhánh.
- Đoạn nơi bán, "Đèn Led Nhà Xưởng Cao Cấp cung cấp đèn kèm dây xích": không có dữ liệu HLB, và tên "Đèn Led Nhà Xưởng Cao Cấp" bị cấm dùng như tên hãng.
- Ứng dụng xích 1,2-1,6 mm cho túi xách, trâm cài tóc, treo cây cảnh, xích vật nuôi, trang trí lễ hội: ngoài phạm vi.
- Đèn exit hai mặt "dùng ở hầm gửi xe", siêu thị, rạp chiếu phim: ngoài phạm vi (chỉ giữ nhà xưởng, kho).
- Các dòng "Xem thêm" máng đèn, tủ điện chiếu sáng, móc treo đèn: không liên quan, bỏ.
- Mục lục "Toggle" và câu "Trên đây là một số thông tin chúng tôi tổng hợp": hậu trường, văn mẫu.
- Bảng "giống nhau": chỉ có hai ý chung chung (chất liệu, ứng dụng), bỏ; bảng "khác nhau" giữ ý khác ở tải và đầu móc, bỏ ô "giá khá mềm", "chất lượng lớp phủ".
- Cỡ "2 mm là lớn nhất": sai, xích exit còn có 3 mm trở lên; tải còn phụ thuộc cấu tạo mắt xích.

Ảnh cũ bỏ: không có (dùng cả 4 ảnh). Ảnh 2200 (đèn exit Thắp Sáng, hãng khác) và 2201 có watermark "DENLEDNHAXUONGCAOCAP" đè lên ảnh; `tao-anh` quyết định cắt hay chuyển. Ảnh 2200 là đèn một mặt có hai vòng treo, hợp H3 xích exit khác xích highbay chỉ vì thấy được vòng treo: nếu không dùng được ý đó thì bỏ ảnh 2200 và ghi lý do ở phần C.

## Chủ đề nên viết bài riêng

- Dây xích và móc treo đèn highbay nhà xưởng: chọn theo trọng lượng đèn 100-300W, điểm treo, hệ số an toàn (từ khóa "dây xích treo đèn highbay", "xích treo đèn nhà xưởng", "móc treo đèn highbay"). Gắn trực tiếp với sản phẩm HLB nên nên làm trước các bài phụ kiện khác.
- Đèn exit trong nhà xưởng: số lượng, khoảng cách, độ rọi sự cố theo TCVN 13456:2022 (tìm "đèn exit nhà xưởng"); cần đọc đủ văn bản trước khi lập từ khóa.
