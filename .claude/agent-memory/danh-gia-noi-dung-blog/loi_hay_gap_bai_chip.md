---
name: loi-hay-gap-bai-chip
description: Lỗi hay sót ở bài kiến thức chip LED (Epistar 17/12/2026) khi chấm: MF lắp ráp, tên hãng chip cũ, số liệu thị trường cũ
metadata:
  type: feedback
---

Bài chip LED Epistar (vòng 1, 17/12/2026): ví dụ gọi "xưởng lắp ráp" là sạch để dùng MF 0,8 (Knowledge 8.2 xếp lắp ráp 0,7); "Philips Lumileds" là tên cũ (Wikipedia: Apollo 80,1%, Philips 19,9%); "lớn nhất Đài Loan" chỉ có nguồn 2009; bảng so sánh hãng chip mỏng (cột giá giống nhau).
Bài Nichia (vòng 1, 17/12/2026): "dòng BUFO đạt IP54" sai vì BUFO1-240 IP40; "các model đều công bố 130 lm/W" nhưng trang B1-100 không ghi lm/W; trang led-ld.nichia.co.jp WebFetch đọc được đủ mã. Lệnh `phieu_duyet.py ghi --van-de` cần tên tiêu chí (du_lieu), không nhận mã D1.
Bài Cree (vòng 1, 17/12/2026): bảng so sánh ghi Lumileds "Mỹ (San Jose)" (Wikipedia: trụ sở Schiphol), Bridgelux "Livermore" (bridgelux.com/contact: Fremont); số mắt chip ở dòng bin gọi là "tối thiểu". Datasheet Cree PDF: WebFetch không đọc nhưng lưu file vào tool-results, đọc bằng pypdf; cree-led.com/products/leds/... đọc được bảng.
**Why:** agent viết bám nguồn Wikipedia nhưng không đọc năm của nguồn; chọn loại xưởng theo cảm giác, không theo bảng MF.
**How to apply:** bài chip/kiến thức: WebFetch Wikipedia Epistar, Lumileds đọc được; trang LED Samsung (led.samsung.com) chuyển hướng về semiconductor.samsung.com, dễ 404. Luôn đối chiếu loại xưởng trong ví dụ với bảng MF 8.2.
Nichia vòng 2 (17/12): sửa lỗi "câu báo nguồn" thì agent xóa luôn link ngoài outline đã chốt; rút gọn FAQ bảo hành làm mất "cần giấy tờ bảo hành"; xóa câu dẫn rỗng làm H2 mất câu kết và từ khóa phụ. Độ cao treo model: API wc/store description có "Treo đèn ... độ cao". Gói chip Samsung: tra DigiKey result?keywords= (WebFetch đọc được).
Bài Philips (vòng 1, 22/12/2026): câu "hàng OEM Philips không phải bản của hãng" trái file 1 mục 4.1 (OEM vẫn bán) và trái chính "catalogue OEM Signify"; mã L130 chỉ là dòng 3030, không phải mọi chip Lumileds. lumileds.com trang luxeon-3030-he-plus WebFetch đọc được bảng mã (dùng offset 60000 cho HE Plus).
Bài Osram (vòng 1, 22/12/2026): datasheet tải được bằng curl -A Mozilla: link PDF lấy từ HTML trang ams-osram.com/products/leds/white-leds/osram-<dòng>-gw-<mã>-pm (tra slug trong ams-osram.com/sitemap.xml), đọc bằng pypdf (Python Windows không hiểu /tmp, dùng đường dẫn tương đối). Lỗi: mục "Chọn A khi" gán cho Osram ưu điểm hãng nào cũng có (bin theo mã), Epistar "ngân sách" không nguồn; placeholder "dòng nào có chip X" đã có trên trang BUFO1-100, B5-100 (mục Xuất xứ chip LED).
Bài Luxeon (vòng 1, 22/12/2026): datasheet Lumileds tải được bằng curl `https://lumileds.com/DS174-LUXEON-5050-Datasheet` (DS288-LUXEON-HL2X-, DS550-LUXEON-HL4X-, DS267-LUXEON-3030-HE-HE-PLUS-Product-Datasheet, phải đủ đuôi "Datasheet", thiếu thì 404) rồi pypdf; vòng 2: rút FAQ bảo hành cho vừa độ dài làm mất "chưa qua sử dụng, còn mới" (lặp lỗi Nichia); lỗi: số một bản (B1, đuôi A) ghi cho cả dòng; lý do "cần nhiều mắt" trái chính bảng số mắt. Wikipedia Lumileds không nói ai sở hữu sau Chapter 11 (2022): đừng gợi ý "Apollo nắm đa số" là hiện tại.
Vòng 2 (17/12): khi sửa "bảng so sánh mỏng", agent thêm cột điểm mạnh từng hãng nhưng không ghi nguồn vào phần C; soi riêng cột mới và mô tả IP (IP4X là vật rắn trên 1 mm, không phải "vật rắn lớn").
