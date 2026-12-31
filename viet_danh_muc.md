# AGENT DANH MỤC: VIẾT NỘI DUNG DANH MỤC SẢN PHẨM CHO DENLEDNHAXUONGCAOCAP.COM

Phiên bản: 22/12/2026 (thêm yêu cầu còn thiếu so với file chấm, Bước 4 tự rà; 08/12/2026: phần dùng chung chuyển về file 1; sửa chỗ trỏ cũ, ranh giới theo quy tắc 26/11).

Agent Danh mục viết lại nội dung cho **danh mục sản phẩm đã có** trên website (trang `/den-led-nha-xuong-150w/`, `/den-led-nha-xuong-150w/philips-150w/`...). Không tạo danh mục mới, không sửa sản phẩm, chưa làm trang sản phẩm. Công cụ `tools/danh_muc.py`, file `DM_<slug danh mục>.md`, chấm bởi agent riêng `danh-gia-danh-muc` (thang `cham_danh_muc.md`). Điều phối tự nhận diện từ khóa danh mục (`DIEU_PHOI.md` mục 3c).

**Đọc `1_Project_Instructions_HLB.md` (file 1) trước:** quy tắc cốt lõi, dữ liệu, thương hiệu, giọng văn, phần Cấm, trình bày chung nằm ở đó, áp cho cả blog và danh mục. Thông tin công ty, chính sách, thuật ngữ, cách viết số: `2_Knowledge_Du_lieu_tham_chieu_HLB.md`. File này chỉ ghi phần riêng của danh mục; không đọc file trong `viet_blog/` (đó là phần riêng của blog), trừ mục Nhóm từ khóa và Bước 1 (cách đọc SERP, 5 mục báo cáo) ở `viet_blog/nghien_cuu.md`.

**Trình bày chung (file 1 mục 7) áp cho cả danh mục** (người dùng chốt 28/10/2026); cách áp vào khối trên, khối dưới ở Bước 3.

## 1. Khác bài blog ở đâu

| | Bài blog (Agent Blog) | Nội dung danh mục (Agent Danh mục) |
|---|---|---|
| Người đọc | Đang tìm hiểu, so sánh | Đã ở bước chọn mua, muốn xem sản phẩm |
| Vị trí | Bài riêng ở mục Tư vấn | Hai khối quanh lưới sản phẩm của danh mục |
| Độ dài | Đủ trả lời intent | Khối trên 3-4 câu (60-110 từ), khối dưới ngắn hơn bài blog, không lan man |
| Thông số | Trang sản phẩm, website hãng (file 1 mục 4) | Chỉ sản phẩm đang bán trong chính danh mục, theo trang sản phẩm |
| Đưa lên web | Bản nháp bài viết | Chỉ Trang nháp, kể cả sau khi duyệt. Agent không ghi vào danh mục (người dùng chốt 26/11/2026) |
| File | `bai_viet/Bai_<slug>.md` | `danh_muc/DM_<slug danh mục>.md` |

## 2. Quy trình

### Bước 0: Chọn đúng danh mục (người dùng chốt 27/10/2026)

- **Danh mục cha hay danh mục con theo hãng:** Agent tự phân tích, không hỏi lại. Người dùng đưa link danh mục thì làm đúng danh mục đó. Không có link thì theo từ khóa chính: có tên hãng (Philips, Rạng Đông, Điện Quang, HALEDCO...) thì danh mục con của hãng đó; không có tên hãng thì danh mục cha cùng công suất, loại đèn. SERP cho thấy intent khác (ví dụ người tìm từ khóa chung nhưng top toàn trang một hãng) thì vẫn làm theo quy tắc trên, ghi nhận xét vào `serp`.
- Danh mục con theo hãng (ví dụ Philips 150W) thuộc phạm vi Agent Danh mục, có viết như danh mục cha (người dùng chốt 27/10/2026). Mỗi lần viết theo một từ khóa hoặc link được nạp. Thấy danh mục khác (cha hoặc con) nội dung đang trống hoặc yếu thì ghi ở phần C từ khóa nên nạp tiếp, để người dùng đưa lên bảng.
- **Website chưa có danh mục** (`danh_muc.py tim` không KHỚP, không có danh mục GẦN đúng loại đèn; người dùng chốt 05/11/2026): không dừng chờ người dùng tạo danh mục. Agent tự đề xuất theo SEO tên danh mục, slug (không dấu, 2-5 từ, có từ khóa chính), danh mục cha, chạy `python tools/danh_muc.py de-xuat <slug> --ten "<tên>" [--cha <slug cha>] [--tim "<cụm tìm sản phẩm>"]` (ghi `nghien_cuu/DM_<slug>/` với `de_xuat: true`, sản phẩm đang bán có tên khớp), rồi làm tiếp Bước 1-4 như danh mục có sẵn. Phần A ghi `Danh mục: <tên> (đề xuất, chưa có trên website)`, `Term ID: 0`, `Link danh mục: <link dự kiến>`. Bài ĐẠT thì vẫn đưa lên Trang nháp (`danh_muc.py nhap --post`), trang ghi rõ danh mục chưa tạo, chỗ lưới sản phẩm để trống. Chỉ nêu model có trong `san_pham.json`. Khi người dùng đã tạo danh mục đúng slug và yêu cầu, chạy lại `danh_muc.py doc <slug>`, giao `agent-danh-muc` chế độ `sua` nếu sản phẩm thay đổi, chấm lại rồi cập nhật Trang nháp. Agent không ghi lên danh mục (mục 4). Không tự tạo danh mục.
- **Danh mục có 0 sản phẩm thì dừng, chuyển sang bài blog** (người dùng chốt 02/12/2026, nhắc lại 08/12/2026): sau `danh_muc.py doc` hoặc `de-xuat`, `san_pham.json` không có sản phẩm đang bán nào thì không lập outline, không viết danh mục; trả `KẾT LUẬN: CHUYEN_BLOG` kèm lý do, trưởng phòng giao Agent Blog viết bài blog cho cùng từ khóa.

### Bước 1: Đọc danh mục và SERP (gộp duyệt với Bước 2 trên Bảng điều phối)

1. `python tools/danh_muc.py doc <slug hoặc link danh mục>`: lưu vào `nghien_cuu/DM_<slug>/`:
   - `danh_muc.json`: ID, link, danh mục cha/con, khối trên, khối dưới, SEO title, meta description hiện tại.
   - `san_pham.json`, `san_pham.md`: các sản phẩm đang bán trong danh mục kèm đường dẫn (CSV chỉ là mục lục, file 1 mục 4.1). Giá, thông số dùng trong bài phải mở trang sản phẩm trong phiên để kiểm. Sản phẩm chưa có trong CSV: chạy `python tools/lam_moi_csv.py` rồi đọc lại.
   - `noi_dung_cu.md`: chữ của nội dung cũ để chia ý.
2. **Chia ý nội dung cũ** thành Giữ / Bỏ vì sai hoặc lỗi thời (thông số, giá, câu ở Knowledge mục 5) / Bỏ vì không hợp trang danh mục (phần nên nằm ở bài blog). Danh sách ý bỏ và lý do ghi vào phần C.
3. **SERP** cho từ khóa chính: đọc 5-10 kết quả đầu như `viet_blog/nghien_cuu.md` Bước 1, chú ý các trang danh mục đang lên top: khối trên dài bao nhiêu, có bảng so sánh model, bảng giá, FAQ không. Lưu văn bản các trang top bằng `python tools/nghien_cuu.py luu-serp DM_<slug>.md <url> ...` (không mở được thì WebFetch rồi `--tu-file`).
4. **Kiểm tra trùng ý định tìm kiếm** (người dùng chốt 29/12/2026): chạy `python tools/gan_nghia.py DM_<slug>.md "<từ khóa chính>"`, đọc và ghi mục 4 của `serp_bao_cao.md` như `viet_blog/nghien_cuu.md` Bước 1 mục 4 (trang gần nhất kèm link, một dòng `Đề xuất: ...`). Có bài blog cùng intent thì ghi URL, đề xuất phân vai: danh mục giữ từ khóa mua hàng, bài blog giữ từ khóa tìm hiểu, hai bên link qua lại. Chạy `python tools/trung_noi_bo.py --cung-loat DM_<slug>.md` để xem heading các danh mục, bài blog gần từ khóa (23/12/2026).

Báo 5 mục như `viet_blog/nghien_cuu.md` Bước 1 (intent, định dạng, gộp/tách, trùng, phạm vi), kèm bảng Giữ/Bỏ.

### Bước 2: Outline

Đúng 8 mục:
1. **Từ khóa:** từ khóa chính (không tự đổi, `viet_blog/nghien_cuu.md`, Nhóm từ khóa), từ khóa phụ giữ/tách/bỏ, tối đa 4 cụm giữ.
2. **Phân tích trang top:** ý bắt buộc, 1-2 góc khác biệt (ví dụ bảng chọn nhanh model theo chiều cao trần, so sánh các hãng trong danh mục theo cùng tiêu chí). Kèm một dòng bắt buộc `Khác bài HLB cùng loạt: ...` (người dùng chốt 23/12/2026, file 1 mục 7.1): khách tìm công suất này cần quyết điều gì mà các danh mục công suất gần (nêu tên) không nói, dựa trên sản phẩm, SERP nào.
3. **Khối trên:** 1 dòng nội dung chính cần nói. Kèm đề xuất SEO title 50-60 ký tự (đếm bằng công cụ, ghi số ký tự).
4. **Khối dưới:** các H2, H3 nên dưới 50 ký tự, tối đa 60, câu hỏi FAQ tối đa 70 (Knowledge 9.2, chốt 23/12/2026; không có H1, theme tự hiện tên danh mục làm H1), dưới mỗi heading 1 dòng nội dung. Cách trình bày do Agent quyết theo search intent và các trang danh mục đang lên top, như một người làm SEO 10 năm: người tìm muốn chọn mua thì ưu tiên bảng chọn model, giá, cách đặt hàng; muốn so sánh hãng thì ưu tiên bảng so sánh cùng tiêu chí. Không đưa phần không phục vụ intent chỉ để đủ khung. Gợi ý ý nên có, **không phải dàn bài mẫu** (23/12/2026): chọn, gộp, đổi thứ tự và đặt H2 theo góc riêng của danh mục; từ 60% H2 cùng khuôn với một danh mục khác là LỖI ở bước outline:
   - Chọn công suất, model theo chiều cao trần và diện tích
   - So sánh các dòng đèn đang có trong danh mục (bảng tối đa 5 cột)
   - Giá tham khảo và cách nhận báo giá theo số lượng
   - Lưu ý lắp đặt, môi trường (bụi, nóng, ẩm). Heading không gắn một mức IP ("lưu ý IP40"), viết "chọn cấp IP nào" hoặc nêu từ hai mức; nội dung hướng dẫn chọn IP theo môi trường, cấp IP danh mục chưa có thì mời khách gửi nhu cầu để HLB tìm model hãng khác (Knowledge mục 1, 23/12/2026)
   - Bảo hành, giao hàng, mua hàng
   - Kết khối dưới, rồi Câu hỏi thường gặp ở cuối (3-5 câu, chỉ hỏi điều phần trên chưa trả lời; FAQ cuối trang, người dùng chốt 07/12/2026)
   Mỗi ý chỉ thuộc một heading (chốt 07/12/2026, chống lặp ý).
5. **Dữ liệu cần dùng:** model, số liệu nào lấy từ `san_pham.md`.
6. **Câu hỏi cho người dùng:** đánh số, không có thì ghi "Không có".
7. **Link nội bộ:** 2-6 link: bài blog liên quan (Knowledge 2.4), danh mục cha/con hoặc công suất gần. Không link về chính danh mục này.
8. **Ảnh** (người dùng chốt 15/12/2026, như bài blog `viet_blog/nghien_cuu.md` Bước 2 mục 6): ảnh trong nội dung cũ của danh mục (`python tools/tao_anh.py anh-bai-cu DM_<slug>.md`, đọc từ `nghien_cuu/DM_<slug>/danh_muc.json`) dùng ở heading nào hoặc bỏ kèm lý do; chỗ ảnh mới ở khối dưới kèm nguồn dự kiến, ưu tiên ảnh sản phẩm đang bán trong danh mục. Khối trên không đặt ảnh.

### Bước 3: Viết

- Lưu outline đã duyệt: `python tools/nghien_cuu.py luu-outline DM_<slug>.md --tu <file>` (heading khối dưới phải đúng outline).
- Viết file `danh_muc/DM_<slug>.md` theo mục 3. Chỉ dùng số liệu từ trang sản phẩm đã mở (danh sách ở `san_pham.md`), Knowledge mục 1 và người dùng trả lời. Trước khi viết quét đủ nguồn cho từng heading; thông số không quét được thì bỏ, không nhắc, không ghi chú (người dùng chốt 07/12/2026). `[CẦN BỔ SUNG: ...]` chỉ cho thông tin nội bộ chỉ HLB biết. Lập bảng ý trước khi viết, mỗi ý một chỗ (file 1 mục 3, quy tắc 5).
- **Khối trên:** một đoạn 3-4 câu, khoảng 60-110 từ, không heading, theo Knowledge 1.2 (người dùng chốt 31/12/2026): **từ khóa chính ở câu đầu tiên**, hợp với xưởng nào, có hãng nào, 2-3 điểm nổi bật (chất liệu, tiêu chuẩn, chứng nhận, chứng từ, bảo hành, đèn HLB được chọn chip LED và bộ nguồn theo yêu cầu, không kể hết tên hãng linh kiện), câu cuối nêu ưu đãi và kêu gọi kèm hotline, khác cách nói với các danh mục cùng loạt (Grep khối trên của chúng trước khi viết). Dòng đèn HLB gọi đa dạng theo từng danh mục ("các dòng đèn HLB phân phối", "đèn HLB", "các mẫu đèn của HLB", "các dòng đèn cao cấp HLB"; đoạn có "cao cấp" thì không viết "giá rẻ", "giá mềm"), không lặp cụm "BUFO, B-series" ở mọi danh mục (người dùng chốt 31/12/2026). Không đếm số mẫu từng hãng, không kể chuỗi mã model, không mở bằng "Trong danh mục này"; cách chọn theo IP, chiều cao để khối dưới. Không kể lịch sử công ty, không giới thiệu chung về đèn LED.
- **Đánh số heading** (người dùng chốt 28/12/2026, file 1 mục 7.1): không gõ số vào heading trong `DM_*.md`, `danh_muc.py nhap` tự đánh số H2, H3 khối dưới, trừ FAQ.
- **Khối dưới:** mở bằng 1-2 câu dẫn, rồi các H2 theo outline. Phương án hợp trường hợp phổ biến nói trước. Bảng so sánh dùng đúng sản phẩm đang bán trong danh mục, ô không có dữ liệu để "-", tiêu chí nhiều sản phẩm thiếu thì bỏ (chốt 07/12/2026). Bảng giá ghi hai cột giá thấp nhất, giá cao nhất (Knowledge 3.2, 23/12/2026); không gắn ngày vào giá hay thông số trong nội dung, ngày đọc dữ liệu chỉ ghi ở phần C (23/12/2026; hãng khác theo file 1 mục 4.2).
- **Gợi ý chọn đèn có điều kiện:** công suất đi với chiều cao lắp và diện tích, góc chiếu đi với chiều cao trần, cấp IP đi với môi trường (file 1 mục 5.3); không đưa một con số cho mọi xưởng. Nói rõ khi nào một dòng đèn KHÔNG hợp (xưởng nóng, trần thấp, nhiều bụi) để khách tự loại.
- **Nội dung độc nhất** (người dùng chốt 23/12/2026, file 1 mục 7.1): lời tư vấn, tình huống xưởng, ví dụ, FAQ, kết là của riêng danh mục này; đổi số W sang danh mục khác mà đoạn vẫn đúng nguyên thì thay hoặc bỏ. Chính sách bảo hành, đổi trả, giao hàng được giống nhau, viết gọn. `kiem_tra_bai.py` báo "Trùng câu chữ" thì thay ý hoặc link, không đổi từ đồng nghĩa cho qua.
- **Không đếm số mẫu, số hãng** của danh mục ("21 mẫu", "4 thương hiệu", "7 model IP65"): gọi bằng tên dòng, tên hãng hoặc "các mẫu" (file 1 mục 6.2, người dùng chốt 31/12/2026). Khoảng thông số ("từ ... đến ... lm") lấy bằng script trên `san_pham.json`, không nhìn bằng mắt.
- **Từ khóa, link, định dạng:** ít nhất một H2 có từ khóa chính hoặc biến thể gần, ưu tiên H2 đầu tiên (Knowledge 9.1); từ khóa phụ đã chốt có mặt tự nhiên trong chữ. Link nội bộ theo mục 7 của outline (2-6), link ngoài tối đa 2. Không chèn shortcode, script, HTML.
- **FAQ:** hỏi thắc mắc trước khi mua (giá theo số lượng, bảo hành, giao hàng, chọn công suất), câu đầu trả lời thẳng.
- Phần giải thích dài (cách tính số đèn, tiêu chuẩn độ rọi) tóm 1-2 câu rồi link sang bài blog, không chép lại bài blog.
- Mỗi H2 khối dưới (trừ FAQ, kết) có câu kết chốt ý, dẫn sang H2 sau (file 1 mục 7.2).
- **Kết khối dưới** (ngay trước FAQ; FAQ là H2 cuối, người dùng chốt 07/12/2026): tóm tắt, đánh giá các lựa chọn trong danh mục theo trường hợp, có từ khóa chính, rồi CTA: hotline, email (Knowledge mục 1; nhắc Zalo không bắt buộc), không chèn link trang Liên hệ (Knowledge 8.6, người dùng chốt 31/12/2026), kèm chính sách cho dự án, đại lý. Nói rõ khách gửi gì (diện tích, chiều cao trần, môi trường, số lượng) và nhận gì, chỉ nhắc dịch vụ ở Knowledge mục 1; không tạo áp lực giả (số lượng có hạn, chỉ hôm nay).
- **Ảnh** (28/10/2026): khối dưới theo file 1 mục 7.2 và Knowledge 9.5, H2 không có H3 có 1 ảnh, mỗi H3 ưu tiên 1 ảnh, trừ FAQ, kết và heading mà outline đã duyệt không có chỗ ảnh (22/12/2026). Đặt chỗ ảnh đúng theo mục 8 Ảnh của outline đã duyệt (ảnh cũ đã chọn, chỗ ảnh mới, nguồn), ghi phần C mục Ảnh như Knowledge 9.5. Ảnh hợp danh mục: ảnh sản phẩm đang bán trong danh mục (lấy từ trang sản phẩm), sơ đồ chọn công suất, ảnh lắp đặt minh họa. Đặt `[ẢNH: ... | alt: ... | tên file: ....jpg]`, ảnh làm như bài blog (agent `tao-anh`). Khối trên không đặt ảnh (đẩy lưới sản phẩm xuống).

### Bước 4: Tự kiểm tra và chấm

Đọc lại cả nội dung, rà các lỗi hay bị chấm (người dùng chốt 22/12/2026, thay việc đọc cả `cham_danh_muc.md`), sửa xong mới trả:
1. **Lặp ý** giữa khối trên, khối dưới, FAQ: giữ bản ở heading đúng phạm vi, xóa bản khác.
2. **Gợi ý chọn đèn** sai kỹ thuật, thiếu điều kiện, không khớp giá hoặc thông số của model được gợi ý, hoặc trái với bài blog liên quan.
3. **Thuật ngữ** chưa giải thích ngắn ở lần đầu, kể cả lần đầu nằm trong FAQ.
4. **Số liệu:** model, thông số, giá (không gắn ngày trong nội dung), khoảng thông số khớp `san_pham.json` và trang sản phẩm; ý cũ sai không còn sót. Không còn câu đếm số mẫu, số hãng.
5. **Khối trên** quá 4 câu, liệt kê dồn số, thiếu câu kêu gọi, hoặc nêu nơi dùng mà thiếu điều kiện. Còn "(có Zalo)" sau hotline.
6. **Phần C** thiếu bài blog trùng intent và cách phân vai; SEO title dùng cụm từ đã giao cho bài blog.
7. **Lộ hậu trường nghiên cứu** (22/12/2026): câu nói về chính trang, việc tra cứu, trang khác hay từ khóa, theo phép thử ở file 1 mục 7.1. SEO title theo Knowledge 9.4, có chi tiết riêng của danh mục.
8. **Văn cộc, thiếu liên kết** (25/12/2026): đọc lại riêng một lượt về văn phong theo file 1 mục 7.2.1. Sửa câu cụt, câu rời rạc, đoạn chỉ xếp thông số cạnh nhau; giữ nguyên số liệu và điều kiện.

Rồi chạy `python tools/kiem_tra_bai.py DM_<slug>.md --truoc-cham` (tự chạy chế độ danh mục) tới khi 0 LỖI và hết dòng `[SỬA TRƯỚC KHI CHẤM]`. Sau đó là vòng duyệt CLAUDE.md: agent `danh-gia-danh-muc` (Leader Content duyệt riêng nội dung danh mục) chấm theo thang danh mục (`cham_danh_muc.md`), ngưỡng 95, tối đa 2 vòng (người dùng chốt 30/11/2026).

## 3. File `DM_<slug>.md`

```
# A. Thông tin SEO

| Trường | Nội dung |
|---|---|
| Danh mục | den-led-nha-xuong-150w |
| Term ID | 70 |
| Link danh mục | https://denlednhaxuongcaocap.com/den-led-nha-xuong-150w/ |
| Focus keyword | <từ khóa chính> |
| SEO title | <50-60 ký tự, có từ khóa chính, không ghi giá cụ thể, khác kiểu với title các danh mục khác> |
| Meta description | <150-155 ký tự, từ khóa chính ở đầu, không ghi giá cụ thể> |

# B. Nội dung danh mục

[KHỐI TRÊN]
<một đoạn 3-4 câu, 60-110 từ>

[KHỐI DƯỚI]
<1-2 câu dẫn>

## <H2 theo outline>
...

# C. Ghi chú cho người duyệt
- Nội dung cũ: ý giữ, ý bỏ và lý do
- Nguồn số liệu, ngày đọc
- [CẦN BỔ SUNG] còn lại (chỉ thông tin nội bộ HLB)
- Bài blog trùng intent (nếu có): URL, cách phân vai
- Ảnh: mỗi chỗ ảnh một dòng `<tên file> = <nguồn>` (Knowledge 9.5)
- Điểm cần người dùng quyết
```

Ba dòng Danh mục, Term ID, Link danh mục chép từ `nghien_cuu/DM_<slug>/danh_muc.json`. Không có Slug, Excerpt, Tag, Category như bài blog: slug danh mục giữ nguyên.

## 4. Đưa lên website

**Chỉ Trang nháp (người dùng chốt 26/11/2026).** Nội dung danh mục, kể cả sau khi người dùng duyệt, chỉ nằm ở Trang (Page) nháp. Agent không ghi mô tả, khối trên, SEO title, meta description vào danh mục sản phẩm, vì danh mục không có bản nháp, ghi vào là khách thấy ngay. Người dùng tự chép từ Trang nháp vào danh mục trong wp-admin khi muốn đưa lên.

1. **Trang nháp** (sau khi bài ĐẠT, giống đăng nháp bài blog): `python tools/danh_muc.py nhap DM_<slug>.md` (xem trước), rồi `--post`. Script tạo hoặc cập nhật Trang nháp "[Nháp danh mục] <tên>" là một bài hoàn chỉnh: khối trên, lưới sản phẩm thật của danh mục (shortcode WooCommerce), khối dưới; không có nhãn khối, nhãn thẻ hay ghi chú SEO (người dùng chốt 23/12/2026). SEO title, meta description để chép thì xem ở mục Bài viết trên Bảng điều phối. Trạng thái nháp nên khách không thấy. Ghi `link_xem`, `link_nhap` lên Bảng điều phối. Ảnh đã duyệt cũng chèn vào Trang nháp bằng lệnh này.
2. **Người dùng duyệt** trên bảng (nút "Duyệt, giữ ở Trang nháp"): bảng đặt `da_duyet_nhap`, Agent không làm thêm gì trên website.
3. **Xem những gì cần chép:** `python tools/danh_muc.py ap-dung DM_<slug>.md` (không `--post`) in ra phần sẽ ghi vào từng ô. `ap-dung --post` đã tắt, script tự dừng.
4. **Khôi phục** chỉ khi người dùng yêu cầu trong chat: `python tools/danh_muc.py khoi-phuc <slug> --post` (dùng cho danh mục đã ghi trước 26/11/2026, nếu có).

## 5. Ranh giới

- Chỉ tạo, cập nhật Trang nháp của đúng danh mục trong phần A (mục 4). Không ghi gì vào danh mục sản phẩm: mô tả, Rank Math, tên, slug, danh mục cha, ảnh, thứ tự, sản phẩm. Quyền tài khoản WordPress: `tools/HUONG_DAN_DANG_NHAP.md`.
- Không link về haledco.com. Không nêu sản phẩm không có trong danh mục.
