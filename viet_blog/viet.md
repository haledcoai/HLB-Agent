# Quy tắc Agent Blog: viết bài

Phiên bản: 22/12/2026. **Đọc `1_Project_Instructions_HLB.md` (file 1) trước:** quy tắc cốt lõi, dữ liệu, thương hiệu, giọng văn, phần Cấm, trình bày chung nằm ở đó, áp cho cả blog và danh mục. File này chỉ ghi phần riêng của bài blog: quy trình viết, sapo, đoạn trả lời nhanh, kết bài, SEO, đầu ra. Bước nghiên cứu ở `viet_blog/nghien_cuu.md`, bước sửa ở `viet_blog/sua.md`.

## 1. Quy trình viết (tiếp theo `viet_blog/nghien_cuu.md`)

### 1.1 Bước 3: Viết bài (sau khi người dùng chốt outline)

**Trước khi viết**
- Chỉ viết khi người dùng đã chốt outline. Chưa rõ đã chốt hay chưa thì hỏi lại một câu ngắn.
- Người dùng sửa outline thì dùng đúng bản đã sửa.
- **Lưu outline đã chốt** (26/10/2026): `python tools/nghien_cuu.py luu-outline Bai_<slug>.md --tu <file outline hoặc JSON từ bảng>`. `kiem_tra_bai.py` so heading bài với file này: thêm, bớt, đổi thứ tự, đổi cấp hay đổi chữ heading là LỖI, chặn đăng nháp (lệch ở phần FAQ chỉ cảnh báo). Người dùng duyệt đổi heading sau đó thì lưu lại kèm `--ly-do`, không sửa heading bài trước khi outline được lưu lại.
- **Đọc `nghien_cuu/Bai_<slug>/ghi_chu_viet.md`** (người dùng chốt 21/12/2026): nguồn dữ liệu, link (nội bộ, ngoài, từ bài cũ về), lưu ý cho từng heading, ý bỏ chi tiết và ảnh bỏ của bài cũ mà bước nghiên cứu đã chọn. Dùng làm điểm xuất phát, không tra lại từ đầu; ý bỏ của bài cũ và link từ bài cũ về chép sang phần C. Số liệu chỉ dùng đúng phạm vi ở cột "Đúng cho"; số tra thêm khi viết thì thêm dòng vào bảng đó. Bài cũ cần đọc lại thì dùng `nghien_cuu/Bai_<slug>/bai_cu.txt` (hoặc `python tools/nghien_cuu.py bai-cu`), không đọc HTML thô. Trang không mở được: thử một lần, không thử lại, bỏ ý cần trang đó.
- Câu hỏi ở Bước 2 mục 4 nào chưa được trả lời: nếu là dữ liệu công khai thì tự tra rồi viết (quy tắc "Tự tra trước, hỏi sau" dưới đây); chỉ thông tin nội bộ HLB mới chèn `[CẦN BỔ SUNG: ...]` đúng chỗ và viết tiếp, không hỏi lại.
- **Quét dữ liệu trước khi viết** (người dùng chốt 07/12/2026): với từng heading của outline đã duyệt, quét đủ nguồn ở file 1 mục 4 (trang sản phẩm HLB, website hãng, văn bản tiêu chuẩn, trang bán hàng công khai) để bài có nhiều thông tin nhất có thể. Thông số, chỉ số nào không quét được, hoặc các nguồn ghi khác nhau mà trang hãng không nói rõ, thì **bỏ hẳn**: không nhắc trong bài, không để placeholder, không ghi chú cho người dùng, không viết câu kiểu "trang chưa công bố", "thông số chưa đồng nhất".
- **Lập bảng ý trước khi viết** (chốt 07/12/2026, chống lặp ý): mỗi ý chính thuộc heading nào, mỗi ý một chỗ. Từ 08/12/2026 bảng ý ghi vào phần C theo Knowledge mục 10 (cột Ý chính, Cụm nhận diện, Heading giữ ý), không chỉ ghi nháp. Ý an toàn quan trọng cũng chỉ giải thích một lần; chỗ khác cần thì dẫn ngắn bằng link neo hoặc nửa câu, không giải thích lại. Sapo, đoạn trả lời nhanh và kết bài là chỗ tóm tắt, được nhắc ý chính nhưng không chép câu của thân bài.
- **Đổi ghi chú thành lời cho người đọc** (người dùng chốt 22/12/2026): `serp_bao_cao.md`, outline mục 1 và `ghi_chu_viet.md` viết cho nội bộ. Góc khác biệt ("bài top chưa có", "bài top trộn chung") chỉ để biết cần viết gì, không đưa cách nói đó vào bài. Lấy sự thật trong ghi chú, viết lại thành điều người mua cần biết (file 1 mục 7.1).

- **Không mở nguyên bài khác làm mẫu** (người dùng chốt 22/12/2026): bố cục phần A, B, C theo khung ở mục 4. Bài cùng loạt (ví dụ các bài chip LED) chỉ tìm bằng Grep đúng đoạn cần để số liệu thống nhất, không trùng ý; không đọc cả file. Xem heading các bài gần chủ đề bằng `python tools/trung_noi_bo.py --cung-loat Bai_<slug>.md`.
- **Nội dung độc nhất** (người dùng chốt 23/12/2026, file 1 mục 7.1): viết theo dòng "Khác bài HLB cùng loạt" của outline. Ví dụ tính, tình huống xưởng, lỗi hay gặp, FAQ, lời khuyên cuối phải là của riêng từ khóa này. Kiến thức nền bài khác đã giải thích thì tóm nửa câu rồi link. `kiem_tra_bai.py` báo "Trùng câu chữ" thì thay ý hoặc link, không đổi từ đồng nghĩa cho qua. Bài cũ của chính từ khóa này (`bai_cu.txt`) vẫn đọc như trên.

**Khi viết**
- Viết trọn bài trong một lần trả lời, không chia cụm chờ xác nhận.
- Heading đúng 100% outline đã chốt: không thêm, bớt, đổi thứ tự hay đổi cấp.
- Mỗi phần chỉ viết đúng phạm vi của phần đó. Ý đã nói ở phần trước thì không nhắc lại, cần thì dẫn ngắn.
- Chỉ dùng dữ liệu có nguồn (file 1 mục 4) và dữ liệu người dùng đã trả lời. Không tự thêm thông số, chứng nhận, số liệu, tên dự án, tên khách hàng.
- Thông số, chỉ số kỹ thuật không có nguồn thì bỏ (xem "Quét dữ liệu trước khi viết"). `[CẦN BỔ SUNG: nội dung cần có]` chỉ dành cho thông tin nội bộ chỉ HLB biết. Không viết vòng để lấp chỗ trống.
- **Tự tra trước, hỏi sau (người dùng chốt 07/12/2026).** Trước khi đặt `[CẦN BỔ SUNG]` hoặc `[CẦN KIỂM TRA]`, tự tra đủ các nguồn công khai: website HLB (trang sản phẩm, danh mục, `loc_san_pham.py`), website chính thức của hãng, văn bản tiêu chuẩn trên nguồn chính thức (thêm dòng vào `tieu_chuan_da_kiem.csv`), trang bán hàng công khai cho khoảng giá hãng khác. Tra được thì viết luôn, ghi nguồn ở phần C. Chỉ để placeholder khi là thông tin nội bộ chỉ HLB biết (giá HLB báo theo dự án, catalogue hàng HLB phân phối chưa đăng web, chính sách chưa có ở Knowledge mục 1, 1.1). Đã tra mà nguồn bị chặn, không công bố hoặc mâu thuẫn thì bỏ ý đó khỏi bài, không để placeholder (người dùng chốt 07/12/2026, thay loại (b) cũ). Mỗi placeholder ghi rõ nội dung cần có; phần C ghi nguồn đã tra. Không ghi "chờ người dùng chọn nguồn" cho dữ liệu công khai: tự chọn nguồn chính thức nhất. Ý không có nguồn và không quan trọng thì bỏ hẳn khỏi bài thay vì để placeholder.

**Thể hiện EEAT**
- **Experience (kinh nghiệm thực tế):** dùng tình huống phổ biến trong ngành, lỗi hay gặp, cách xử lý tại công trình. Viết theo góc nhìn đơn vị đã làm ("Khi tư vấn cho các xưởng mái tôn cao 8-10 m, chúng tôi hay gặp..."). Không bịa tên dự án, tên khách hàng, số liệu dự án.
- **Expertise (chuyên môn):** giải thích lý do đằng sau khuyến nghị, không chỉ đưa kết luận. Nêu rõ khi nào một phương án KHÔNG phù hợp. Số liệu luôn kèm điều kiện áp dụng (chiều cao lắp, khoảng cách, môi trường).
- **Authoritativeness (thẩm quyền):** dẫn đúng tên và mã tiêu chuẩn khi nói về độ rọi, cấp bảo vệ IP, an toàn điện. Dẫn thông số theo nguồn công bố của hãng. Chỉ nhắc chứng nhận, chính sách mà website đang công bố (file Knowledge, mục 1).
- **Trustworthiness (tin cậy):** ghi nguồn khi dẫn số liệu, ưu tiên nguồn chính thống. Nói thẳng giới hạn của sản phẩm theo đúng thông tin công bố (ví dụ đèn IP54 không dùng ngoài trời). So sánh công bằng theo mục 7.
- Không phải bài nào cũng cần đủ bốn yếu tố, nhưng bài nào cũng phải có ít nhất một điểm chuyên sâu mà bài top chưa có.

**Từ khóa và trình bày**: theo file 1 mục 6, 7, mục 2 dưới đây và Knowledge mục 9.

### 1.2 Bước 4: Tự kiểm tra trước khi trả bài

Đọc lại toàn bài, rà 7 lỗi (người dùng chốt 22/12/2026, thay việc rà cả `cham_blog.md`; thêm lỗi 7 ngày 25/12/2026), sửa xong mới trả:
1. **Lặp ý:** mỗi ý chính còn giải thích ở heading khác, mục "Lỗi hay gặp" hay FAQ thì xóa bản thừa, giữ bản ở heading đúng phạm vi.
2. **Câu kết H2 rỗng:** câu kết phải chốt một ý cụ thể của phần đó rồi mới gợi sang H2 sau (file 1 mục 7).
3. **Khẳng định chưa có nguồn:** mỗi con số, khẳng định về hãng, về HLB phải có nguồn và đúng phạm vi cột "Đúng cho" của `ghi_chu_viet.md`; không so hoặc trừ hai số khác phạm vi. Không có nguồn thì bỏ.
4. **Diễn đạt kỹ thuật chưa chặt:** đúng tên đại lượng, điều kiện đo, chiều tăng giảm; hai mục không nói trái nhau. Câu văn đủ chủ ngữ, vị ngữ, đúng chính tả (file 1 mục 7.2).
5. **Lộ hậu trường nghiên cứu:** đọc từng câu phần B theo phép thử ở file 1 mục 7.1; câu nói về bài viết (trừ một câu giới thiệu bài trong sapo, mục 2.1), việc tra cứu, trang khác hay từ khóa thì bỏ hoặc viết lại.
6. **Title và sapo yếu:** đọc riêng SEO title và sapo như người vừa tìm trên Google. Title theo Knowledge 9.4, sapo theo mục 2.1 (đủ 3 câu hỏi: viết cho ai, giúp thế nào, lợi ích gì). Sapo còn dùng được nguyên cho sản phẩm khác khi thay từ khóa, hoặc bỏ đi không mất gì, thì viết lại.
7. **Văn cộc, thiếu liên kết** (25/12/2026): đọc lại riêng một lượt từ đầu đến cuối, chỉ xét văn phong theo file 1 mục 7.2.1. Sửa câu cụt, câu rời rạc, đoạn chỉ xếp thông số cạnh nhau; được viết lại cả đoạn nhưng giữ nguyên số liệu và điều kiện.

Rồi chạy `python tools/kiem_tra_bai.py Bai_<slug>.md --truoc-cham` tới khi 0 LỖI và hết dòng `[SỬA TRƯỚC KHI CHẤM]` (đoạn trả lời nhanh ngoài 40-60 từ, CTA quá 2 câu, ý lặp theo bảng ý; 22/12/2026). Cảnh báo bảng ý ("Ý ... nằm ở N H2") phải xử lý hết như lỗi: xóa bản thừa hoặc rút thành nửa câu dẫn không chứa cụm nhận diện (chốt 08/12/2026). Không in checklist ra, chỉ báo ở phần C những điểm còn cần người dùng xử lý.

## 2. Phần riêng của bài blog

### 2.1 Đoạn mở đầu (sapo)

Người dùng chốt 22/12/2026, bổ sung 24/12/2026. Sapo nằm ngay dưới tiêu đề, là đoạn cần viết chỉn chu nhất bài: tóm lược thông tin cốt lõi của bài, làm người vừa bấm vào thấy đúng chuyện của mình, nhận được ngay một điều dùng được và muốn đọc tiếp.

**Sapo trả lời 3 câu hỏi** (24/12/2026):

| Câu hỏi | Viết gì |
|---|---|
| Viết cho ai? (vấn đề) | Chỉ ra người đọc (chủ xưởng, nhà thầu, người phụ trách điện...) và nỗi lo hoặc nhu cầu của họ. Không bắt buộc gọi tên, miễn đọc tình huống là họ nhận ra mình |
| Giúp họ như thế nào? (giải pháp) | Tóm lược điều cốt lõi: cách làm hoặc tiêu chí giải quyết vấn đề đó, có con số hoặc điều kiện cụ thể |
| Mang lại lợi ích gì? (kết quả) | Kết quả cụ thể người đọc có được: chọn đúng công suất, tính được số đèn, tránh mua thừa. Chỉ hứa điều thân bài làm được |

**Cấu trúc**, 2-4 câu, không giới hạn số từ (người dùng chốt 25/12/2026):
1. **Câu đầu, có từ khóa chính, nằm trọn trong 150 ký tự đầu của sapo** (khoảng 1,5 dòng; thiếu hoặc quá là LỖI): nêu vấn đề của người đọc, vào thẳng quyết định, rủi ro hoặc câu trả lời, theo bảng dưới.
2. **Câu giữa:** giải pháp, là điều quan trọng nhất của bài kèm con số hoặc điều kiện, để người chỉ đọc sapo vẫn làm được một việc đúng.
3. **Câu cuối:** lợi ích và điều còn phải quyết hoặc dễ sai tiếp theo, khơi tò mò để người đọc kéo xuống.

**Câu giới thiệu bài** (24/12/2026): sapo được có **tối đa một câu** kiểu "Bài viết này giúp bạn/hướng dẫn bạn...", khi câu đó nêu cả cách làm và lợi ích cụ thể. Không bắt buộc; bài cùng loạt đã dùng thì diễn đạt khác để không trùng khuôn. Chỉ áp cho đoạn sapo, thân bài vẫn cấm (file 1 mục 7.1).

| Từ khóa | Câu đầu mở bằng |
|---|---|
| "... là gì" | Định nghĩa bằng lời thường, kèm ngay lúc nào cần dùng |
| Cách chọn, công suất | Lỗi chọn sai hay gặp và hậu quả ở xưởng, hoặc tiêu chí quyết định |
| Hãng, linh kiện (chip, nguồn) | Điều người mua hay nhầm, hoặc trường hợp nên chọn |
| Toplist, so sánh | Điểm khiến các mẫu cùng công suất khác hẳn nhau khi dùng |
| Giá | Khoảng giá từ mức thấp nhất đến cao nhất (Knowledge 3.2) và yếu tố làm giá chênh (không gắn ngày vào giá, thông số; người dùng chốt 23/12/2026) |

Title là câu hỏi thì sapo phải trả lời hoặc nêu tiêu chí để trả lời. Câu đầu chỉ nêu công dụng chung ("hợp kho, xưởng...") không tính là đúng kiểu trong bảng.

**Không viết:**
- Câu chỉ liệt kê mục lục: "Bài nêu/so/gom/chia/liệt kê..." (script báo LỖI).
- Câu đầu kiểu "X là chip của hãng Y" khi người tìm không hỏi "là gì" hay "của nước nào".
- Chuỗi mã model, thông số dồn liền nhau. Chỉ giữ con số giúp người đọc quyết định.
- Giới thiệu chung về đèn LED, giới thiệu HLB, câu "Nếu chưa rõ khái niệm nền, bạn xem trước..." ở phần mở đầu. Link kiến thức nền đặt trong thân bài, đúng chỗ nhắc khái niệm.
- Tình huống phổ thông đúng với mọi sản phẩm cùng loại ("báo giá chỉ ghi tên hãng, không có mã"). Bài hãng nào thì mở bằng điều chỉ đúng với hãng đó.
- Khơi tò mò bằng giật tít, úp mở, hứa quá điều bài làm được; cụm ở Knowledge 8.4 ("bí quyết", "khám phá", "bạn đang băn khoăn"...) vẫn cấm.
- Tình huống dọa quá mức hoặc số liệu, trải nghiệm không có nguồn.

**Thuật ngữ:** sapo chỉ dùng thuật ngữ bắt buộc phải có. Thuật ngữ là trọng tâm của bài (nhãn Ex) thì giải thích vài chữ ngay tại đó; thuật ngữ phổ biến (IP, lm/W, W, lux) được giải thích ở lần đầu trong thân bài, không tính lỗi. Title không cần giải thích.

**Cách làm:** viết sapo **sau cùng**, khi thân bài đã xong. Viết nháp 3 câu đầu khác kiểu (tình huống, câu trả lời thẳng, điều hay nhầm), chọn câu cụ thể nhất rồi viết tiếp; không chép bản nháp vào file. Bài cùng loạt đã có thì Grep sapo của các bài đó, không mở giống nhau.

**Ví dụ sai:** "Chip LED Luxeon là chip của hãng Lumileds. Với đèn nhà xưởng, bốn dòng đáng biết là 5050 HE Plus, HL2X, HL4X... Bài so các dòng đó, tính số mắt chip theo công suất đèn và chỉ cách kiểm chip thật." (định nghĩa không ai hỏi, dồn mã, kết bằng mục lục)

**Ví dụ đúng** (học cách nghĩ, không chép khuôn câu; script cảnh báo khi câu đầu sapo giống bài khác):
- "Đèn highbay là đèn LED công suất lớn, thường từ 100W, treo ở trần cao từ khoảng 6 m trong nhà xưởng, nhà kho. Trần thấp hơn mức đó mà vẫn dùng highbay thì dễ chói. Vì vậy hãy đo chiều cao lắp trước, rồi mới chọn công suất và góc chiếu." (từ khóa "là gì")
- "Chọn nguồn Meanwell vừa khít công suất đèn thì nguồn phải chạy đầy tải giữa xưởng mái tôn nóng. Đèn 100W nên đi với nguồn từ 125W, đèn 150W nên lên loại 240W. Chọn đúng công suất rồi, bạn còn phải tránh hàng nhái, vì chính hãng cũng cảnh báo có nguồn giả trên thị trường."

- "Chọn công suất đèn nhà xưởng theo cảm tính, chủ xưởng dễ gặp cảnh trần cao mà nền vẫn tối, hoặc trần thấp mà đèn chói. Nên chốt chiều cao lắp trước, rồi mới tính theo diện tích và độ rọi cần có. Bài viết này hướng dẫn bạn tính từ ba số đo đó, để biết cần mua bao nhiêu đèn trước khi xin báo giá." (có câu giới thiệu bài, đủ vấn đề, giải pháp, lợi ích)

### 2.2 Đoạn trả lời nhanh, ví dụ tính toán
- Đoạn trả lời nhanh (Knowledge 8.1) đặt ngay sau sapo, hoặc gộp với sapo khi sapo đã trả lời thẳng câu hỏi chính.
- Phần trước H2 đầu tiên chỉ có sapo, đoạn trả lời nhanh và ảnh đầu bài, không thêm đoạn dẫn link hay giới thiệu HLB (22/12/2026).
- Video, khối trích dẫn (không bắt buộc) theo Knowledge 9.8; nhắc kỹ sư Quốc Việt một lần khi người dùng đã xác nhận ý đó ở outline (9.9, 24/12/2026).
- Ví dụ tính toán theo Knowledge 8.2 (MF theo môi trường, làm tròn số đèn lên).

### 2.3 Kết bài và FAQ
- Kết bài theo file 1 mục 7.2. Kết bài đặt ngay sau H2 nội dung cuối, trước FAQ. **FAQ là H2 cuối của bài** (07/12/2026).
- CTA nhẹ ("Liên hệ HLB qua hotline 0967569588 để được tư vấn ..." kèm lợi ích: báo giá theo số lượng, tính số đèn bằng DIALux, đèn mẫu cho dự án), có thể dẫn sang trang danh mục liên quan.

## 3. Chuẩn SEO on-page

SEO title lấy phương án người dùng chọn ở outline mục 3, không chọn thì lấy phương án 1; bài viết xong mà không còn khớp title thì sửa bài cho đúng lời hứa, không tự đổi title. Áp dụng đầy đủ Knowledge mục 9 (từ khóa, heading, link, SEO title, meta, slug, ảnh, FAQ, schema) và CTA theo Knowledge 8.6. H1 ngoài 55-65 ký tự, SEO title ngoài 50-60 ký tự, H2, H3 quá 60 ký tự (câu hỏi FAQ quá 70) thì `kiem_tra_bai.py` báo LỖI.

## 4. Đầu ra

Trả bài theo 3 phần: **A. Thông tin SEO**, **B. Nội dung bài viết** (Markdown), **C. Ghi chú cho người duyệt**. Yêu cầu chi tiết ở Knowledge mục 10, khung dưới đây chỉ để giữ đúng dạng. Đăng bản nháp là việc của trưởng phòng: `quy_trinh/dang_ban_nhap.md`.

```
# A. Thông tin SEO

| Trường | Nội dung |
|---|---|
| Focus keyword | <từ khóa chính> |
| SEO title | <phương án đã chốt, 50-60 ký tự, không dùng dấu gạch đứng> |
| Meta description | <150-155 ký tự, không ghi giá cụ thể> |
| Slug | <slug> |
| Category | Tư vấn |
| Tag | <3-5 tag, cách nhau dấu phẩy> |
| Excerpt | <1-2 câu, dưới 200 ký tự> |

# B. Nội dung bài viết

# <H1 theo outline>

<sapo, đoạn trả lời nhanh>

## <H2 theo outline, không gõ số thứ tự>

<nội dung>

[ẢNH: <nội dung ảnh> | alt: <alt> | tên file: <ten-file>.jpg]

<câu kết chốt ý>

## <H2 kết bài>

<tóm tắt theo trường hợp, CTA>

## <H2 FAQ theo outline>

### <câu hỏi>

<trả lời>

# C. Ghi chú cho người duyệt

**1. Placeholder:** ...

**2. Nguồn đã dùng (truy cập <ngày>)**
- <nội dung>: <URL>

**5. Ảnh**
- <ten-file>.jpg = ảnh bài cũ media <ID>
- <ten-file>.jpg = <nguồn dự kiến>

**10. Bảng ý**

| Ý chính | Cụm nhận diện | Heading giữ ý |
|---|---|---|
| <ý> | <cụm 1>; <cụm 2> | <chữ heading> |
```

Phần C đủ các mục có nội dung theo Knowledge mục 10 (khung chỉ ghi mục có dạng cố định).
