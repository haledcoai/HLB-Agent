<!-- Lưu 2026-12-24T08:07+07:00. Sửa outline đã chốt thì lưu lại bằng tools/nghien_cuu.py luu-outline --ly-do -->

<!-- Bước 2: Outline, 23/12/2026; viết lại bài cũ ID 2766 (đăng bằng --update 2766), giữ URL /tu-van/tu-dien-chieu-sang/ -->

**Bước 2: Outline** (viết lại bài cũ ID 2766; từ khóa chính "tủ điện chiếu sáng")

**1. Loại bài và góc khác biệt:** hướng dẫn chọn và tính tủ điện cho hệ thống đèn LED nhà xưởng. Góc khác biệt: (1) tính dòng điện tủ từ số đèn thật (công suất, hệ số công suất của driver, chia 3 pha) rồi ra bảng chọn nhanh aptomat tổng, thay vì bảng thông số chung của tủ đèn đường; (2) dòng khởi động của đèn LED làm nhảy aptomat khi bật cùng lúc và cách chia nhóm, bật lần lượt.
Khác bài HLB cùng loạt: chưa có bài HLB nào về tủ chiếu sáng nhà xưởng; bài gần nhất `thiet-ke-dien-cong-nghiep` chỉ có công thức chung I = P/U, không tính theo đèn LED, không có dòng khởi động hay chia nhóm. Bài này trả lời xưởng có N đèn LED thì tủ bao nhiêu A, loại nào, chia mấy nhóm, dựa trên thông số đèn B-series trên website HLB và thông số aptomat, contactor của hãng thiết bị điện.

**2. Từ khóa phụ:**
- Giữ trong bài (4): "tủ điều khiển chiếu sáng", "tủ điện chiếu sáng 3 pha", "tủ điện chiếu sáng plc", "tủ điều khiển chiếu sáng 50a" (cùng intent, trùng kết quả top).
- Tách bài riêng: "giá tủ điện chiếu sáng ngoài trời", "báo giá tủ điều khiển chiếu sáng đèn đường" (đèn đường, ngoài phạm vi website).
- Bỏ: "vỏ tủ điện chiếu sáng" (mua vỏ tủ rời, ít giá trị cho chủ xưởng), "tủ điều khiển chiếu sáng thông minh" (hướng đèn đường và IoT, chỉ nhắc PLC trong bài).

**3. Outline**
- H1: Tủ điện chiếu sáng nhà xưởng: cách chọn theo số đèn LED (55 ký tự)
  - SEO title 1: Tủ điện chiếu sáng nhà xưởng bao nhiêu A? Tính theo số đèn (58 ký tự)
  - SEO title 2: Timer, cảm biến hay PLC: tủ chiếu sáng nào hợp nhà xưởng? (57 ký tự)
  - SEO title 3: Đèn LED hay nhảy aptomat? Chọn tủ điện chiếu sáng đúng tải (58 ký tự)
  - Mở bài: câu đầu có "tủ điện chiếu sáng"; trả lời nhanh tủ cho xưởng chọn theo tổng công suất đèn, chia nhóm và cách bật.
- H2: Tủ điện chiếu sáng nhà xưởng gồm những thiết bị nào?
  - H3: Thiết bị bảo vệ trong tủ
    - Aptomat tổng, aptomat nhánh, chống rò: mỗi loại cắt khi nào, đặt ở đâu.
  - H3: Thiết bị đóng cắt và điều khiển
    - Contactor, timer, cảm biến, công tắc auto và tay: đèn bật tắt theo lệnh nào.
  - H3: Sơ đồ nguyên lý tủ cho một xưởng
    - Cách nối aptomat, contactor, timer cho một nhóm đèn, đọc sơ đồ theo thứ tự.
- H2: Chọn loại tủ: Timer, cảm biến ánh sáng hay PLC
  - H3: Tủ Timer
    - Bật tắt theo giờ cài sẵn, rẻ nhất; hợp xưởng làm việc theo ca cố định.
  - H3: Tủ cảm biến ánh sáng
    - Giảm hoặc tắt đèn khi có ánh sáng ngày qua mái lấy sáng; hợp xưởng có tấm lấy sáng.
  - H3: Tủ PLC và điều khiển từ xa
    - Nhiều vùng, nhiều lịch, giám sát từ xa; hợp xưởng lớn. Kết luận chọn A khi, chọn B khi.
- H2: Tính dòng điện tủ từ số đèn LED
  - Công thức dòng 3 pha theo tổng công suất đèn, hệ số công suất driver và hệ số dự phòng.
  - H3: Ví dụ 80 đèn LED 150W cho xưởng 3 pha
    - Tính từng bước ra dòng tổng, chọn aptomat tổng và dây, ghi hệ số dự phòng.
  - H3: Bảng chọn nhanh aptomat tổng theo công suất đèn
    - Bảng tổng công suất đèn 5, 10, 20, 40 kW ra dòng tính toán và cỡ aptomat tổng 3 pha.
- H2: Aptomat nhảy khi bật đèn: nguyên nhân và cách xử lý
  - Driver LED hút dòng khởi động lớn trong vài mili giây; chọn đường cong aptomat, chia nhóm, bật lần lượt.
- H2: Chia nhóm mạch và cân tải 3 pha cho xưởng
  - Chia theo dãy đèn, vùng làm việc, ca; mỗi nhóm một aptomat nhánh, tải ba pha lệch dưới mức cho phép.
- H2: Vỏ tủ, cấp bảo vệ IP và vị trí đặt tủ trong xưởng
  - Xưởng bụi, ẩm, hóa chất chọn IP nào; đặt tủ gần cửa, cao hơn sàn bao nhiêu, tránh nguồn nhiệt.
- H2: Giá tủ điện chiếu sáng tham khảo theo dòng điện
  - Khoảng giá một tủ trên thị trường theo dòng 50A đến 100A, loại PLC đắt hơn timer.
- H2: Chọn tủ cho xưởng của bạn
  - Chọn timer khi ca cố định, PLC khi nhiều vùng; CTA gửi thông tin xưởng để HLB tính số đèn và gợi ý nhóm mạch.
- H2: Câu hỏi thường gặp về tủ điện chiếu sáng nhà xưởng
  - H3: Tủ điện chiếu sáng khác tủ điện phân phối ở điểm nào?
    - Tủ chiếu sáng có thêm phần điều khiển đóng cắt theo giờ hoặc cảm biến; tủ phân phối chỉ chia điện.
  - H3: Chủ xưởng có tự đấu nối tủ điện chiếu sáng được không?
    - Không nên; thợ điện có chuyên môn đấu nối và nghiệm thu, chủ xưởng kiểm tra lại các điểm gì.
  - H3: Tủ chiếu sáng có cần chống sét lan truyền không?
    - Có nên lắp chống sét lan truyền khi xưởng ở vùng nhiều sét hoặc đường dây trên không dài.

**4. Câu hỏi cho người dùng:**
1. Chủ đề tủ điện thuộc lĩnh vực điện, nằm ngoài danh mục HLB bán, và SERP phần lớn viết cho đèn đường. Đồng ý viết hướng tư vấn tủ cho chiếu sáng nhà xưởng, không bán tủ, CTA kéo về báo giá và tính số đèn? Không đồng ý thì giữ bài cũ, không viết lại.
2. HLB có đối tác cung cấp hoặc tư vấn thiết kế tủ điện cho khách (thông tin nội bộ) không? Có thì CTA thêm dịch vụ này; không thì bài chỉ hướng dẫn chọn, tính.

**5. CTA:** khách gửi diện tích, chiều cao trần, số đèn hoặc công suất đang dự kiến, xưởng chạy một hay nhiều ca; HLB tính số lượng đèn và gợi ý cách chia nhóm mạch để người thiết kế tủ lấy làm căn cứ.

**6. Ảnh:**
- **Ảnh bài cũ dùng lại** (3 ảnh, đã xem; cả ba có watermark tên website, `tao-anh` xử lý khi cắt):

| Media ID | Link xem | Ảnh cho thấy | Heading dùng |
|---|---|---|---|
| 2770 | https://denlednhaxuongcaocap.com/?attachment_id=2770 | Tủ điện công nghiệp mở cửa, hàng aptomat, contactor, rơ le trong ruột tủ | H2 Tủ điện chiếu sáng nhà xưởng gồm những thiết bị nào? |
| 2767 | https://denlednhaxuongcaocap.com/?attachment_id=2767 | Bố trí thiết bị trong tủ: ổn áp, rơ le thời gian, contactor, cầu chì, cầu đấu | H3 Sơ đồ nguyên lý tủ cho một xưởng |
| 2768 | https://denlednhaxuongcaocap.com/?attachment_id=2768 | Sơ đồ một sợi: aptomat tổng chia 4 nhánh, mỗi nhánh một aptomat và contactor | H2 Chia nhóm mạch và cân tải 3 pha cho xưởng |

Bỏ 5 ảnh cũ.
- **Model đèn:** ví dụ 80 đèn dùng B6-150 (150W, hệ số công suất 0,8), B6 chưa dùng bài blog nào (luân phiên mục 5.3).
- **Chỗ ảnh mới:**
  - H3 Ví dụ 80 đèn LED 150W cho xưởng 3 pha: ảnh đèn B6-150 lấy từ trang sản phẩm website HLB.
  - H3 Bảng chọn nhanh aptomat tổng theo công suất đèn: khó có ảnh thật vì là bảng số, dùng bảng chữ trong bài.
  - H2 Giá tủ điện chiếu sáng tham khảo: khó có ảnh thật, HLB không bán tủ nên không có ảnh sản phẩm của mình.
