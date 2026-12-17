---
name: nguon-hang-chip
description: Cách kiểm nhanh thông số trang hãng chip LED (Bridgelux) khi chấm bài chip, lỗi hay gặp ở bảng dòng chip
metadata:
  type: reference
---

Bài chip LED (Bridgelux, 17/12/2026): WebFetch hay hết hạn mức; curl trang bridgelux.com về scratchpad rồi tách bảng `<tr>` bằng Python (-I, stdout utf-8) đọc đủ cột Gen, CCT, CRI, lm/W.
Lỗi hay gặp: dòng bảng ghi "Gen 9" lấy lm/W Gen 9 nhưng CRI, CCT của Gen 7-8 (Gen 9 chỉ CRI 80, 2700-5000K); min lm/W lệch vài đơn vị; ví dụ mã chip tự chế.
kiem_tra_bai.py xếp LM-80/TM-21 vào danh sách chứng nhận (CERTS) nên agent viết ghi LM80/TM21; chấp nhận khi đã giải thích lần đầu và không gán làm chứng nhận của đèn HLB (17/12/2026).
Trụ sở hãng (17/12/2026): bridgelux.com/contact ghi Fremont CA; lumileds.com/contact chỉ ghi "Operational Headquarters" Eindhoven (San Jose là nhà máy), không có Schiphol; Google/DuckDuckGo chặn WebFetch.
**How to apply:** bài chip nào cũng đối chiếu từng ô bảng theo thế hệ; [[loi-hay-gap-toplist]] cho bài toplist.
