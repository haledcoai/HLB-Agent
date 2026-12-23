import os, sys
D=os.path.dirname(os.path.abspath(__file__)); G=os.path.join(D,"_goc")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(D)), "tools"))
from mau_anh import luoi_san_pham, luu
for ten,a in [("den-nha-xuong-180w-model-b3-180.jpg",["b3.jpg","b3-chip.jpg"]),("den-nha-xuong-180w-model-b11-180.jpg",["b11.jpg","b11-chip.jpg"]),("den-nha-xuong-180w-model-b2-180.jpg",["b2.jpg","b2-chip.jpg"])]:
    luu(luoi_san_pham([os.path.join(G,x) for x in a]), D, ten)
