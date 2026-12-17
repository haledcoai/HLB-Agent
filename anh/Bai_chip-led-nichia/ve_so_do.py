"""Ve so do va ghep anh san pham that cho Bai_chip-led-nichia.md"""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import mau_anh as m  # noqa: E402
TM = os.path.dirname(os.path.abspath(__file__))
G = os.path.join(TM, "_goc")

def mot_sp(anh, ten):
    fig = m.hinh(4.4)
    ax, h = m._truc_nen(fig)
    im = m._cat_vien_trang(m._lam_trang_nen(m._doc_anh(anh)), 0.03)
    m._dat_anh(fig, im, 0.3, 0.3, m.RONG_IN - 0.6, h - 0.6, vua=True)
    m.luu(fig, TM, ten)

if __name__ == "__main__":
    m.luu(m.bieu_do_cot(["Chip dòng 757", "Chip dòng 19", "Cả bộ đèn"], [230, 189, 130], "lm/W",
          "Hiệu suất chip và hiệu suất cả bộ đèn", noi_bat=2), TM, "so-do-hieu-suat-chip-nichia-va-den-nha-xuong.jpg")
    mot_sp(os.path.join(G, "b1.jpg"), "b1-100-den-led-nha-xuong-anh-san-pham.jpg")
    mot_sp(os.path.join(G, "bufo.jpg"), "bufo1-100-den-led-nha-xuong-dia-bay-anh-san-pham.jpg")
