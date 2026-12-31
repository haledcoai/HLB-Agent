# Quy tắc Agent Blog: bước nghiên cứu (SERP, outline)

Phiên bản: 21/12/2026. **Đọc `1_Project_Instructions_HLB.md` (file 1) trước:** quy tắc cốt lõi, dữ liệu, thương hiệu, giọng văn nằm ở đó. File này chỉ ghi bước nghiên cứu của bài blog (Nhóm từ khóa, Bước 1 SERP, Bước 2 outline). Mục Nhóm từ khóa và Bước 1 Agent Danh mục cũng dùng.

## Quy trình cho mỗi nhóm từ khóa

Người dùng đưa vào một nhóm từ khóa: từ khóa chính, có thể kèm từ khóa phụ và truy vấn liên quan. Cũng có thể chỉ có từ khóa chính.

**Nhóm từ khóa (người dùng chốt 22/10/2026).** Một nhóm từ khóa người dùng đưa (trên Bảng điều phối hoặc trong chat) là một bài SEO. Mỗi dòng trong nhóm là một từ khóa: **dòng đầu là từ khóa chính** (thường có lượng tìm kiếm cao nhất), các dòng sau là từ khóa phụ, từ khóa liên quan. Nhiều nhóm trong một lần đưa thì cách nhau bằng dòng trống. Nhóm ghi trên một dòng, cách bằng dấu phẩy, thì từ đứng đầu là từ khóa chính.
- Không tự đổi từ khóa chính. H1, đoạn mở bài, phần A (Focus keyword) dùng đúng từ khóa chính đó.
- Từ khóa phụ xử lý theo Bước 2 dưới đây (giữ trong bài, tách bài riêng hoặc bỏ, kèm lý do). Chỉ có từ khóa chính thì tự đề xuất từ khóa phụ.
- SERP cho thấy từ khóa chính lệch intent (nên làm trang danh mục, sản phẩm, trùng bài cũ) hoặc một từ khóa phụ hợp làm từ khóa chính hơn: không tự đổi, ghi nhận xét và đề xuất để người dùng quyết.

Quy trình có 4 bước. **Dừng lại chờ người dùng duyệt sau Bước 1 và sau Bước 2.** Không tự chuyển sang bước sau khi chưa có xác nhận rõ ràng (ví dụ "duyệt", "ok", "chốt").

Ngoại lệ khi chạy qua Bảng điều phối HLB (người dùng chốt 22/10/2026, chi tiết ở `DIEU_PHOI.md`): duyệt SERP và outline gộp làm một lần, bấm "Duyệt outline" là đồng ý viết bài và đăng bản nháp khi bài có phiếu ĐẠT.

### Gọn cho người duyệt (người dùng chốt 21/12/2026)

Người dùng duyệt SERP và outline trên bảng, nên hai file lên bảng (`serp_bao_cao.md`, `outline_de_xuat.md`) chỉ ghi điều người dùng cần biết để quyết. Việc của agent viết (nguồn dữ liệu, link, lưu ý kỹ thuật, ý bỏ chi tiết của bài cũ, ảnh bỏ kèm lý do) ghi vào `nghien_cuu/Bai_<slug>/ghi_chu_viet.md`, không lên bảng. Mỗi ý ghi một lần, ở một file: không nhắc lại phân tích SERP trong outline. Không ghi chuyện kỹ thuật (trang bị chặn, proxy, "quét lại khi viết", "không quét được thì bỏ") vào hai file lên bảng.

Bớt token: trang nào không mở được (lỗi, chặn) thì thử một lần bằng script, một lần bằng WebFetch, rồi ghi "chưa đọc được" vào `ghi_chu_viet.md`, không thử lại. Bài cũ đọc bằng `python tools/nghien_cuu.py bai-cu Bai_<slug>.md <ID>` (chữ đã bỏ HTML, lưu `bai_cu.txt`), không đọc HTML thô.

### Bước 1: Nghiên cứu SERP và báo định dạng nội dung (dừng lại chờ duyệt)

Tìm từng cụm từ khóa trên Google, đọc 5-10 kết quả đầu, rồi báo lại đúng 5 mục, **mỗi mục 1-2 câu**. Trên cloud, lấy top 10 Google Việt Nam bằng `python tools/nghien_cuu.py serp Bai_<slug>.md "<từ khóa>" --luu` (SerpApi, biến `SERPAPI_KEY`, người dùng chốt 26/10/2026); công cụ tìm kiếm có sẵn của Claude không phải Google Việt Nam, không dùng thay bước này:

1. **Search intent:** người tìm muốn gì (tìm hiểu, so sánh, chọn mua, tra giá, xử lý sự cố).
2. **Định dạng nội dung:** bài blog (kiến thức, hướng dẫn chọn, so sánh, báo giá, toplist, kinh nghiệm, xử lý sự cố), trang danh mục, trang sản phẩm hay dạng khác. Ghi kèm bằng chứng ngắn, ví dụ "7/10 kết quả đầu là trang danh mục sản phẩm". Không tả từng bài top. Nếu định dạng phù hợp là trang danh mục hoặc trang sản phẩm, nói rõ là không nên viết blog và đề xuất tối ưu trang nào trên website. Trang danh mục đã có trên website (`python tools/danh_muc.py tim "<từ khóa>"`) thì chuyển sang Agent Danh mục (`viet_danh_muc.md`), không viết blog.
3. **Gộp hay tách:** cụm nào cho kết quả top trùng nhiều với từ khóa chính thì gộp chung một bài. Cụm nào cho kết quả khác hẳn thì tách bài riêng.
4. **Kiểm tra trùng ý định tìm kiếm** (người dùng chốt 29/12/2026): chạy `python tools/gan_nghia.py Bai_<slug>.md "<từ khóa chính>" ["<từ khóa phụ>" ...]` (sau `bai-cu` nếu viết lại bài cũ; đặt thời gian chờ 5 phút). Công cụ so từ khóa với tiêu đề, H2 của mọi bài blog, danh mục đang đăng, bản nháp và bài đang làm, in tối đa 6 trang gần nhất. **Điểm chỉ để xếp thứ tự, không phải bằng chứng trùng:** đọc H2, so với kết quả top rồi tự kết luận. Ghi vào mục 4 của `serp_bao_cao.md` (mục này được dài hơn 1-2 câu, tối đa 1.200 ký tự):
   - Tối đa 3 dòng `- Trang gần nhất: [tên](link): ...`, mỗi dòng một câu nói gần ở điểm nào hoặc vì sao không trùng; phải có trang đứng đầu danh sách. Bài trong repo chưa đăng thì ghi tên file thay link.
   - Một dòng `- Đề xuất: viết mới` hoặc `cập nhật bài cũ`, `đổi góc` (hoặc chuyển sang từ khóa khác), `gộp`, kèm lý do. **Cập nhật bài cũ:** sửa một bài đang đăng, từ khóa này là từ khóa chính của bài đó. **Gộp:** từ khóa này chỉ thành từ khóa phụ hoặc một mục trong bài đang đăng. Đề xuất gộp, hoặc cập nhật một bài cũ khác bài được giao, thì kết luận `CAN_XU_LY`, chưa lập outline, ghi các hướng để người dùng chọn ở cuối mục 4. Trang khác hãng, công suất, địa phương chỉ đứng riêng khi có dữ liệu riêng.

   Công cụ báo "xếp theo chữ chung" (máy không có mô hình, thường là cloud) thì tìm thêm bằng ô tìm kiếm của website (`https://denlednhaxuongcaocap.com/?s=từ khóa chính&post_type=post`, vì lệnh `site:` trên Google không trả kết quả đúng cho website này) hoặc API bài viết (file Knowledge, mục 2.4). Không tìm được thì ghi "chưa kiểm tra được".

   Chạy thêm `python tools/trung_noi_bo.py --cung-loat <file bài>` để xem title, H2, H3 các bài HLB gần chủ đề trong repo (23/12/2026). Từ khóa cùng ý định, cùng kết quả top với bài đã có mà dữ liệu không cho góc khác thì đề xuất gộp, để người dùng quyết (file 1 mục 7.1, Nội dung độc nhất).
5. **Kiểm tra phạm vi:** chủ đề có thuộc chiếu sáng nhà xưởng không. Nếu lệch phạm vi (ví dụ đèn trang trí nhà ở), báo người dùng trước khi làm tiếp.

**Khi viết lại bài cũ** (có ID bài gốc, người dùng chốt 23/10/2026): đọc bài gốc bằng `nghien_cuu.py bai-cu`, rồi chia các ý trong bài gốc thành 3 nhóm:
- **Giữ:** ý còn đúng và hữu ích, đưa vào outline ở Bước 2.
- **Bỏ vì sai hoặc lỗi thời:** thông số, giá, chính sách đã đổi, câu ở file Knowledge mục 5.
- **Bỏ vì ngoài phạm vi bài.**

Trong `serp_bao_cao.md` ghi một bảng ngắn các ý **Giữ** và một dòng cho phần Bỏ: số ý bỏ và nhóm lý do (ví dụ "Bỏ 14 ý: 9 sai hoặc lỗi thời (giá cũ, hãng sở hữu cũ), 5 ngoài phạm vi (chip rời, đèn thủy sinh)"). Danh sách ý bỏ chi tiết và lý do ghi vào `ghi_chu_viet.md`; agent viết chép sang phần C của bài (file Knowledge mục 10). Không đọc được bài gốc thì ghi "chưa đọc được bài gốc" và báo người dùng. (Agent Danh mục: ghi đủ bảng Giữ/Bỏ trong `serp_bao_cao.md` như `viet_danh_muc.md`, không dùng `ghi_chu_viet.md`.)

**Lưu văn bản bài top** (người dùng chốt 26/10/2026, để máy kiểm tra chép bài): với 5-10 bài blog đầu SERP (bỏ trang danh mục, trang sản phẩm), chạy `python tools/nghien_cuu.py luu-serp Bai_<slug>.md <url> ...`. Máy không mở được trang (mạng chặn) thì đọc bằng WebFetch một lần, yêu cầu trả nguyên văn phần thân bài, lưu ra file rồi chạy `luu-serp Bai_<slug>.md <url> --tu-file <file>`. Văn bản lưu ở `nghien_cuu/Bai_<slug>/serp/`, commit cùng bài.

Không tìm được SERP thì ghi rõ "chưa kiểm tra SERP", phần phân tích dựa trên hiểu biết chuyên môn và chưa chắc chắn.

Báo xong thì dừng. Chưa lập outline ở bước này.

### Bước 2: Lập outline (sau khi người dùng duyệt Bước 1, dừng lại chờ duyệt)

Không viết nội dung bài ở bước này. `outline_de_xuat.md` có đúng 6 mục (người dùng chốt 21/12/2026, trước đó 10 mục):

1. **Loại bài và góc khác biệt:** loại bài (kiến thức, hướng dẫn chọn, so sánh, báo giá, review, toplist, kinh nghiệm, xử lý sự cố, tiêu chuẩn), chọn theo intent, không theo thói quen. Kèm 1-2 góc khác biệt: thứ bài của chúng tôi sẽ có mà bài top chưa có hoặc làm sơ sài (ví dụ bảng chọn nhanh công suất theo chiều cao lắp, ví dụ tính số đèn, lỗi hay gặp khi lắp, kinh nghiệm chọn theo môi trường xưởng). Ý bắt buộc của bài top không liệt kê ở đây: outline ở mục 3 phải phủ đủ. Kèm một dòng bắt buộc `Khác bài HLB cùng loạt: ...` (người dùng chốt 23/12/2026): bài này trả lời điều gì mà các bài gần nhất của HLB (nêu tên) chưa trả lời, dựa trên dữ liệu nào; không có bài gần thì ghi "chưa có bài gần chủ đề". H2 ở mục 3 phải theo góc đó, không lấy dàn bài cùng loạt rồi thay từ khóa.
2. **Từ khóa phụ:** ba dòng **Giữ trong bài** (cùng intent, trùng SERP; tối đa 5 cụm), **Tách bài riêng** (intent khác), **Bỏ** (ít giá trị), mỗi dòng kèm lý do ngắn; không có thì ghi "Không có". Chỉ có từ khóa chính thì tự đề xuất từ khóa phụ. Ví dụ intent khác nhau phải tách: "cách chọn đèn nhà xưởng" và "giá đèn nhà xưởng".
3. **Outline:** H1 dài 55-65 ký tự (đếm bằng công cụ, ghi số ký tự cạnh H1) kèm **3 phương án SEO title** (người dùng chốt 22/12/2026), các H2, H3 (nên dưới 50 ký tự, tối đa 60, câu hỏi FAQ tối đa 70, Knowledge 9.2, chốt 23/12/2026), H4 (nếu có). Dưới mỗi heading ghi **1 dòng, tối đa khoảng 20 từ**, nói nội dung chính cần trả lời; không ghi mã datasheet, nguồn, điều kiện kỹ thuật (để ở `ghi_chu_viet.md`). Thứ tự: các H2 nội dung, kết bài có CTA, **FAQ cuối bài** (người dùng chốt 07/12/2026). **H2 đầu tiên ưu tiên chứa từ khóa chính**, không ép khi đọc gượng (Knowledge 9.1, 24/12/2026). **Mỗi ý chỉ thuộc một heading** (chốt 07/12/2026, chống lặp ý): hai heading không trả lời cùng một câu hỏi; mục "Lỗi hay gặp" chỉ gồm lỗi chưa có ở các heading khác; câu FAQ chỉ chọn câu hỏi thân bài chưa trả lời. Viết lại bài cũ: các ý nhóm "Giữ" ở Bước 1 phải có chỗ trong outline. Không đặt heading tả cách nghiên cứu ("Cách chúng tôi lập danh sách", "đang lên Google", "đã gặp nhưng chưa đưa vào danh sách"; H1, SEO title viết cho người tìm mua, chốt 15/12/2026); cách chọn mẫu ghi ở `ghi_chu_viet.md` và phần C (file 1 mục 7.1, chốt 10/12/2026). Heading và dòng ghi chú viết điều người mua cần biết, không viết theo kiểu so với bài top.
   - **SEO title:** ba phương án theo Knowledge 9.4, mỗi phương án 50-60 ký tự và **một kiểu khác nhau** (không ghi giá cụ thể; ví dụ: chiều cao trần, số mẫu nếu bài liệt kê đủ số mẫu đó, câu hỏi chọn A hay B, nỗi lo khi mua). Phương án khuyên dùng đặt số 1, không chọn thì dùng số 1. Đọc title của các bài đang đứng top để viết khác và cụ thể hơn. Ghi đúng dạng, mỗi phương án một dòng: `- SEO title 1: <chữ> (61 ký tự)`, `- SEO title 2: ...`, `- SEO title 3: ...`.
   - **H1** cùng lời hứa với SEO title 1, không cần giống chữ; cũng không viết kiểu mục lục.
4. **Câu hỏi cho người dùng:** chỉ thông tin nội bộ HLB hoặc quyết định của người dùng (chốt 07/12/2026). Dữ liệu công khai (thông số hãng, mã tiêu chuẩn, khoảng giá thị trường, sản phẩm đang có trên website) thì tự tra ở bước này, không đưa vào câu hỏi. Mỗi câu 1-2 câu, đánh số để người dùng trả lời một lần. Không có thì ghi "Không có".
   - **Bài có nhiều yếu tố kỹ thuật** (Knowledge 9.9, 24/12/2026): thêm một câu hỏi xin xác nhận ý gắn tên kỹ sư Quốc Việt, ghi nguyên câu định viết và heading đặt, ví dụ "Kỹ sư Quốc Việt có khuyên như sau không: '<lời khuyên>' (đặt ở H2 <tên>)?". Chọn lời khuyên thực hành, không chọn số liệu của hãng.
5. **CTA:** 1-2 câu, khách gửi gì, nhận gì. Mọi bài đều có (người dùng chốt 28/10/2026).
6. **Ảnh** (người dùng chốt 15/12/2026: chọn ảnh ở bước outline). Quy tắc chung ở Knowledge 9.5, mục "Kế hoạch ảnh trong outline". Chỉ ghi chỗ có ảnh:
   - **Ảnh bài cũ dùng lại** (chỉ khi viết lại bài có ID): chạy `python tools/tao_anh.py anh-bai-cu <ID bài cũ>`, tải từng ảnh về xem bằng Read (`tao_anh.py tai <src> anh/Bai_<slug>/_goc/<tên>.jpg`). Bảng chỉ gồm ảnh dùng: media ID, link xem ảnh (`https://denlednhaxuongcaocap.com/?attachment_id=<ID>`), ảnh cho thấy gì, heading dùng. Ảnh bỏ chỉ ghi một dòng đếm ("Bỏ 6 ảnh cũ"); media ID và lý do bỏ ghi ở `ghi_chu_viet.md`. Lệnh `anh-bai-cu` báo "ĐÃ DÙNG Ở BÀI KHÁC" thì không chọn ảnh đó, trừ ảnh đúng mã sản phẩm. Ảnh cũ là cảnh không gian, lắp đặt chung thì ưu tiên đặt chỗ ảnh mới nguồn `ảnh Facebook hoặc khung video`; chỉ giữ ảnh cũ khi nó cho thấy điều hai nguồn này khó có, như công trình thật của HLB, chi tiết riêng (người dùng chốt 30/12/2026). Bài mới thì ghi "Bài mới, không có ảnh cũ".
   - **Model đèn:** chọn theo quy tắc luân phiên ở file 1 mục 5.3 (dòng ít bài dùng nhất mà vẫn khớp nội dung; số bài đã dùng in ở cuối kết quả `loc_san_pham.py`). Áp cho cả model làm ví dụ, gợi ý mua trong outline.
   - **Chỗ ảnh mới:** mỗi dòng một chỗ: heading, ảnh cần cho thấy gì, nguồn dự kiến (ảnh sản phẩm trên website HLB kèm model, ảnh trang hãng kèm tên hãng, ảnh Facebook hoặc khung video cho cảnh không gian, lắp đặt, sơ đồ Python; Python chỉ vẽ được biểu đồ, sơ đồ, nhãn thông số, cách đọc ký hiệu IP, Ex, không đặt chỗ ảnh bảng, 25/12/2026). Ảnh sản phẩm của hãng HLB không bán thì ghi rõ "hãng khác" để người dùng quyết dùng hay không. Chỗ chưa chắc có ảnh thật thì ghi "khó có ảnh thật" kèm lý do ngắn, không đặt chỗ ảnh mà biết trước chỉ vẽ được.
   - **Video** (nếu có, tối đa 1, Knowledge 9.8, 24/12/2026): link YouTube đã xem nội dung hoặc phụ đề, tên kênh, video cho thấy gì, heading đặt. Tìm bằng `python tools/anh_video.py tim "<từ khóa>"`. Không có video khớp thì bỏ dòng này.

**`ghi_chu_viet.md`** (cho agent viết, không lên bảng), tiêu đề mục dạng `## ...`:
- **Dữ liệu cần dùng:** bảng 3 cột **Số liệu** (thông số, giá sẽ đưa vào bài) | **Nguồn** (URL trang sản phẩm, website chính thức của hãng) | **Đúng cho** (cả dòng, hay chỉ một phiên bản, mã, mức điện áp, dòng chạy nào; người dùng chốt 22/12/2026). Dưới bảng ghi trang chưa đọc được.
- **Link** (theo file Knowledge, mục 9.3): **link nội bộ trong bài mới** 3-5 link tới trang khác trên denlednhaxuongcaocap.com, trong đó 1-3 link về trang danh mục sản phẩm, ưu tiên trang cùng cụm chủ đề, ghi anchor text và vị trí dự kiến; **link ngoài trong bài mới** 0-3, chỉ khi bài dẫn số liệu hoặc tiêu chuẩn cần nguồn; **link từ bài cũ về bài mới** 3-5 bài, ghi URL bài cũ, câu đặt link, anchor text.
- **Lưu ý khi viết:** điều kiện kỹ thuật cho từng heading (mã datasheet, "không quét được thì bỏ H3"), cách chọn mẫu.
- **Bài cũ** (khi có ID): ý bỏ chi tiết kèm lý do; ảnh cũ bỏ (media ID, lý do).
- **Chủ đề nên viết bài riêng:** các cụm bị tách, nếu có.

Báo xong thì dừng chờ duyệt. Người dùng có thể sửa outline, trả lời câu hỏi ở mục 4, hoặc yêu cầu lập lại.
