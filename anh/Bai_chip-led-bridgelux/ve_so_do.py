"""Ve 2 so do cho bai chip-led-bridgelux (so lieu theo bai: 19.500 lm / 150W = 130 lm/W; MF 0,8 / 0,7 / 0,6).
Chay: python anh/Bai_chip-led-bridgelux/ve_so_do.py"""
import os, sys
OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(OUT)), "tools"))
from mau_anh import bang_so_sanh, bieu_do_cot, luu  # noqa: E402

if __name__ == "__main__":
    luu(bieu_do_cot(["Chip SMD 2835\n(đo ở 25 °C)", "Bộ đèn\n150W", "Xưởng sạch\n(MF 0,8)", "Bụi trung bình\n(MF 0,7)", "Bụi nhiều\n(MF 0,6)"],
                    [201, 130, 104, 91, 78], "lm/W", "lm/W giảm dần từ chip tới bộ đèn 150W và sau khi bám bụi", noi_bat=1),
        OUT, "so-do-lm-w-chip-va-bo-den-150w.jpg")
    luu(bang_so_sanh(["Tình huống", "Nên chọn", "Lý do"],
                     [["Xưởng nóng, cần phủ đều", "SMD", "Nhiều viên nhỏ dàn nhiệt đều"],
                      ["Trần cao, cần chiếu xa", "COB + thấu kính", "Nguồn sáng tập trung, chùm hẹp"],
                      ["Cần phân biệt màu", "CRI 80 trở lên", "Vero Gen 9, vài mã SMD 5050"],
                      ["Bụi, nước nhiều", "Chọn theo cấp IP", "Chip không quyết định độ kín"]],
                     "Chọn loại chip theo tình huống trong xưởng", cot_dau_rong=0.34),
        OUT, "bang-chon-loai-chip-theo-moi-truong-xuong.jpg")
