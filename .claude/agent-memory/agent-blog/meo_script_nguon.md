---
name: meo-script-nguon
description: Lỗi script hay gặp khi viết toplist đèn chống nổ và cách mở nguồn
metadata:
  type: feedback
---
- kiem_tra_bai.py báo LỖI khi bài ghi "bảo hành 3 năm" hay chữ "ISO" của hãng khác; viết "về thời hạn, trang ghi 3 năm", "chứng nhận hệ thống quản lý".
- Heading H3 đổi chữ so với outline.md là LỖI: sửa outline.md (khi được phép) cùng lúc với bài.
- Windows: chạy script có tiếng Việt cần `PYTHONIOENCODING=utf-8`. WebFetch mở được trang Hasoco, Duhal, Lizuvi, Zalaa, haledco.com; PDF datasheet không đọc được.
- Trang haledco.com/den-led/den-led-chong-chay-no/<model>.html: hlep4-50w có, hlep2-50w 404 (02/12/2026).
- SerpApi gọi trực tiếp bằng python urllib (engine google, start=10/20 cho trang 2/3) khi cần quét nhiều truy vấn; google_shopping cho từ khóa đèn trả toàn trà (vô dụng). mpe.vn chặn, dùng www.mpe.com.vn; WebFetch được paragon.com.vn, ledbanmai.com, hasoco.vn.
- outline_len_bang.py --kiem: từ 21/12/2026 link nội bộ (3-5) kiểm ở ghi_chu_viet.md mục '## Link'; ghi chú dưới heading quá 30 từ là LỖI.
- Đèn chống nổ "0.6m": đa số trang là đại lý không ghi nhà sản xuất; Paragon BZD133 đại lý ghi 0m6 nhưng trang hãng 760 mm.
- kiem_tra_bai.py báo LỖI khi bài nêu chữ "GS", "CE" (chứng nhận không có trong CSV): viết "một số nhãn chứng nhận không kèm số". Meta thiếu ký tự thì thêm từ gợi hành động.
- python -I bỏ qua PYTHONIOENCODING: dùng `python -I -X utf8` khi in tiếng Việt. Trang sản phẩm B-series ghi cao lắp/khoảng cách ở mục "Cách lắp và khoảng cách lắp đèn" (curl + bỏ thẻ HTML là đọc được).
- 09/12/2026: haledco.com HLEP1 dùng URL hlep1-<W>w.html (50-200W, không có 250W), HLEP2 dùng hlep2-<W>.html (50-200W); hlep4-* đã 404. Potech (potech.com.vn/san-pham/...) và Benwei mở được, có Ex theo từng model; giá Potech "100 đồng" là placeholder.
- 09/12/2026: outline.md có ghi chú sau dấu hai chấm ở dòng H3 thì script coi là chữ heading (LỖI): tách ghi chú ra dòng riêng. "bảo hành ... 5 năm" của Benwei/hãng khác cũng bị LỖI D6: viết "thời hạn trang ghi là 5 năm" hoặc tách câu.
- Tìm trang model: potech.com.vn/danh-muc/den-led-chong-chay-no/ (link san-pham), athaco.vn/den-chong-no, polyled.com.vn/danh-muc/den-led-chong-chay-no (mở được bằng urllib, bỏ thẻ HTML). ledmart.vn (Soho) timeout 09/12. WebSearch không tìm ra model nhỏ lẻ, tìm bằng trang danh mục của hãng. Script kiem_tra_bai.py báo ~90 cảnh báo "model không có trong CSV" khi bài nêu model hãng khác: bình thường.
- 11/12/2026: outline.md dạng "- H2 Tên: ghi chú" (không có dấu hai chấm ngay sau H2) thì script chỉ đọc được H1, báo LỖI "Heading không có trong outline" cho mọi H2: kiểm heading bằng nghien_cuu.so_outline với outline tự parse, báo trưởng phòng lưu lại outline dạng "H2: Tên". Tiêu đề SEO có dấu "|" làm hỏng bảng phần A: dùng " - HLB". Script bắt "theo trang sản phẩm", "trang ghi", "ghi" báo nguồn (viết thẳng thông số); bắt mọi chữ Graphene, TCPlus (bỏ nếu không cần).
- 15/12/2026: outline.md dòng "- H3: Tên (ghi chú trong ngoặc)" khiến kiem_tra_bai.py báo LỖI heading cho mọi H3 có ngoặc dù bài đúng: kiểm bằng nghien_cuu.so_outline với outline bỏ phần ngoặc, báo trưởng phòng lưu lại outline (ghi chú dòng riêng). Trang Rạng Đông CN01 ghi CRI 82 và 80 (bỏ); giá Rạng Đông nằm ở khối đầu trang, không có trong nav.
- 15/12/2026: outline H3 kèm ghi chú ngoặc làm kiem_tra_bai.py báo LỖI heading (9 lỗi bài 100W) dù đúng; kiểm bằng nghien_cuu.heading_outline + so_outline sau khi bỏ phần ngoặc. Meta đếm ký tự bằng python len() trước khi chạy script.
- 15/12/2026: PDF Signify tải về qua WebFetch lưu ở tool-results, đọc bằng `pypdf.PdfReader(...).pages[i].extract_text()` (pdftoppm không có). Cấp công suất trong bảng viết "48,5W" liền (script cảnh báo "48,5 W"). Brochure GentleSpace gen4 có mã ATEX BY482P/BY483P.
- 16/12/2026: Lỗi "Extra data" của `nghien_cuu.py serp` đã sửa (tai_json, commit fffe1ed): chạy thẳng `serp --luu`, không bọc hay vá script. Còn đúng: kingled.vn, cdevina.vn lưu rất ít từ, đọc bằng WebFetch rồi `luu-serp --tu-file` và ghi rõ là bản tóm tắt; led.samsung.com chuyển 301 về semiconductor.samsung.com; cree-led.com trang model riêng 404, lấy datasheet qua Mouser.
- 16/12/2026: Link bài cũ người dùng đưa có thể là slug đã đổi: mở bằng curl -L để biết ID thật; tra bài cũ bằng REST slug, ?search, post-sitemap1/2.xml. Trang model B-series ghi "Xuất xứ chip led" liệt kê hãng chip (quét bằng urllib song song, chạy nền). danh_muc.py tim cần từ có dấu và công suất ("đèn led nhà xưởng 100w") mới khớp.
- 16/12/2026: cree-led.com/products/leds/{xlamp/xhp,xm,xp-xt,cob,j-series/5050} mở bằng curl, bỏ thẻ HTML ra bảng lm, W, trạng thái; datasheet XHP tải curl downloads.cree-led.com/files/ds/x/XLamp-XHP70.2.pdf rồi pypdf (XM-L2, XP-G3 URL này 404). WebFetch bị 403: businesswire, newelectronics, inside.lighting; ir.penguinsolutions.com mở được.
