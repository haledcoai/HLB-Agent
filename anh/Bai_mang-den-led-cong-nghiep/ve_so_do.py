import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
import mau_anh as m
OUT = os.path.dirname(os.path.abspath(__file__))
G = os.path.join(OUT, "_goc")
# Ghép 3 ảnh sản phẩm thật: máng MCN-120, bộ máng MLT-220, batten BN012
fig = m.luoi_san_pham([os.path.join(OUT, "mang-den-cong-nghiep-mpe-mcn-120.jpg"), os.path.join(OUT, "bo-mang-led-tube-nhom-mpe-mlt-220.jpg"), os.path.join(OUT, "den-batten-philips-bn012c-led20.jpg")], so_cot=1, khung=True)
m.luu(fig, OUT, "so-do-ba-kieu-mang-den-led.jpg")
