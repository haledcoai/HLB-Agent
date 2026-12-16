**Bước 1: Nghiên cứu SERP** (16/12/2026, làm lại lần 2; Google Việt Nam qua SerpApi, truy vấn "chip led nichia", lệnh `serp --luu` chạy thẳng, không lỗi; bài mới, chưa có id_bai_cu)

**Lưu ý trước khi duyệt:** (1) **Không tìm thấy bài cũ.** Link ghi chú `/tu-van/chip-led-nichia/` trả 301 về trang chủ. Đã thử: REST có đăng nhập (user id 5) với `status=publish, draft, pending, private, future, trash` (22 bản nháp, không bản nào có "chip" Nichia; chỉ có "chip-led-samsung-va-4-bi-an"), `?slug=chip-led-nichia`, `?search=nichia` cho posts và pages, 2 sitemap bài viết và sitemap trang, trang chủ, `/tag/chip-led-nichia/` và `/chip-led-nichia/` (404), Wayback Machine (không có bản lưu). Trong 17 bài có chữ "chip" ở tiêu đề (1900, 7102, 1840, 1785, 1999, 1951, 2015, 2076, 2063...) không bài nào chuyên về Nichia. Bài cùng tên tồn tại ở website HALEDCO (`/tu-van/chip-led-nichia.html`, 29/06/2026), đã đọc để xếp Giữ/Bỏ. Bài này viết mới, đăng không dùng `--update`. (2) HLB không bán chip rời; chủ đề chip phải gắn với đèn nhà xưởng.

## 1. Search intent

Hai nhóm. Một nửa là mua hàng: đèn đường hoặc đèn pha "chip Nichia" (Shopee, cdevina), đèn âm trần (dtdcorp), chip Nichia 12-26W bán lẻ (thietbidiendgp.vn, 468.000 đồng). Nửa còn lại là tìm hiểu: Nichia là hãng nào, có dòng chip nào, đối tác tại Việt Nam (Potech, hợp tác ký 19/12/2014), trang hãng Nichia. "Mọi người cũng hỏi" chỉ có câu chung về chip LED ("Chip LED nào tốt nhất hiện nay?", "1 chip LED bao nhiêu W?", "Giá chip LED 50w là bao nhiêu?", "Có những loại chip LED nào?"), không có câu riêng cho Nichia.

## 2. Định dạng nội dung

SerpApi trả 7 kết quả organic: 3 trang sản phẩm hoặc bán hàng (Shopee, thietbidiendgp.vn, dtdcorp.vn), 1 bài blog chuyên đề (haledco.com), 1 trang giới thiệu đối tác (potech.com.vn), 1 trang hãng (led-ld.nichia.co.jp), 1 trang đèn đường (cdevina.vn). Chỉ 1/7 là bài blog: cạnh tranh thấp, còn chỗ cho bài kiến thức gắn với đèn nhà xưởng. `python tools/danh_muc.py tim "chip led nichia"` không khớp danh mục nào, website không có danh mục theo hãng chip, nên không chuyển sang Agent Danh mục. Ý mua chip rời và đèn đường không phải việc của HLB. Kết luận: viết blog dạng kiến thức kèm hướng dẫn chọn đèn.

## 3. Gộp hay tách

Giữ trong bài (cùng intent hiểu về chip Nichia, từ khóa tự đề xuất, chưa có số lượt tìm): "chip led nichia có tốt không", "chip led nichia của nước nào", "chip led nichia 757", "đèn led chip nichia", "đèn led nhà xưởng chip nichia". Tách bài riêng hoặc bỏ: "chip led nichia giá", "chip led nichia 12-26w" (mua chip lẻ, HLB không bán), "đèn đường chip nichia" (ngoài phạm vi nhà xưởng), chip Nichia UV (ngoài phạm vi).

## 4. Kiểm tra trùng chủ đề trên website

Không trùng (xem lưu ý 1). Bài cùng nhóm chip đã có, dùng làm link nội bộ: 1900 chip-led-la-gi, 7102 cau-tao-cua-chip-led, 1840 chip-led-samsung, 1785 7-chip-led-cree, 1999 danh-gia-chip-led-bridgelux, 1951 chip-led-epistar-chinh-hang, 2015 philips, 2076 osram, 2063 luxeon, 8514 cach-chon-den-led-nha-xuong. Bảng so sánh hãng trong bài giữ ngắn (Cree, Bridgelux, Samsung, Epistar), trỏ sang bài từng hãng. Trang sản phẩm: 85/113 model của B-series, BUFO, B8 DX có mục "Xuất xứ chip led" liệt kê Nichia trong các hãng chip (quét 16/12/2026); 28 model Philips, Rạng Đông, Điện Quang không có. Chưa rõ HLB có nhận đơn chỉ định Nichia hay không, đưa vào mục 6 của outline.

## 5. Kiểm tra phạm vi

Chip LED là linh kiện, không hẳn "đèn nhà xưởng", nhưng website đã có nhiều bài chip và Knowledge mục 4 cho phép kiến thức LED cơ bản gắn nhà xưởng. Giữ góc "chip Nichia trong đèn highbay, cách chọn và cách kiểm khi mua đèn". Bỏ chip UV, màu, ô tô, đèn đường, đèn âm trần. Không lệch phạm vi.

## 6. Bảng ý (không có bài cũ; bài cùng tên của HALEDCO chỉ để tham chiếu, rút ý, không chép)

| Nhóm | Ý |
|---|---|
| Giữ (đã kiểm lại ở trang Nichia 16/12/2026) | Dòng 757 (3030, công suất vừa) dùng cho đèn nhà xưởng; dòng công suất lớn 3535; Optisolis cho Ra cao; dải CCT rộng; nơi dùng highbay, đèn pha |
| Sửa số theo trang hãng | "757H >172 lm/W, Ra 80-90, 2500-6500K" của bài HALEDCO: trang Nichia ghi từng mã 122-240 lm/W (NF2W757H-V3F1 230, NFSW757H-V2H6 202, Optisolis NF2W757G-F1 122), CCT 2700-7800K; thông số viết theo từng mã, không gộp cả dòng |
| Bỏ vì sai hoặc chưa kiểm chứng | "Nichia không phân phối cho bất kỳ đại lý hoặc công ty nào ở Việt Nam" (Potech hợp tác 2014, trang hãng có mục "Where to buy"); "tuổi thọ 60.000 giờ" ghi chung không rõ điều kiện; "Nichia đứng đầu thế giới", "hoàn hảo", "Ánh sáng an toàn"; "chip dòng mới, khó tiếp cận khách hàng"; tuổi thọ thấp hơn Bridgelux (không nguồn); "dẫn đầu theo LEDinside 2018" của Potech (nguồn quảng bá, không kiểm được) |
| Bỏ vì ngoài phạm vi | Chip UV, dòng 4 x 3,6 mm cho đèn pha 10-30W, đèn rọi sân vườn, đèn ô tô, mục báo giá hướng khách tới Nichia Thái Lan |

Văn bản bài top đã lưu ở `nghien_cuu/Bai_chip-led-nichia/serp/` (potech.com.vn 541 từ, haledco.com 2.460 từ, led-ld.nichia.co.jp 653 từ, cdevina.vn 832 từ nhưng là trang đèn đường, không dùng). Kết quả SERP thô: 7 organic, 4 câu "Mọi người cũng hỏi", không có "Tìm kiếm liên quan".
