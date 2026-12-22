import sys
sys.path.insert(0,"tools")
import mau_anh as m
G="anh/DM_den-led-nha-xuong-120w/_goc/"
O="anh/DM_den-led-nha-xuong-120w"
for ten,a in [("den-led-nha-xuong-120w-b3-120-chieu-cao-tran.jpg",["b3a","b3chip"]),
              ("den-led-highbay-120w-b11-120-so-sanh-dong-den.jpg",["b11a","b11chip"]),
              ("den-led-nha-xuong-120w-b1-120-bang-gia.jpg",["b1a","b1chip"])]:
    m.luu(m.luoi_san_pham([G+x+".jpg" for x in a]),O,ten)
