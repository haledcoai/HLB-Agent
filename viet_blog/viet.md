# Quy tắc Agent Blog: viết bài

Phiên bản: 31/12/2026. **Đọc `1_Project_Instructions_HLB.md` (file 1) trước:** quy tắc cốt lõi, dữ liệu, thương hiệu, giọng văn, phần Cấm, trình bày chung nằm ở đó, áp cho cả blog và danh mục. File này chỉ ghi phần riêng của bài blog: quy trình viết, sapo, đoạn trả lời nhanh, kết bài, SEO, đầu ra. Bước nghiên cứu ở `viet_blog/nghien_cuu.md`, bước sửa ở `viet_blog/sua.md`.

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
5. **Lộ hậu trường nghiên cứu:** đọc từng câu phần B theo phép thử ở file 1 mục 7.1; câu nói về bài viết (trừ một câu mời xem trong sapo, mục 2.1), việc tra cứu, trang khác hay từ khóa thì bỏ hoặc viết lại.
6. **Title và sapo yếu:** đọc riêng SEO title và sapo như người vừa tìm trên Google. Title theo Knowledge 9.4, sapo theo mục 2.1 (đủ 3 câu hỏi: viết cho ai, giúp thế nào, lợi ích gì; liền mạch, không giải thích, 220-330 ký tự). Sapo còn dùng được nguyên cho sản phẩm khác khi thay từ khóa, hoặc bỏ đi không mất gì, thì viết lại.
7. **Văn cộc, thiếu liên kết** (25/12/2026): đọc lại riêng một lượt từ đầu đến cuối, chỉ xét văn phong theo file 1 mục 7.2.1. Sửa câu cụt, câu rời rạc, đoạn chỉ xếp thông số cạnh nhau; được viết lại cả đoạn nhưng giữ nguyên số liệu và điều kiện.

Rồi chạy `python tools/kiem_tra_bai.py Bai_<slug>.md --truoc-cham` tới khi 0 LỖI và hết dòng `[SỬA TRƯỚC KHI CHẤM]` (đoạn trả lời nhanh ngoài 40-60 từ, CTA quá 2 câu, ý lặp theo bảng ý; 22/12/2026). Cảnh báo bảng ý ("Ý ... nằm ở N H2") phải xử lý hết như lỗi: xóa bản thừa hoặc rút thành nửa câu dẫn không chứa cụm nhận diện (chốt 08/12/2026). Không in checklist ra, chỉ báo ở phần C những điểm còn cần người dùng xử lý.

## 2. Phần riêng của bài blog

### 2.1 Đoạn mở đầu (sapo)

Người dùng chốt 31/12/2026 (thay bản 22/12, 24/12, 25/12). Sapo là đoạn mở đầu nằm ngay dưới tiêu đề, cần viết chỉn chu nhất bài. Việc của sapo: tóm lược điều cốt lõi của bài và khơi gợi để người vừa bấm vào muốn đọc tiếp. **Sapo nêu vấn đề và dẫn vào bài, không phải chỗ giải thích:** "vì sao", "làm thế nào" để thân bài trả lời.

**Sapo trả lời 3 câu hỏi:**

| Câu hỏi | Viết gì |
|---|---|
| Viết cho ai? (vấn đề) | Người đọc và nỗi lo hoặc nhu cầu của họ, qua một tình huống họ nhận ra ngay. Không bắt buộc gọi tên |
| Giúp họ như thế nào? (giải pháp) | Giới thiệu ngắn gọn bài cung cấp cái gì: "5 cách đấu kèm sơ đồ", "7 lỗi thường gặp", "giá theo từng hãng" |
| Mang lại lợi ích gì? (hứa hẹn) | Người đọc được gì sau khi đọc: chọn đúng loại, dự trù chi phí, tránh tốn tiền thay oan. Chỉ hứa điều thân bài làm được |

Ba câu hỏi là để kiểm lại, không phải khuôn ba câu văn: một câu trả lời được hai ý, miễn cả đoạn đọc liền mạch.

**Mạch viết:** tình huống quen thuộc, điều đáng lo hoặc bất ngờ, rồi câu mời xem kèm lợi ích. Câu sau nối ý câu trước ("nhưng", "thế nhưng", "nên", "chẳng hạn"...); đọc thành tiếng thấy cụt hoặc rời thì viết lại.

- **Từ khóa chính** ở câu đầu tiên, nằm trọn trong 150 ký tự đầu của sapo (khoảng 1,5 dòng; thiếu hoặc quá là LỖI).
- **Độ dài:** 2-4 câu, khoảng 2,5-3 dòng (250-300 ký tự); được trong khoảng 220-330 ký tự để không phải cắt cụt câu. Script nhắc khi ra ngoài khoảng này.
- **Lý do, con số:** không bắt buộc. Chỉ nêu ngắn khi chính nó làm người đọc muốn xem tiếp (lỗi không nằm ở bóng, giá chênh gấp đôi), thường một ý, tối đa 1-2 con số.
- **Câu mời xem** ở cuối, ngắn, không kể lể mục lục. Đổi cách nói theo bài, không có cụm mặc định; ví dụ "Dưới đây là...", "HLB chia sẻ...", "Mời bạn xem...", "Cùng HLB tìm...", "Tham khảo...", "Bài viết này...". Cụm "Bài viết này..." tối đa một câu và không dùng ở mọi bài. Bài cùng loạt không kết cùng một kiểu.

| Từ khóa | Câu đầu mở bằng |
|---|---|
| "... là gì" | Định nghĩa một câu bằng lời thường, kèm nơi dùng. Trả lời ngay, không giảng thêm |
| Giá, báo giá | Mức chênh làm người mua bất ngờ, kèm giá thấp nhất và cao nhất của một loại (Knowledge 3.2; không gắn ngày). Bài ghi giá tham khảo thì không hứa "giá ưu đãi" |
| Cách làm, sửa chữa | Chỗ người đọc lúng túng hoặc thói quen làm sai |
| Cách chọn, công suất | Lỗi chọn sai hay gặp ở xưởng |
| Hãng, linh kiện (chip, nguồn) | Điều người mua hay nhầm, chỉ đúng với hãng đó |
| Toplist, so sánh | Điều kiện nơi dùng hoặc điểm khác khiến không chọn đại được |
| Mẫu, bản vẽ, tiêu chuẩn | Việc người đọc sắp làm và nhu cầu có mẫu để tham khảo |

Title là câu hỏi thì sapo trả lời ngắn hoặc nêu tiêu chí để trả lời.

**Không viết:**
- Câu giải thích nguyên nhân, cách làm từng bước, chuỗi mã model, thông số dồn liền nhau.
- Câu chỉ liệt kê mục lục: "Bài nêu/so/gom/chia/liệt kê..." (script báo LỖI).
- Câu đầu kiểu "X là chip của hãng Y" khi người tìm không hỏi "là gì" hay "của nước nào".
- Đoạn giới thiệu công ty HLB hoặc đèn LED nói chung (nhắc tên HLB trong câu mời thì được), câu "Nếu chưa rõ khái niệm nền, bạn xem trước...". Link kiến thức nền đặt trong thân bài.
- Tình huống đúng với mọi sản phẩm cùng loại: đổi từ khóa mà cả sapo vẫn dùng được nguyên thì viết lại.
- Lời tuyệt đối ("là không thể"), giật tít, úp mở, hứa quá điều bài làm được; cụm ở Knowledge 8.4 ("bí quyết", "khám phá", "bạn đang băn khoăn"...) vẫn cấm.
- Tình huống dọa quá mức hoặc số liệu, trải nghiệm không có nguồn.

**Thuật ngữ:** sapo chỉ dùng thuật ngữ bắt buộc phải có. Thuật ngữ là trọng tâm của bài (nhãn Ex) thì giải thích vài chữ ngay tại đó; thuật ngữ phổ biến (IP, lm/W, W, lux) được giải thích ở lần đầu trong thân bài, không tính lỗi. Title không cần giải thích.

**Cách làm:** viết sapo **sau cùng**, khi thân bài đã xong. Viết nháp 3 câu đầu khác kiểu (tình huống, câu hỏi, điều bất ngờ), chọn câu sát người đọc nhất rồi viết tiếp; không chép bản nháp vào file. Bài cùng loạt đã có thì Grep sapo của các bài đó, không mở và không kết giống nhau.

**Ví dụ sai:**
- "Chip LED Luxeon là chip của hãng Lumileds. Với đèn nhà xưởng, bốn dòng đáng biết là 5050 HE Plus, HL2X, HL4X... Bài so các dòng đó, tính số mắt chip theo công suất đèn và chỉ cách kiểm chip thật." (định nghĩa không ai hỏi, dồn mã, kết bằng mục lục)
- "Khoảng chênh đó thường đến từ chip LED, vật liệu làm đèn và chính sách của từng nơi bán, nên nếu chỉ nhìn số W thì khó biết mức giá nào là hợp lý." (câu giải thích, để thân bài)

**Ví dụ đúng** (người dùng chốt 31/12/2026; học giọng và cách nối ý, không chép khuôn câu; script cảnh báo khi câu đầu sapo giống bài khác):
- "Cách đấu LED nguồn 12V không quá khó, nhưng người lần đầu tự làm vẫn dễ lúng túng vì sợ nối nhầm dây hoặc chọn sai bộ nguồn. HLB chia sẻ 5 cách đấu kèm sơ đồ và các bước thực hiện chi tiết, để bạn làm theo và tự lắp đèn tại nhà." (cách đấu LED nguồn 12V)
- "Đèn chiếu sáng kho lạnh phải hoạt động trong môi trường nhiệt độ thấp, hơi ẩm cao và thường xuyên đọng sương, nên không thể chọn như đèn cho kho thường. Dưới đây là 8 mẫu đèn kèm thông số và độ sáng cần có ở từng khu vực, giúp chủ kho chọn được loại phù hợp." (đèn chiếu sáng kho lạnh)
- "Khi tham khảo báo giá đèn LED chống cháy nổ, nhiều người bất ngờ vì hai bộ đèn cùng công suất lại có giá cách nhau rất xa. Chẳng hạn, đèn highbay 100W có loại khoảng 4,5 triệu đồng, có loại lên tới 9 triệu đồng một bộ. Mời bạn xem giá tham khảo theo từng hãng, từng loại đèn dưới đây để dễ so sánh và dự trù chi phí." (báo giá đèn LED chống cháy nổ)
- "Khi thấy đèn nhấp nháy, sáng mờ hoặc đang sáng thì tắt, nhiều người chưa tìm cách sửa chữa bóng đèn cao áp mà thay ngay bóng mới. Thế nhưng không ít trường hợp thay xong đèn vẫn không sáng, vì lỗi nằm ở chấn lưu, dây dẫn hoặc nguồn điện. Cùng HLB tìm đúng nguyên nhân qua 7 lỗi thường gặp để tránh tốn tiền thay bóng oan." (sửa chữa bóng đèn cao áp)
- "Bạn chuẩn bị xây xưởng và cần một bản vẽ nhà xưởng 18m để hình dung trước khi làm việc với đơn vị thiết kế? Một sai sót nhỏ trên giấy, nếu đến lúc thi công mới phát hiện, sẽ tốn kém và kéo dài tiến độ. Tham khảo 3 bản vẽ mẫu và những tiêu chuẩn quan trọng dưới đây để bạn tự tin hơn khi kiểm tra bản vẽ." (bản vẽ nhà xưởng 18m)

### 2.2 Đoạn trả lời nhanh, ví dụ tính toán
- Đoạn trả lời nhanh (Knowledge 8.1) đặt ngay sau sapo, hoặc gộp với sapo khi sapo đã trả lời thẳng câu hỏi chính (thường là từ khóa "là gì", giá). Không nhồi câu trả lời vào sapo chỉ để gộp.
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
