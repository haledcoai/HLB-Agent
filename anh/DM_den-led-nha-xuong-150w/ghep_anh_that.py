import sys, os
sys.path.insert(0, r"C:\Users\Admin\OneDrive\Desktop\AI Agent denlednhaxuong\tools")
import mau_anh as m
g="_goc/"
D={"den-led-nha-xuong-b7-150-nhom-b-series.jpg":[g+"b7.jpg",g+"tan-nhiet-cua-den-led-nha-xuong-B7-150.jpg"],
"den-led-nha-xuong-b6-150-gia-tham-khao.jpg":[g+"b6.jpg",g+"tan-nhiet-cua-den-led-nha-xuong-B6-150.jpg"],
"den-led-nha-xuong-bufo1-150-ip54.jpg":[g+"bufo1.jpg",g+"tan-nhiet-cua-den-led-nha-xuong-BUFO1-150.jpg"]}
for k,v in D.items():
    m.luu(m.luoi_san_pham(v), os.getcwd(), k)
