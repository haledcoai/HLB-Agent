**Bước 1: Nghiên cứu SERP** (21/12/2026; từ khóa chính "chip led osram"; viết lại bài cũ ID 2076, đăng bằng `--update 2076`; Google Việt Nam qua SerpApi, 1 truy vấn, trang 1 có 9 kết quả organic)

**Lưu ý trước khi duyệt:** (1) `serp --luu` chạy không lỗi; lần làm lại này lưu được 5 bài: tlclighting.com.vn (1.087 từ), haledco.com (1.768), thietbidien286.com (1.468), miuled.com (1.396, trang spotlight), hoangphuong.com.vn (887). huepress.vn chỉ có 7 từ (trang tag sản phẩm công tắc, không liên quan), không lưu. (2) Mở được trang sản phẩm ams-osram.com qua WebFetch (21/12/2026): OSCONIQ P 3030 GW QSSPA1.PM: 153 lm, 1,0 W, 350 mA, CRI 70, 3,0 x 3,0 x 0,75 mm, 120 độ, -40 đến 125 độ C, không ghi lm/W (tính 153 lm/W) và trang không ghi LM-80; OSCONIQ E 3030 GW QSLPS1.EM: 148 lm điển hình, 0,93 W, 150 mA, CRI 80, 3,0 x 3,0 x 0,6 mm, -40 đến 100 độ C (tính khoảng 159 lm/W, không ghi LM-80 trên trang). DURIS S 5 GW PSLR31.PM: datasheet ghi 154 lm/W tại 4000 K, có kết quả LM-80 (tìm kiếm). Khi viết bài vẫn phải đọc datasheet PDF cho điện áp, dòng tối đa, LM-80; số nào không đọc được thì bỏ. (3) Bài cũ ID 2076 đọc đủ qua API (ngày sửa 16/12/2026). (4) Nguồn sở hữu (ots.at, 09/07/2020): ams hoàn tất mua Osram, nắm 69% cổ phần; ký hợp đồng kiểm soát 22/09/2020; mua nốt 29% còn lại ngày 03/03/2021; trụ sở ams tại Premstätten (Áo).

## 1. Search intent

Người tìm chủ yếu muốn biết chip LED Osram là gì, của nước nào, tốt ở đâu, có những dòng nào (3030, 0805, 0603), và một phần muốn mua chip hoặc đèn dùng chip Osram. Ý tìm hiểu và đánh giá mạnh hơn ý mua hàng ở các bài thông tin. Người làm đèn công nghiệp (nhà thầu, đại lý, xưởng lắp ráp) cần biết dòng nào hợp đèn công suất lớn, kiểm chip thật ra sao; các bài top không trả lời ý này.

## 2. Định dạng nội dung

Trong 9 kết quả: 3 bài blog (tlclighting.com.vn, haledco.com, thietbidien286.com), 4 trang sản phẩm hoặc danh mục (bài Facebook Auto365, Elmall, Shopee đèn búp, miuled spotlight), 2 trang chưa rõ (hoangphuong.com.vn nhiều khả năng là blog, huepress.vn là trang tag sản phẩm của cửa hàng công tắc, không liên quan). Hướng hợp lý: bài blog kiến thức kết hợp hướng dẫn chọn, giới hạn trong đèn nhà xưởng. Chip Osram cho đèn búp, spotlight, ô tô nằm ngoài phạm vi. `danh_muc.py tim "chip led osram"` không có danh mục khớp nên không chuyển sang Agent Danh mục.

Các bài blog đã đọc nguyên văn (thêm thietbidien286.com và hoangphuong.com.vn: cùng kiểu, ghi hiệu suất 110-180 lm/W, tuổi thọ 40.000-100.000 giờ không kèm mã chip, so sánh hãng không nguồn, ứng dụng ô tô và dân dụng; không có bảng chip theo mã, không có hướng dẫn kiểm chip thật):
- tlclighting.com.vn (1.087 từ): chép gần như nguyên bài cũ của website: "hàng đầu thế giới", Brilliant Mix "độc quyền", 157-185 lm/W, tuổi thọ 100.000 giờ; không có bảng model, không nói cách kiểm chip thật.
- haledco.com (1.768 từ): giới thiệu chung, ứng dụng ô tô, chiếu sáng; không có bảng model theo nhà xưởng.
Các bài này dùng chung nguồn số liệu với bài cũ của chúng ta (157-185 lm/W, 100.000 giờ), không có nguồn datasheet.

## 3. Gộp hay tách

Gộp: "chip led osram là gì", "chip LED Osram của nước nào", "chip osram 3030", "đèn led nhà xưởng chip osram". Tách: đèn búp, spotlight, đèn ô tô chip Osram (đã bị 3 trang sản phẩm chiếm SERP, ngoài phạm vi); đèn Osram, Osram Việt Nam (là tìm đèn thương hiệu Osram, intent khác, không viết trong bài này).

## 4. Kiểm tra trùng chủ đề trên website

Bài cũ cùng từ khóa: ID 2076, https://denlednhaxuongcaocap.com/tu-van/chip-led-osram-chinh-hang/ (tiêu đề "Tại sao chip LED Osram được đánh giá là thương hiệu hàng đầu thế giới?", /tu-van/, sửa lần cuối 16/12/2026). Hướng chọn: cập nhật bài cũ (`--update 2076`), đổi từ bài giới thiệu hãng chung sang bài về đèn nhà xưởng. Không có trang danh mục hoặc sản phẩm trùng từ khóa. Bài chip khác trên website (bridgelux, cree, epistar, luxeon, nichia, philips, samsung) cùng cụm; bài mới chỉ dẫn link, không chép.

## 5. Kiểm tra phạm vi

Chip Osram dùng cho đèn nhà xưởng thuộc phạm vi. Phần chip ô tô, hồng ngoại, laser, màn hình quảng cáo ngoài phạm vi, chỉ nhắc một câu để người đọc không nhầm. HLB phân phối đèn nhiều thương hiệu và trang BUFO4-50 có Osram trong danh sách hãng chip khách có thể yêu cầu; HLB không bán chip rời.

## Bảng Giữ / Bỏ so với bài cũ ID 2076

| Nhóm | Ý trong bài cũ | Xử lý |
|---|---|---|
| Giữ | Osram là hãng Đức, có nhà máy chip tại Kulim (Malaysia), khánh thành 23/11/2017 | Giữ, viết lại ngắn ở H2 1, kiểm lại tình trạng nhà máy hiện nay |
| Giữ | Chip công suất thấp dùng đèn trang trí, công suất cao (trên 4W) dùng đèn nhà xưởng, đèn pha | Giữ ý, đưa vào H2 2 kèm bảng dòng chip |
| Giữ | Dòng 3030 (3 x 3 mm) dùng nhiều cho đèn công nghiệp | Giữ, thay bằng thông số datasheet OSCONIQ, DURIS, OSLON |
| Giữ | So sánh với Cree, Bridgelux, Samsung, Nichia, Epistar, Philips: mỗi hãng có công nghệ riêng | Giữ ý, làm lại thành H2 3 theo kiểu "chọn A khi, chọn B khi" |
| Giữ | Chip chỉ đạt hiệu quả khi đèn có tản nhiệt, nguồn tốt | Giữ, đưa vào H2 4 kèm ví dụ tính |
| Bỏ (sai hoặc lỗi thời) | "AMS của Apple mua lại" (ams là công ty Áo, không phải Apple) | Sửa: ams AG mua Osram, đóng giao dịch tháng 7/2020, tên ams OSRAM |
| Bỏ (sai hoặc lỗi thời) | "Osram nổi tiếng với chất bán dẫn Opto, đứng thứ 2 thế giới" | Bỏ "thứ 2 thế giới" (không có nguồn) |
| Bỏ (sai hoặc lỗi thời) | Hiệu suất chip 157-185 lm/W; tuổi thọ 100.000 giờ; "tiết kiệm điện 70%"; "Ra trên 85" cho cả hãng | Bỏ, thay bằng số theo từng mã chip trong datasheet; số nào không đọc được thì bỏ |
| Bỏ (sai hoặc lỗi thời) | Brilliant Mix "độc quyền", "ánh sáng an toàn cho mắt hoàn toàn" | Bỏ (câu quảng cáo chưa kiểm chứng, Knowledge mục 5) |
| Bỏ (sai hoặc lỗi thời) | So sánh chip dây dán Osram với Philips: "Philips dùng LumiLEDs, Osram dùng bán dẫn Opto", hình dạng chip, quang thông 60 và 300 lm | Bỏ (so sánh không có nguồn, hai hãng không còn như mô tả) |
| Bỏ (sai hoặc lỗi thời) | "Chip Osram có IP thấp nhất IP40, đạt RoHS, CE, tuổi thọ trên 50.000 giờ" | Bỏ: chip không có cấp IP, IP thuộc thân đèn |
| Bỏ (sai hoặc lỗi thời) | Giá chip 150.000-230.000 đồng và 30.000-45.000 đồng; "chỉ bán theo combo" | Bỏ (không có nguồn, giá chip rời không đưa vào bài) |
| Bỏ (sai hoặc lỗi thời) | "Tại Đèn LED Nhà Xưởng Cao Cấp đều sử dụng chip Osram", "giá hợp túi tiền", "chất lượng vượt trội" | Bỏ (HLB phân phối, chip tùy dòng và yêu cầu dự án; tính từ quảng cáo) |
| Bỏ (sai hoặc lỗi thời) | Thông số 0805, 0603, Flip chip (hiệu suất 7-14 lm/W, 1500 độ, "InGaAlP") | Bỏ (chip tín hiệu, không phải chip đèn nhà xưởng) |
| Bỏ (ngoài phạm vi) | Mục 2.2 chip ô tô; 2.3 LED hồng ngoại, laser, cảm biến, "vũ khí hiện đại" | Chỉ giữ một câu phân biệt trong H2 2 |
| Bỏ (ngoài phạm vi) | Lịch sử thành lập 1919, ba công ty hợp nhất, chi phí nhà máy Kulim 360 triệu Euro | Bỏ (không giúp chọn đèn; chỉ giữ năm Kulim nếu còn đúng) |
| Bỏ (ngoài phạm vi) | Mục 4.1 liệt kê hãng chip kèm hình; mục 3.4 "tiết kiệm chi phí" chung chung | Gộp vào H2 3 và H2 4, không để heading riêng |

## Mọi người cũng hỏi và tìm kiếm liên quan

Mọi người cũng hỏi: chip LED Osram của nước nào; chip LED nào tốt nhất hiện nay; 1 chip LED bao nhiêu W; chip 5050 và 5730 khác gì. Tìm kiếm liên quan: OSRAM LED, Đèn Osram, Osram Việt Nam, OSRAM Lighting.
