**Bước 1: Nghiên cứu SERP** (24/12/2026; Google Việt Nam qua SerpApi, truy vấn "đèn chống cháy nổ tại đà nẵng"; viết lại bài cũ ID 4157, đăng bằng `--update 4157`, giữ URL)

**Lưu ý trước khi duyệt:** (1) Trang cũ 4157 trùng từ khóa này, là bài "Top 3 nơi bán" Haledco, Rạng Đông, Philips; ý định bài (gợi ý nơi mua tại Đà Nẵng) đúng với SERP nên giữ, nhưng nội dung cũ có nhiều câu không kiểm chứng. (2) HLB không đăng bán đèn chống cháy nổ và không có điểm bán ở Đà Nẵng (giao từ kho Hà Nội), nên bài không nêu địa chỉ cửa hàng không có nguồn; giúp người mua chọn kênh mua và nhà bán. (3) Đề xuất viết lại thành bài hướng dẫn chọn nơi mua cho xưởng ở Đà Nẵng: 3 kênh mua, tiêu chí chọn nhà bán, câu hỏi, so báo giá, lỗi hay gặp.

## 1. Search intent

Tìm nơi mua đèn chống nổ ở Đà Nẵng (cửa hàng, đại lý, báo giá giao tận nơi). Phần nhỏ là xưởng muốn biết loại nào hợp. Ý "mua gần" mạnh hơn ý "tìm hiểu".

## 2. Định dạng nội dung

Top 9 Google Việt Nam: 0 bài blog riêng cho Đà Nẵng; phần lớn là danh mục hoặc trang sản phẩm của đại lý (ledxanh.vn, hoangphatlighting.vn, anlacphat.com, paragonmall.vn, rangdongstore.vn, hasoco.vn), 1 bài kiến thức chung (dailydenled.vn), 1 bài đăng nhóm Facebook, 1 gian hàng Shopee. Chỉ 1/9 trang nhắc Đà Nẵng (cửa hàng Paragon, hai địa chỉ ghi không khớp); các trang còn lại là hàng toàn quốc. `danh_muc.py tim` trả KHÔNG KHỚP (24/12/2026) và HLB không đăng bán đèn chống cháy nổ, nên không chuyển danh mục. Làm blog được: bài kinh nghiệm chọn nơi mua, không phải trang bán hàng nên không cạnh tranh trực tiếp với các trang đại lý; giá trị bài là giúp người mua ở Đà Nẵng chọn kênh và nhà bán.

## 3. Gộp hay tách

Giữ trong bài: "đèn chống nổ đà nẵng", "mua đèn chống cháy nổ đà nẵng", "đèn led chống cháy nổ" (cùng ý định tìm mua). Tách bài riêng: "đèn chống cháy nổ 1m2", "đèn chống cháy nổ philips", "đèn chống cháy nổ rạng đông" (đã có bài 1m2, 3865; bài hãng Rạng Đông chưa có). Bỏ: "đèn chống nổ paragon" (hãng đối thủ, hướng sản phẩm).

## 4. Kiểm tra trùng chủ đề trên website

**TRÙNG: bài 4157** https://denlednhaxuongcaocap.com/tu-van/den-chong-chay-no-tai-da-nang/ đúng từ khóa này. Đề xuất: **viết lại, giữ URL**. Lý do: (a) nội dung cũ là giới thiệu ba hãng bán tại Đà Nẵng, không có thông tin chọn đèn; (b) câu đã bị cấm hoặc không kiểm chứng: "IECEx, ATEX", "130 lm/W", "chip Nichia, Cree, Bridgelux", "tư vấn 24/7", "hỗ trợ phí vận chuyển nội thành Hà Nội và TP.HCM", "bảo hành 2 năm của Philips"; (c) HLB không bán đèn chống cháy nổ.
Bài HLB cùng cụm (10 bài: 1m2, 0.6m, 20W đến 250W, highbay, Philips, đèn khẩn cấp, đèn sạc) chia theo công suất, kích thước, hãng; chưa bài nào trả lời xưởng ở một địa phương nên chọn và kiểm gì. Giữ góc địa phương, không lặp thông số model.

## 5. Kiểm tra phạm vi

Thuộc phạm vi (đèn cho kho, xưởng, nhà máy có khí, hơi, bụi cháy). Cần tránh đèn chống nổ cho tàu biển, giàn khoan (ngoài nhà xưởng).

**Ý bài cũ 4157 (viết lại):** Giữ 2 ý: danh mục công suất tham khảo (bỏ số cụ thể vì không nguồn), giao hàng toàn quốc (lấy từ Knowledge 1.1). Bỏ 12 ý: 8 sai hoặc không kiểm chứng (chuẩn IECEx/ATEX không nêu hồ sơ, 130 lm/W, chip Nichia/Cree/Bridgelux, tư vấn 24/7, hỗ trợ phí vận chuyển, bảo hành Philips 2 năm, "sản xuất 70% trong nước", tiết kiệm 50%), 4 ngoài phạm vi (bóng huỳnh quang 1m2 giá rẻ, đại lý Rạng Đông chung chung, chụp đèn, giới thiệu hãng). Chi tiết ở `ghi_chu_viet.md`.
