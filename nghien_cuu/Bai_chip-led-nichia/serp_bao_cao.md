**Bước 1: Nghiên cứu SERP** (16/12/2026; Google Việt Nam qua SerpApi, truy vấn "chip led nichia"; bài mới, chưa có id_bai_cu)

**Lưu ý trước khi duyệt:** (1) `tools/nghien_cuu.py serp ... --luu` báo lỗi đọc JSON của SerpApi (hàm `tai()` xử lý JSON như HTML), nên truy vấn được gọi bằng urllib với cùng tham số (google.com.vn, gl=vn, hl=vi, num=10) rồi dùng đúng hàm của công cụ để in và lưu; kết quả giống. (2) **Không tìm thấy bài cũ** ở `/tu-van/chip-led-nichia/`: URL trả 301 về trang chủ, REST `posts?slug=`, `?search=nichia`, `wp/v2/search`, ô tìm kiếm `?s=nichia` và hai sitemap bài viết đều không có bài nào nhắc Nichia. Bài cùng tên slug tồn tại ở website HALEDCO (`/tu-van/chip-led-nichia.html`, 29/06/2026), có thể đó là link người dùng muốn nói; đã đọc để xếp Giữ/Bỏ ở dưới. Bài này viết mới, đăng không dùng `--update`. (3) HLB không bán chip rời; chủ đề chip phải gắn với đèn nhà xưởng.

## 1. Search intent

Hai nhóm. Một nửa là mua hàng: đèn đường hoặc đèn pha "chip Nichia" (Shopee, dtdcorp, cdevina), chip Nichia 12-26W bán lẻ (thietbidiendgp.vn, giá 468.000 đồng). Nửa còn lại là tìm hiểu: Nichia là hãng nào, có dòng chip nào, đối tác chính thức tại Việt Nam (Potech), trang hãng Nichia. "Mọi người cũng hỏi" chỉ có câu chung về chip LED ("Chip LED nào tốt nhất hiện nay?", "1 chip LED bao nhiêu W?", "Giá chip LED 50w là bao nhiêu?", "Có những loại chip LED nào?"), không có câu riêng cho Nichia.

## 2. Định dạng nội dung

SerpApi trả 7 kết quả organic: 3 trang sản phẩm hoặc bán hàng (Shopee, thietbidiendgp.vn, dtdcorp.vn), 1 trang bài blog chuyên đề (haledco.com), 1 trang giới thiệu đối tác (potech.com.vn), 1 trang hãng (led-ld.nichia.co.jp), 1 trang sản phẩm đèn đường (cdevina.vn, 0 từ khi lưu, trang không đọc được bằng script). Chỉ có 1 bài blog đúng nghĩa trong top: cạnh tranh thấp, còn chỗ cho bài kiến thức gắn với đèn nhà xưởng. `python tools/danh_muc.py tim "chip led nichia"` KHÔNG KHỚP (và "chip led"), website không có danh mục theo hãng chip, nên không chuyển sang Agent Danh mục. Ý mua chip rời và đèn đường không phải việc của HLB. Kết luận: viết blog dạng kiến thức, kèm hướng dẫn chọn đèn.

## 3. Gộp hay tách

Giữ trong bài (cùng intent hiểu về chip Nichia, ý tưởng từ từ khóa gợi ý, chưa có số liệu lượt tìm): "chip led nichia có tốt không", "chip led nichia của nước nào", "chip led nichia 757", "đèn led chip nichia", "đèn led nhà xưởng chip nichia". Tách bài riêng hoặc bỏ: "chip led nichia giá", "chip led nichia 12-26w" (mua chip lẻ, HLB không bán), "đèn đường chip nichia" (ngoài phạm vi nhà xưởng), chip Nichia UV (ngoài phạm vi).

## 4. Kiểm tra trùng chủ đề trên website

Không trùng. Ô tìm kiếm `?s=nichia&post_type=post` và REST search `nichia` không ra bài nào; sitemap 2 phần không có slug chứa "nichia". Bài cùng nhóm chip đã có, dùng làm link nội bộ: 1900 chip-led-la-gi, 7102 cau-tao-cua-chip-led, 1840 chip-led-samsung, 1785 7-chip-led-cree, 1999 danh-gia-chip-led-bridgelux, 1951 chip-led-epistar-chinh-hang (đang viết lại cùng lượt), 2015 philips, 2076 osram, 2063 luxeon. Bảng so sánh hãng ở bài này giữ ngắn (Cree, Bridgelux, Samsung, Epistar), trỏ sang bài từng hãng, không chép. Trang sản phẩm: 85/113 model của dòng B-series, BUFO, B8 DX ghi "khách có thể yêu cầu loại chip" và liệt kê Nichia trong các hãng chip (quét 16/12/2026); 28 model Philips, Rạng Đông, Điện Quang không có. Chưa rõ HLB có nhận đơn chỉ định Nichia hay không, đưa vào mục 6.

## 5. Kiểm tra phạm vi

Chip LED là linh kiện, không hẳn "đèn nhà xưởng" nhưng website đã có nhiều bài chip và Knowledge mục 4 cho phép kiến thức LED cơ bản gắn nhà xưởng. Giữ góc "chip Nichia trong đèn highbay, cách chọn và cách kiểm khi mua đèn". Bỏ chip UV, màu, ô tô, đèn đường, đèn âm trần. Không lệch phạm vi.

## 6. Bảng ý (không có bài cũ; đã đọc bài cùng chủ đề trên website HALEDCO làm tham chiếu, chỉ rút ý, không chép)

| Nhóm | Ý |
|---|---|
| Giữ (kiểm lại nguồn hãng) | Dòng 757 (3030, mid-power) dùng cho đèn nhà xưởng; dòng công suất cao kích thước 3,5 x 3,5 mm; Optisolis cho Ra cao; chip đạt RoHS, tuổi thọ phụ thuộc nhiệt độ; nhiều CCT 2500-6500K |
| Bỏ vì sai hoặc chưa kiểm chứng | "Nichia không phân phối cho bất kỳ đại lý hoặc công ty nào ở Việt Nam" (Potech công bố hợp tác 2014; trang hãng có mục "Where to buy"); số liệu 60.000 giờ, 172 lm/W, 134 lm/W ghi chung không rõ điều kiện đo; "Nichia đứng đầu thế giới", "hoàn hảo", "Ánh sáng an toàn"; đánh giá "chip dòng mới, khó tiếp cận khách hàng"; tuổi thọ thấp hơn Bridgelux (không nguồn) |
| Bỏ vì ngoài phạm vi | Chip UV, dòng 4 x 3,6 mm cho đèn pha 10-30W, đèn rọi sân vườn, đèn ô tô, mục báo giá hướng khách tới Nichia Thái Lan |

Văn bản bài top đã lưu ở `nghien_cuu/Bai_chip-led-nichia/serp/` (potech.com.vn 541 từ, haledco.com 2.460 từ, led-ld.nichia.co.jp 653 từ; cdevina.vn 0 từ, không dùng). Kết quả SERP thô: 7 organic, 4 câu "Mọi người cũng hỏi", không có "Tìm kiếm liên quan".
