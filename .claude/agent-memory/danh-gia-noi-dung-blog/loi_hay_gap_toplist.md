---
name: loi-hay-gap-toplist
description: Lỗi hay sót ở bài toplist đèn chống cháy nổ khi chấm (G10, lặp "đối chiếu giấy chứng nhận", kết bài xếp sai loại đèn)
metadata:
  type: feedback
---

Bài toplist đèn chống cháy nổ (20W, 16/12/2026) sau khi sửa vẫn còn: câu quy trình kiểu "số thứ tự không phải xếp hạng", "bài không nêu giá", tham chiếu "Knowledge" trong phần B; vế "với điều kiện nhãn Ex khớp vùng nguy hiểm" lặp ở mọi mục; kết bài gom đèn trọn bộ đui E27 (Paragon, Thiên Lộc) vào nhóm "bulb thay nguồn sáng".
**Why:** agent viết sửa theo danh sách lỗi cũ, ít rà lại toàn bài theo file 1 mục 7.1.
**How to apply:** khi chấm toplist, grep "trang", "hãng công bố", "Knowledge", "theo danh sách" trong phần B; đối chiếu kết bài với mô tả từng mục. Nguồn hãng (rangdong, hasoco, anlacphat, denledthienloc, zalaa) WebFetch đọc được; serp lưu sẵn trong nghien_cuu/<bài>/serp/.
Bài 0.6m (16/12/2026, vòng 2): sửa G10 vẫn sót cụm "trong cùng một mô tả", "ở bảng thông số" (cả trong ô bảng); haledco.com, hasoco.vn, diennuocquocdung.com WebFetch được. cham_chung.md đang cũ (script báo) nhưng vòng 2 chỉ cần cham_blog.md.
Bài đèn sạc chống nổ (24/12/2026): ledlenser.co.uk, fenixlight.com, nitecore.com, streamlight.com, paragon.com.vn WebFetch được (ledlenser.com 403, RS 503); PDF hướng dẫn Ledlenser curl + pypdf (python -I bỏ PYTHONIOENCODING, dùng sys.stdout.reconfigure). Lỗi gặp: bảng Zone ghi theo nhãn (1, 21) cho hãng này nhưng (1, 2, 21, 22) cho hãng kia; cột thời gian chạy trộn mức cao và "tối đa" mức thấp; agent viết ghi "IP theo hãng" mà chưa đọc trang hãng.
Vòng 2 đèn sạc chống nổ: lỗi do chính gợi ý vòng 1 (câu DIALux thiếu "khi khách gửi kích thước và độ rọi", Knowledge dòng 27); gợi ý bỏ câu lặp ở FAQ phải kèm câu trả lời thẳng thay thế; in đậm thêm có thể làm lặp cụm.
Bài đèn khẩn cấp chống nổ (24/12/2026): datasheet R. Stahl curl được dù trang 403 (pypdf cần cygpath -w). Lỗi gặp: nhãn "BT6" (IIB) nhưng bài chép nhóm IIA-IIC từ mô tả; sapo áp khoảng giờ sáng cho mẫu không có số; "20% light output" dịch thành công suất. Câu dẫn cuối H2 được phép (file 1 dòng 118, 163), không bắt G10.
Bài đèn cao áp chống nổ (25/12/2026): Athaco HBCN150W-SMD, ATCN150W là IP54, Exd II BT4, chưa VAT (bài ghi IP65 "mức chung hãng"); "cấp T thấp nhất/giảm" dễ ngược chiều số T; IEC 60079-10-1 chỉ cho khí. signify.com/global/prof/... URL sản phẩm SON-T đọc được, HPI Plus 404. So chéo bài highbay chống nổ khi gặp giá, IP hãng khác.
Bài huỳnh quang chống nổ (25/12/2026): sapo "trượt mục nào thì thay cả bộ" trái thân bài (sửa theo hãng); kết bài nói chắc hơn phép tính hoàn vốn; title cùng khuôn "giữ ... hay thay LED?" với bài cao áp. CN.138.2024 curl + pypdf đọc được (cygpath -w); haledco.com TL3, epa.gov WebFetch được.
Bài bóng LED chống nổ (25/12/2026, viết lại từ bài 20W đã ĐẠT): lỗi cũ được mang sang. Zalaa ZXCC-Buld-E27 là bộ đèn có thân, chụp, lồng thép chứ không phải bulb rời; Paragon BCD200 cho bóng tới 200W; Rạng Đông CN01 Ra ≥82, không có nhãn Ex. Bài viết lại thì mở lại nguồn, không tin bản đã duyệt. Câu dẫn cuối H2 đặt sau câu chốt ý không tính G10. Vòng 2: agent sửa bác bỏ "Zalaa không nói bóng thay được" là sai, trang ghi "thay thế bóng LED bên trong" (Invoke-WebRequest + bỏ thẻ HTML đọc được); luôn mở lại nguồn khi agent sửa bác bỏ.
Bài máng đèn (24/12/2026): catalogue MPE 2026 PDF 155 MB curl tải được, pypdf đọc theo trang; datasheet Signify cần PYTHONIOENCODING=utf-8. Lỗi gặp: suy "không bóng" từ giá rẻ (Duhal), câu dẫn cấu trúc bài "phần sau đi từng mẫu" (G10), IP40 tối thiểu nhưng gợi ý mẫu IP20.
Bài bóng LED chống nổ, chấm lại văn phong (25/12/2026): bài chỉ sửa một số đoạn thì đoạn cũ lệch đoạn mới (dồn sáng và tỏa sáng, góc chiếu 120 độ); lời "hỏi hãng" thì mở trang hãng xem số đã công bố chưa (Rạng Đông ghi dòng vào 0,23 A).
