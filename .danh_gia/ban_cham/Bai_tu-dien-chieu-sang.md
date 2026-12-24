# A. Thông tin SEO

| Trường | Nội dung |
|---|---|
| Focus keyword | tủ điện chiếu sáng |
| SEO title | Tủ điện chiếu sáng nhà xưởng bao nhiêu A? Tính theo số đèn |
| Meta description | Tủ điện chiếu sáng nhà xưởng bao nhiêu A? Tính dòng theo số đèn LED, xem bảng chọn aptomat tổng, cách chia nhóm 3 pha và xử lý aptomat nhảy khi bật đèn. |
| Slug | tu-dien-chieu-sang |
| Category | Tư vấn |
| Tag | tủ điều khiển chiếu sáng, aptomat tổng, tính dòng điện 3 pha, tủ PLC chiếu sáng, chiếu sáng nhà xưởng |
| Excerpt | Cách tính dòng và chọn aptomat tổng cho tủ chiếu sáng nhà xưởng từ số đèn LED, kèm cách chia nhóm 3 pha và chọn timer, cảm biến hay PLC. |

# B. Nội dung bài viết

# Tủ điện chiếu sáng nhà xưởng: cách chọn theo số đèn LED

Tủ điện chiếu sáng nhà xưởng chọn theo tổng công suất đèn, không theo cỡ vỏ tủ. Với 80 đèn LED 150W hệ số công suất 0,8, aptomat tổng 3 pha cần 32A; nếu driver cho phép 7 bộ trên aptomat C 16A, chia 12 nhánh. Chia nhánh quá lớn thì aptomat vẫn nhảy lúc bật, dù tổng dòng thấp.

## Tủ điện chiếu sáng nhà xưởng gồm những thiết bị nào?

Tủ gồm hai phần nối với nhau: mạch động lực đưa điện 3 pha tới các nhóm đèn, và mạch điều khiển ra lệnh đóng cắt cho mạch động lực. Mỗi thiết bị dưới đây thuộc một trong hai phần đó.

[ẢNH: Ruột tủ điện chiếu sáng với hàng aptomat, contactor và rơ le | alt: Tủ điện chiếu sáng mở cửa, thấy hàng aptomat, contactor và rơ le | tên file: tu-dien-chieu-sang-aptomat-contactor-ro-le.jpg]

### Thiết bị bảo vệ trong tủ

**Aptomat tổng:** đặt ngay sau điểm nhận điện, cắt cả tủ khi quá tải hoặc ngắn mạch. Đây cũng là chỗ ngắt điện khi bảo trì.

**Aptomat nhánh:** mỗi nhóm đèn một cái. Nhánh nào có sự cố thì chỉ nhánh đó ngắt, các nhóm còn lại vẫn sáng.

**Chống rò:** cắt khi điện rò xuống vỏ đèn hoặc khung giàn, bảo vệ người chạm vào. Mức 30 mA hay dùng để bảo vệ người.

Driver LED nào cũng rò một ít điện ra đất. Driver Meanwell HLG-150H rò dưới 0,75 mA mỗi bộ, nên 80 bộ nối chung một chống rò 30 mA có thể cộng thành 60 mA và làm nó nhảy khi vừa đóng điện. Vì vậy chống rò đặt theo từng nhánh, không đặt một cái chung cho cả xưởng.

### Thiết bị đóng cắt và điều khiển

**Contactor:** công tắc từ đóng cắt cả nhóm đèn theo lệnh từ mạch điều khiển. Chọn contactor có dòng định mức lớn hơn dòng nhánh một cấp, vì tiếp điểm chịu dòng điện lớn hơn bình thường mỗi lần bật.

**Timer (rơ le thời gian):** cấp lệnh bật tắt theo giờ cài sẵn. Loại điện tử cần pin giữ giờ, nếu không thì mất điện xong là lệch lịch.

**Cảm biến ánh sáng:** cấp lệnh theo độ sáng thực tế trong xưởng.

**Công tắc Auto - Tay - Off:** ở vị trí Auto, đèn nghe lệnh timer hoặc cảm biến. Vị trí Tay bật đèn bằng tay, kể cả khi timer đang để tắt, hữu ích lúc tăng ca đột xuất. Vị trí Off cắt hẳn lệnh bật.

### Sơ đồ nguyên lý tủ cho một xưởng

[ẢNH: Bố trí ổn áp, rơ le thời gian, contactor, cầu chì và cầu đấu trong tủ | alt: Bố trí rơ le thời gian, contactor, cầu chì và cầu đấu trong tủ điện chiếu sáng | tên file: bo-tri-ro-le-thoi-gian-contactor-cau-dau.jpg]

Đọc sơ đồ theo đường đi của điện, từ nguồn tới đèn, gồm bốn bước:

1. Nguồn 3 pha vào aptomat tổng, rồi chia ra thanh cái.
2. Từ thanh cái, mỗi nhóm đèn lấy điện qua một aptomat nhánh.
3. Sau aptomat nhánh là tiếp điểm contactor, đóng thì điện đi tiếp ra đèn.
4. Cuộn contactor nhận lệnh từ mạch điều khiển 220V: công tắc Auto - Tay - Off, timer hoặc cảm biến, qua một aptomat nhỏ riêng.

Nắm thứ tự này, bạn đọc được bản vẽ của bất kỳ tủ chiếu sáng nào, kể cả khi nhà thầu dùng ký hiệu khác nhau. Còn một câu hỏi phải quyết trước khi mua tủ: lệnh bật tắt đến từ đâu.

## Chọn loại tủ: Timer, cảm biến ánh sáng hay PLC

Ba loại tủ khác nhau ở một điểm: ai ra lệnh cho contactor. Phần động lực (aptomat, contactor, đèn) giống nhau cả ba.

### Tủ Timer

Tủ timer bật tắt đèn theo giờ cài sẵn, thường có nhiều mốc trong ngày và trong tuần. Cấu hình đơn giản, giá thấp hơn hai kiểu còn lại, sửa chữa dễ.

Loại này hợp xưởng làm việc theo ca cố định, ví dụ hai ca từ 6 giờ đến 22 giờ. Khi lịch đổi (ngày lễ, tăng ca), ai đó phải ra tủ chỉnh lại, hoặc dùng công tắc Tay.

### Tủ cảm biến ánh sáng

Tủ cảm biến đóng cắt đèn theo độ sáng. Xưởng mái tôn có tấm lấy sáng thì ban ngày vùng dưới tấm đã đủ sáng, đèn ở đó có thể tắt hoặc giảm. Bạn xem thêm cách chọn và đặt [cảm biến cường độ ánh sáng](https://denlednhaxuongcaocap.com/tu-van/cam-bien-cuong-do-anh-sang/) cho xưởng.

Hai điểm hay sai: đặt cảm biến ở chỗ không nhận ánh sáng ngày thật, và không cài độ trễ nên đèn nhấp nháy mỗi khi mây che nắng. Muốn giảm sáng theo từng mức thì driver của đèn phải có ngõ dimming 0-10V hoặc DALI. Kiểm điều này trước khi đặt đèn, vì không có ngõ dimming thì cảm biến chỉ bật hoặc tắt được cả nhóm.

### Tủ PLC và điều khiển từ xa

Tủ PLC dùng bộ điều khiển lập trình (PLC) để cài lịch riêng cho từng nhóm đèn, kết hợp cảm biến và giám sát từ xa qua mạng.
Chọn timer khi xưởng có một khu và ca cố định. Chọn cảm biến khi có tấm lấy sáng và nhóm đèn gần đó tách riêng được. Chọn PLC khi xưởng có nhiều vùng với lịch khác nhau, cần xem trạng thái từ xa, hoặc cần bật từng nhóm theo thứ tự.

Lựa chọn loại tủ chưa đủ, vì cỡ dòng của tủ phải tính từ số đèn.

## Tính dòng điện tủ từ số đèn LED

Dòng điện cho tủ điện chiếu sáng 3 pha tính theo công thức:

**I = P / (√3 x U x PF)**

Trong đó P là tổng công suất đèn (W), U là điện áp dây 380V, PF là hệ số công suất của đèn. PF cho biết bao nhiêu phần dòng điện thực sự tạo ra công suất cho đèn: PF càng thấp, cùng công suất thì dòng càng lớn. Số đèn lấy từ [cách tính chiếu sáng nhà xưởng](https://denlednhaxuongcaocap.com/tu-van/tinh-toan-chieu-sang-nha-xuong/) trước, rồi mới tính tủ.

Dòng tính ra nhân thêm hệ số dự phòng 1,25. Đó là thói quen thiết kế để aptomat không làm việc sát dòng định mức, không phải số theo tiêu chuẩn.

### Ví dụ 80 đèn LED 150W cho xưởng 3 pha

Giả định: xưởng điện 3 pha 4 dây 380/220V, dùng 80 [đèn LED nhà xưởng 150W](https://denlednhaxuongcaocap.com/den-led-nha-xuong-150w/) model B6-150, hệ số công suất 0,8, điện áp vào 165-240 VAC. Đèn chia đều ba pha nên dòng mỗi pha bằng dòng tính ra.

[ẢNH: Đèn LED nhà xưởng B6-150 công suất 150W | alt: Đèn LED nhà xưởng B6-150 150W dùng cho ví dụ tính tủ | tên file: den-led-nha-xuong-b6-150-150w.jpg]

1. Tổng công suất: 80 x 150W = 12.000W (12 kW).
2. Dòng tính toán: I = 12.000 / (√3 x 380 x 0,8) = 22,8 A.
3. Dòng sau dự phòng: 22,8 x 1,25 = 28,5 A.
4. Chọn aptomat tổng 3P cỡ chuẩn gần nhất không nhỏ hơn 28,5 A: **32A**.

Dự kiến thêm đèn sau này thì chọn 40A, nhưng khi đó dây cấp cho tủ cũng phải chọn theo 40A. Tiết diện dây do người thiết kế chọn theo cách đi dây và nhiệt độ môi trường. Kết quả chỉ để ước lượng ban đầu, bản vẽ cuối do kỹ sư điện chốt.

### Bảng chọn nhanh aptomat tổng theo công suất đèn

Bảng dưới tính cho đèn có hệ số công suất 0,8, điện áp 380V, đã nhân dự phòng 1,25. Cột cuối dành cho driver có PF 0,95 trở lên, dòng nhỏ hơn.

| Tổng công suất đèn | Dòng tính toán (PF 0,8) | Sau dự phòng 1,25 | Aptomat tổng 3P | Nếu PF 0,95 |
|---|---|---|---|---|
| 5 kW | 9,5 A | 11,9 A | 16A | 10A |
| 10 kW | 19,0 A | 23,7 A | 25A | 20A |
| 20 kW | 38,0 A | 47,5 A | 50A | 40A |
| 40 kW | 76,0 A | 95,0 A | 100A | 80A |

Cỡ aptomat lấy theo dãy chuẩn 10, 16, 20, 25, 32, 40, 50, 63, 80, 100A. Tủ điều khiển chiếu sáng 50A đủ cho tổng công suất đèn khoảng 20 kW với đèn PF 0,8, tức khoảng 130 đèn 150W.

Tổng công suất nằm giữa hai dòng trong bảng thì tính lại bằng công thức ở trên, không nội suy. Aptomat tổng đúng cỡ vẫn có thể nhảy ngay khi bật đèn, vì lúc đóng điện dòng không giống dòng tính ở trên.

## Aptomat nhảy khi bật đèn: nguyên nhân và cách xử lý

Driver LED có tụ lọc, lúc đóng điện tụ nạp rất nhanh và hút dòng xung lớn hơn nhiều lần dòng làm việc, trong vài trăm micro giây. Driver Meanwell HLG-150H (150W) có dòng xung 65A khi bật nguội ở 230 VAC, trong khi dòng làm việc chỉ khoảng 0,75 A. Một nhánh có nhiều driver bật cùng lúc thì các xung này chồng nhau.

Dấu hiệu nhận biết: aptomat nhảy đúng lúc đóng điện dù tổng dòng đo được còn thấp. Nhảy sau vài phút hoặc vài giờ thường là quá tải hoặc chạm chập, không phải dòng xung.

Ba cách xử lý, theo thứ tự nên thử:

- **Đổi đường cong aptomat:** loại B cắt tức thời ở mức 3-5 lần dòng định mức, loại C ở 5-10 lần, loại D ở 10-20 lần. Nhánh đèn LED thường dùng loại C.
- **Giới hạn số driver mỗi nhánh:** HLG-150H chỉ nên lắp tối đa 4 bộ trên aptomat loại B 16A, hoặc 7 bộ trên loại C 16A, ở 230 VAC.
- **Bật lần lượt:** contactor từng nhóm đóng cách nhau vài giây, bằng rơ le thời gian trễ hoặc PLC, để các xung không dồn vào một lúc.

Số driver tối đa phụ thuộc hãng và model driver, nên lấy từ datasheet của driver trong đèn bạn mua. Giới hạn đó cũng quyết định cách chia nhánh ở phần tiếp theo.

## Chia nhóm mạch và cân tải 3 pha cho xưởng

Chia nhóm theo một trong ba cách, tùy xưởng. Theo dãy đèn: mỗi gian hoặc mỗi nhịp nhà một nhóm. Theo vùng làm việc: khu máy, kho, lối đi. Theo ca: khu chạy ca đêm tách riêng để tắt phần còn lại. Mỗi nhóm có một aptomat nhánh và một contactor. Sơ đồ dưới minh họa một tủ chia 4 nhánh; xưởng lớn hơn chỉ thêm nhánh theo cùng cách.

[ẢNH: Sơ đồ một sợi: aptomat tổng chia 4 nhánh, mỗi nhánh một aptomat và contactor | alt: Sơ đồ một sợi tủ điện chiếu sáng chia 4 nhánh, mỗi nhánh có aptomat và contactor | tên file: so-do-mot-soi-tu-dien-chieu-sang-4-nhanh.jpg]

Giả sử driver trong đèn cũng cho phép tối đa 7 bộ trên aptomat C 16A như HLG-150H. Với xưởng 80 đèn ở ví dụ trên, giới hạn này dẫn tới 12 nhánh, 4 nhánh mỗi pha, mỗi nhánh 6-7 đèn. Dòng một nhánh 7 đèn khoảng 6 A, còn xa mức 16A, nên điều quyết định số đèn mỗi nhánh là giới hạn của driver chứ không phải dòng làm việc.

Phân đều đèn cho ba pha để dòng không lệch. Xưởng 80 đèn chia 27, 27 và 26 đèn cho ba pha, dòng khoảng 23,0; 23,0 và 22,2 A. Pha nào đèn nhiều hơn thì pha đó nóng hơn, và dây trung tính phải gánh phần chênh. Dây trung tính nên chọn bằng tiết diện dây pha, không giảm, vì dòng sóng hài bậc 3 của driver cộng dồn trên dây này.

12 nhánh với 12 aptomat và contactor cần một vỏ tủ đủ chỗ, và vỏ đó phải chịu được bụi, ẩm của xưởng.

## Vỏ tủ, cấp bảo vệ IP và vị trí đặt tủ trong xưởng

Cấp bảo vệ IP (theo TCVN 4255:2025) gồm hai chữ số: số đầu chống bụi, số sau chống nước. Chọn IP của vỏ tủ theo môi trường xưởng:

- **IP40:** tủ đặt trong phòng điện riêng, khô, sạch.
- **IP54:** xưởng bụi vừa, nước bắn khi vệ sinh. Một mẫu tủ 100A vỏ thép dày 1,2 mm trên thị trường có cấp này.
- **IP65:** xưởng gỗ, dệt, xi măng, bột có nhiều bụi mịn, hoặc xưởng rửa nền bằng vòi áp lực.

Xưởng có hơi hóa chất ăn mòn thì chọn vỏ inox hoặc vỏ thép sơn tĩnh điện dày hơn. Khi đặt tủ, yêu cầu đơn vị lắp ráp theo bộ IEC 61439; phần [IEC 61439-1](https://webstore.iec.ch/en/publication/32338) nêu quy tắc chung cho tổ hợp đóng cắt và điều khiển hạ áp.

Về vị trí, đặt tủ gần cửa vào xưởng để người trực bật tắt không phải đi sâu vào trong. Tránh chỗ có nước chảy khi vệ sinh, tránh cạnh lò sấy, máy nén khí hay đường ống nóng vì nhiệt làm contactor và driver chóng xuống cấp.

Chừa khoảng trống phía trước đủ để mở cửa tủ và đứng thao tác. Cấp IP, độ dày vỏ và thiết bị bên trong cũng là những thứ làm giá tủ khác nhau.

## Giá tủ điện chiếu sáng tham khảo theo dòng điện

HLB không bán tủ điện. Giá dưới đây là mức thị trường của các đơn vị cơ khí điện, để bạn lập ngân sách; tủ 50-100A dao động khoảng 5,5 đến 12,9 triệu đồng.

| Loại tủ | Dòng | Giá tham khảo (đồng) |
|---|---|---|
| Tủ chiếu sáng dùng thiết bị LS | 50A | 5.540.000 |
| Tủ phân phối chiếu sáng ngoài trời dùng thiết bị LS | 60A | 5.720.000 |
| Tủ chiếu sáng ngoài trời tích hợp PLC Siemens LOGO | 75A | 12.500.000 |
| Tủ vỏ thép 1,2 mm, IP54, kèm giá đỡ | 100A | 7.500.000 |
| Tủ chiếu sáng công cộng 3 pha | 100A | 12.870.000 |

Tủ đặt ngoài trời có vỏ kín hơn tủ đặt trong xưởng, nên coi giá các mẫu ngoài trời là mức trên khi lập ngân sách. Mẫu 75A tích hợp PLC có giá gấp hơn hai lần mẫu 60A dùng aptomat LS. Hai mẫu 100A chênh gần 5,4 triệu đồng: một mẫu dùng cho chiếu sáng công cộng, một mẫu vỏ thép 1,2 mm kèm giá đỡ. Giá còn đổi theo thời điểm và cấu hình.

Khi xin báo giá, yêu cầu đơn vị ghi rõ hãng, dòng định mức của aptomat và contactor, khả năng cắt ngắn mạch (kA), độ dày vỏ. Có vậy mới so được các báo giá cùng điều kiện.

## Chọn tủ cho xưởng của bạn

Tủ điện chiếu sáng đúng với xưởng khi khớp ba thứ: dòng aptomat tổng tính từ số đèn, số nhánh theo giới hạn driver, và loại điều khiển theo cách xưởng làm việc. Xưởng một khu, ca cố định, dưới 20 kW đèn: tủ timer với aptomat tổng 50A trở xuống là đủ. Xưởng có tấm lấy sáng: thêm cảm biến cho nhóm gần tấm. Xưởng nhiều khu, nhiều ca hoặc cần giám sát từ xa: tủ PLC.

Gửi diện tích, chiều cao trần, số đèn dự kiến và số ca mỗi ngày cho HLB qua hotline 0967569588 hoặc trang [liên hệ HLB](https://denlednhaxuongcaocap.com/lien-he/). HLB tính số đèn và gợi ý cách chia nhóm mạch cho người thiết kế tủ.

## Câu hỏi thường gặp về tủ điện chiếu sáng nhà xưởng

### Tủ điện chiếu sáng khác tủ điện phân phối ở điểm nào?

Tủ chiếu sáng có thêm phần điều khiển: contactor cùng timer, cảm biến hoặc PLC để đèn tự bật tắt theo giờ hay theo độ sáng. Tủ phân phối chỉ chia điện bằng aptomat tới các tải, không ra lệnh đóng cắt. Xưởng nhỏ đôi khi gộp mạch đèn vào tủ phân phối và bật tắt bằng aptomat tay.

### Chủ xưởng có tự đấu nối tủ điện chiếu sáng được không?

Không nên. Tủ nhận điện 3 pha 380V, đấu sai pha hoặc thiếu nối đất có thể gây cháy hoặc điện giật. Nhờ thợ điện có chuyên môn đấu nối và nghiệm thu. Chủ xưởng tự kiểm tra lại: vỏ tủ có nối đất, các nhánh dán nhãn rõ, aptomat đúng cỡ bản vẽ. Tham khảo thêm về [thiết kế điện công nghiệp](https://denlednhaxuongcaocap.com/tu-van/thiet-ke-dien-cong-nghiep/).

### Tủ chiếu sáng có cần chống sét lan truyền không?

Có, nên lắp khi xưởng ở vùng nhiều sét hoặc đường dây trên không dài. Driver chỉ chịu xung giới hạn: Meanwell HLG-150H chịu 2 kV giữa hai dây dẫn và 4 kV giữa dây dẫn với đất, còn xung sét lan trên đường dây có thể lớn hơn. Thiết bị chống sét lan truyền đặt ngay sau aptomat tổng, nối đất đạt yêu cầu.

# C. Ghi chú cho người duyệt

**1. Placeholder:** không có `[CẦN BỔ SUNG]` trong bài. Câu 2 mục 4 outline (HLB có đối tác thiết kế tủ điện không) chưa được trả lời: bài viết theo hướng chỉ hướng dẫn chọn, tính, CTA chỉ nhận số liệu xưởng để tính đèn và gợi ý chia nhóm.

**2. Nguồn đã dùng (truy cập 24/12/2026)**
- B6-150 (150W, PF 0,8, 165-240 VAC, IP40): https://denlednhaxuongcaocap.com/den-led-nha-xuong-150w/cao-cap-150w/b6-150/ (đọc 23/12/2026, giá 2.091.000 một mức, bài không nêu giá).
- Ví dụ 12 kW, bảng chọn nhanh, dòng mỗi pha 23,0 - 23,0 - 22,2 A (U pha 220V), dòng nhánh 7 đèn 6,0 A, 20 kW = 133 đèn: tính bằng Python 24/12/2026, công thức I = P / (√3 x U x PF).
- Driver Meanwell HLG-150H: https://www.meanwell.com/Upload/PDF/HLG-150H/HLG-150H-SPEC.PDF (datasheet đọc 24/12/2026): dòng xung bật nguội 65A, 425 µs tại 230 VAC; tối đa 4 driver trên MCB loại B 16A, 7 driver trên loại C 16A; dòng vào 0,75 A tại 230 VAC; dòng rò dưới 0,75 mA tại 277 VAC; chịu xung Line-Earth 4 kV, Line-Line 2 kV. Chỉ là ví dụ về một driver 150W, không khẳng định B6-150 dùng driver này (Knowledge mục 1: hãng nguồn chọn theo dự án).
- Đường cong B, C, D (3-5, 5-10, 10-20 lần dòng định mức): kiến thức chung của ngành, không ghi mã tiêu chuẩn.
- Giá tủ: https://saphaco.com/danh-muc-san-pham/tu-dien/tu-dien-chieu-sang/ (50A LS 5.540.000; 60A "tủ phân phối chiếu sáng ngoài trời 3P LS" 5.720.000; 75A "chiếu sáng ngoài trời 75A PLC Siemens Logo" 12.500.000; 100A "chiếu sáng công cộng 3P DLP3P100N24H" 12.870.000; mẫu ngoài trời hoặc công cộng nên bài ghi rõ và coi là mức trên), https://www.zalaa.vn/tu-dien-chieu-sang-100a-zalaa-1200x600x350mm (100A, 1200x600x350x1,2 mm, kèm giá đỡ, IP54: 7.500.000), đọc 23/12/2026. Bài không nêu tên website bán.
- Phân loại timer, cảm biến, PLC, dimming 0-10V, DALI, sóng hài bậc 3: https://btb-electric.com/vi/tu-dien-chieu-sang-la-gi/ (tóm tắt qua WebFetch 23/12/2026), chỉ lấy ý.
- IEC 61439-1:2020: https://webstore.iec.ch/en/publication/32338 (đã thêm dòng vào `tieu_chuan_da_kiem.csv`, 24/12/2026); không ghi mã TCVN tương ứng vì chưa xác nhận.
- Cấp IP: TCVN 4255:2025 (IEC 60529:2013), `tieu_chuan_da_kiem.csv`; bảng IP theo môi trường theo file 1 mục 5.3, mức IP riêng cho vỏ tủ là khuyến nghị của bài, không phải quy định.
- Chọn mẫu: B6-150 dùng vì B6 chưa có bài blog nào (`loc_san_pham.py`, 24/12/2026).
- Lời khuyên viết từ kinh nghiệm chung, không có nguồn riêng: hệ số dự phòng 1,25, contactor lớn hơn một cấp, chống rò đặt theo nhánh, dây trung tính bằng dây pha, pin giữ giờ của timer, chống rò 30 mA cho người, vị trí đặt tủ.

**4. Link từ bài cũ về bài mới (đề xuất)**
- `thiet-ke-dien-cong-nghiep` (ID 4438), mục 2.1 Cách tính toán thiết kế tủ điện: thêm câu "Với tủ cho hệ thống đèn LED, xem cách tính dòng theo số đèn", anchor "tính tủ điện chiếu sáng nhà xưởng".
- `tinh-toan-chieu-sang-nha-xuong`: cuối bài, câu "Có số đèn rồi thì chọn tủ điều khiển ra sao", anchor "chọn tủ điện chiếu sáng nhà xưởng".
- `cam-bien-cuong-do-anh-sang`: đoạn ứng dụng cảm biến, câu "Cảm biến gắn vào tủ điều khiển thế nào", anchor "tủ điều khiển chiếu sáng nhà xưởng".
- `5-giai-phap-chieu-sang-nha-xuong-tiet-kiem-dien`: ở giải pháp bật tắt theo giờ, anchor "tủ điện chiếu sáng theo ca".

**5. Ảnh**
- tu-dien-chieu-sang-aptomat-contactor-ro-le.jpg = ảnh bài cũ media 2770 (có watermark tên website, tao-anh xử lý khi cắt)
- bo-tri-ro-le-thoi-gian-contactor-cau-dau.jpg = ảnh bài cũ media 2767 (có watermark)
- den-led-nha-xuong-b6-150-150w.jpg = ảnh sản phẩm website B6-150
- so-do-mot-soi-tu-dien-chieu-sang-4-nhanh.jpg = ảnh bài cũ media 2768 (có watermark). Sơ đồ chia 4 nhánh, ví dụ trong bài là 12 nhánh, câu cuối đoạn đầu H2 Chia nhóm mạch nói rõ sơ đồ chỉ minh họa 4 nhánh.
- Heading Bảng chọn nhanh và Giá tủ không đặt ảnh theo outline đã duyệt.

**6. Đề xuất schema:** Article; FAQPage (3 câu hỏi).

**8. Điểm cần người dùng quyết định**
- HLB có đối tác thiết kế hoặc cung cấp tủ điện cho khách không (thông tin nội bộ)? Có thì thêm dịch vụ vào CTA.
- Giới hạn số driver mỗi nhánh (7 driver trên MCB C 16A) lấy từ datasheet Meanwell HLG-150H; nếu đèn B6-150 giao kèm driver hãng khác thì cần datasheet driver đó.

**9. Ý bài cũ (ID 2766) đã bỏ**
1. Giá năm 2020 (18.034.000-30.120.000 đồng và các khoảng khác): lỗi thời, thay bằng giá thị trường hiện nay.
2. IEC 60439-1: đã được thay bằng bộ IEC 61439.
3. IEC 62271, IEC 60265-1, IEC 60255 ở mục tủ công nghiệp 200-2500A: không đúng cho tủ chiếu sáng.
4. Mục 9 "Phát biểu nào sau đây sai về tủ điện chiếu sáng?": câu trắc nghiệm.
5. Mục tủ GPRS 50A, tủ chiếu sáng công cộng: đèn đường, ngoài phạm vi.
6. Mục báo giá tủ điều khiển đèn đường: ngoài phạm vi.
7. Mục "Đèn chiếu sáng trong tủ điện hoạt động như thế nào": đèn trong tủ điện, ngoài ý định chọn tủ.
8. Mục quy trình sản xuất tủ: HLB không sản xuất tủ.
9. Mục tủ ngoài trời 1200x700x500mm: ngoài trời, bỏ.
- Ảnh bỏ (5): media 2769, 2771, 5996, 5994, 5995.

**10. Bảng ý**

| Ý chính | Cụm nhận diện | Heading giữ ý |
|---|---|---|
| Dòng xung của driver khi bật | dòng xung; bật nguội | Aptomat nhảy khi bật đèn: nguyên nhân và cách xử lý |
| Đường cong B, C, D của aptomat | loại C; đường cong | Aptomat nhảy khi bật đèn: nguyên nhân và cách xử lý |
| Dòng rò driver cộng dồn, chống rò theo nhánh | chống rò; dòng rò | Tủ điện chiếu sáng nhà xưởng gồm những thiết bị nào? |
| Công thức dòng 3 pha và hệ số dự phòng | hệ số dự phòng; hệ số công suất | Tính dòng điện tủ từ số đèn LED |
| Cỡ chuẩn aptomat tổng | cỡ chuẩn; dãy chuẩn | Tính dòng điện tủ từ số đèn LED |
| Công tắc Auto - Tay - Off | Auto - Tay - Off | Tủ điện chiếu sáng nhà xưởng gồm những thiết bị nào? |
| Số nhánh theo giới hạn driver, 12 nhánh | 12 nhánh; 4 nhánh mỗi pha | Chia nhóm mạch và cân tải 3 pha cho xưởng |
| Cân pha 27 - 27 - 26 | cân tải; sóng hài | Chia nhóm mạch và cân tải 3 pha cho xưởng |
| Chọn IP vỏ tủ theo môi trường | IP54; IP65 | Vỏ tủ, cấp bảo vệ IP và vị trí đặt tủ trong xưởng |
| Giá tủ theo dòng | triệu đồng; kA | Giá tủ điện chiếu sáng tham khảo theo dòng điện |
| Chống sét lan truyền | chống sét lan truyền | Câu hỏi thường gặp về tủ điện chiếu sáng nhà xưởng |
| Không tự đấu nối tủ 3 pha | thợ điện có chuyên môn; nghiệm thu | Câu hỏi thường gặp về tủ điện chiếu sáng nhà xưởng |
