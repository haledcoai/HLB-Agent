from PIL import Image
d="anh/Bai_mau-nha-xuong-nho/_goc/"
# (file, vùng cắt theo tỉ lệ: x0,y0,x1,y1)
ds=[("nguoi-dung-01",(0,.2,1,.9)),("nguoi-dung-02",(0,.1,1,.85)),("nguoi-dung-03",(0,0,1,.9)),
("nguoi-dung-04",(0,.08,.93,.88)),("nguoi-dung-06",(0,.1,1,.92)),("nguoi-dung-05",(0,.3,1,.9)),
("nguoi-dung-07",(.29,.17,1,.72)),("nguoi-dung-08",(0,.2,1,.92))]
W,H,g=407,192,6
cv=Image.new("RGB",(820,4*H+3*g),"white")
for i,(n,(a,b,c,e)) in enumerate(ds):
    im=Image.open(d+n+".jpg").convert("RGB"); w,h=im.size
    x0,x1=int(a*w),int(c*w); y0=int(b*h); cw=x1-x0; ch=int(cw*H/W)
    y0=min(y0,h-ch); y0=max(0,y0)
    im=im.crop((x0,y0,x1,y0+ch)).resize((W,H),Image.LANCZOS)
    r,cc=divmod(i,2); cv.paste(im,(cc*(W+g),r*(H+g)))
cv.save("anh/Bai_mau-nha-xuong-nho/mau-nha-xuong-200m2-tong-hop.jpg",quality=80,optimize=True)
cv.save(d+"luoi2.png")
