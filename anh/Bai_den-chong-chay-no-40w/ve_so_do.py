import os,sys
ROOT=os.getcwd(); sys.path.insert(0,os.path.join(ROOT,"tools"))
import mau_anh as m
D="anh/Bai_den-chong-chay-no-40w"; G=D+"/_goc"
fig=m.luoi_san_pham([G+"/rd.jpg",G+"/hl1.jpg"],so_cot=2)
m.luu(fig,D,"bo-den-tuyp-dai-va-den-tron-dat-canh-nhau.jpg")
fig=m.luoi_bo_tri(8,6,3,1,"Ba bộ đèn 40W trong phòng 6 x 8 m")
m.luu(fig,D,"so-do-3-bo-tuyp-song-song-phong-6x8m.jpg")
