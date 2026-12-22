import sys; sys.path.insert(0,'tools')
import mau_anh as m
g='anh/DM_den-led-nha-xuong-100w/_goc/'
OUT='anh/DM_den-led-nha-xuong-100w'
for f,a in [('den-led-b6-100-trong-bang-so-sanh-100w.jpg',['b6','b6c']),('den-led-highbay-b9-100-dang-ban.jpg',['b9','b9a']),('den-led-nha-xuong-bufo1-100-trong-danh-muc-100w.jpg',['bufo','bf'])]:
    fig=m.luoi_san_pham([g+x+'.jpg' for x in a])
    m.luu(fig,OUT,f)
