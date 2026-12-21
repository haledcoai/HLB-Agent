**Bước 1: Nghiên cứu SERP** (21/12/2026; từ khóa chính "nguồn meanwell"; viết lại bài cũ ID 6049; Google Việt Nam qua SerpApi, trang 1 có 8 kết quả organic)

## 1. Search intent

Người tìm chủ yếu muốn mua hoặc tra giá nguồn Meanwell theo điện áp và công suất (5V, 12V, 24V, 48V). Một phần nhỏ hỏi kiến thức: Mean Well là gì, của nước nào, có chính hãng không (mục "Mọi người cũng hỏi").

## 2. Định dạng nội dung

8/8 kết quả đầu là trang bán hàng, danh mục hoặc trang đại lý (codienhaiau, potech, tudonghoatoancau, dailymeanwell, QALED, Gia Lực, Shopee); không có bài blog nào. Đây là từ khóa thương mại: blog khó vào top trang 1 bằng chính từ khóa này. Đề xuất vẫn viết blog vì HLB không có danh mục nguồn Meanwell để chuyển sang (`danh_muc.py tim` không khớp), và có chỗ trống: các trang top không nói nguồn nào hợp đèn nhà xưởng, không hướng dẫn kiểm hàng thật, không trả lời "của nước nào".

## 3. Gộp hay tách

Gộp: "nguồn meanwell chính hãng", "nguồn meanwell của nước nào", "mean well là gì", "nguồn meanwell 24v", "nguồn meanwell 48v" (cùng nhóm kiến thức và chọn nguồn cho đèn). Tách: "nguồn meanwell 12V 30A", "12V 5A", "24V 5A", "24V 10A" (tìm mua theo model, bài cũ đã có), "đại lý Meanwell" và "Meanwell Hà Nội" (đã có bài riêng). Bỏ: "nguồn meanwell 5V" (không dùng cho đèn nhà xưởng).

## 4. Kiểm tra trùng chủ đề trên website

Bài cũ ID 6049, https://denlednhaxuongcaocap.com/tu-van/bao-gia-bo-nguon-meanwell/ (link bạn đưa nguon-meanwell-chinh-hang là slug cũ, tự chuyển hướng về bài này). Cùng cụm còn 3 bài Meanwell: dai-ly-nguon-meanwell (5285), nguon-meanwell-24v-350w (5802), nguon-meanwell-ha-noi (5250), cộng 3 bài nguồn LED 12V. Hướng chọn: cập nhật bài ID 6049, đổi từ bảng báo giá 12 mức điện áp sang bài chọn nguồn cho đèn nhà xưởng và nhận biết hàng thật, để không tranh từ khóa với các bài trên.

## 5. Kiểm tra phạm vi

Nguồn tổ ong, nguồn DIN, adapter nằm ngoài chiếu sáng nhà xưởng. Phần nguồn LED (driver) trong đèn nhà xưởng thuộc phạm vi; bài mới giới hạn ở đó. Trang BUFO4-50 của HLB cho khách chọn nguồn hãng Meanwell hoặc Done.

## Bảng Giữ / Bỏ so với bài cũ ID 6049

| Nhóm | Ý trong bài cũ | Xử lý |
|---|---|---|
| Giữ | Meanwell là thương hiệu nguồn quen thuộc trong đèn LED | Giữ, viết lại có số liệu ở H2 1 |
| Giữ | Các dòng LRS, HLG, ELG, HEP, LPV, nguồn tổ ong | Giữ tên dòng, phân loại lại theo dùng cho đèn nhà xưởng hay không (H2 2) |
| Giữ | Nguồn 24V 350W (LRS-350-24) bán chạy cho đèn LED | Giữ làm ví dụ chọn công suất ở H2 3, kiểm lại giá |
| Giữ | Ưu điểm: thương hiệu lâu năm, nhiều công suất và điện áp | Giữ, kèm điều kiện cụ thể |
| Giữ | Nhược điểm: hàng giả nhiều, giá cao hơn nguồn thường | Giữ, mở rộng thành H2 5 (cách nhận biết) |
| Giữ | Đèn nhà xưởng của HLB dùng được nguồn Meanwell | Giữ ở H2 6 và CTA, theo trang BUFO4-50 |

Bỏ 11 ý: 8 ngoài phạm vi hoặc lỗi thời (bảng giá 12 mức điện áp 3V đến 54V và nguồn tổ ong lấy từ đại lý, giá 2022-2023, nhiều dòng không dùng cho đèn nhà xưởng), 3 sai hoặc không kiểm chứng (mọi nguồn đạt IP65 trở lên; "chi tiết nhất", "tốt nhất"; chỉ HLB bán nguồn chính hãng tại Hà Nội). Chi tiết ở `ghi_chu_viet.md`.
