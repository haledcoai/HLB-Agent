import sys; sys.path.insert(0,"tools")
import mau_anh as m
G="anh/DM_den-led-nha-xuong-50w/_goc/"; O="anh/DM_den-led-nha-xuong-50w"
for ten,(a,b) in {"den-led-cong-nghiep-b7-50-cho-xuong-tran-thap.jpg":("b7","b7b"),
 "den-dien-quang-bdq-ledbu10-50-so-sanh-dong-den.jpg":("dq","dqb"),
 "den-led-nha-xuong-b3-50-bao-gia-theo-so-luong.jpg":("b3","b3b"),
 "den-led-nha-xuong-bufo1-50-ip54-khu-vuc-bui.jpg":("bufo","bufob")}.items():
    fig=m.luoi_san_pham([G+a+".jpg",G+b+".jpg"])
    m.luu(fig,O,ten)
