import sys
sys.path.insert(0, "../../tools")
import mau_anh
fig = mau_anh.bieu_do_cot(["Chip", "Sau driver", "Sau quang học"], [193, 174, 157], "lm/W", "Hiệu suất giảm từ chip xuống bộ đèn", noi_bat=2)
mau_anh.luu(fig, ".", "so-do-chuoi-hieu-suat-tu-chip-193-lm-w-xuong-bo-den-157-lm-w.jpg")
