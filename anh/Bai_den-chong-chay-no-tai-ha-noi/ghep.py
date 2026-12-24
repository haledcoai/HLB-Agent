from PIL import Image, ImageChops
import sys
B="anh/Bai_den-chong-chay-no-tai-ha-noi/"
def mk(src,out,crop=True):
    im=Image.open(B+"_goc/"+src).convert("RGB")
    if crop:
        bg=Image.new("RGB",im.size,(255,255,255))
        bb=ImageChops.difference(im,bg).point(lambda v:255 if v>25 else 0).getbbox()
        p=15; bb=(max(0,bb[0]-p),max(0,bb[1]-p),min(im.width,bb[2]+p),min(im.height,bb[3]+p)); im=im.crop(bb)
    W,H=820,615
    sc=min((W-40)/im.width,(H-40)/im.height,1.0)
    im=im.resize((int(im.width*sc),int(im.height*sc)),Image.LANCZOS)
    c=Image.new("RGB",(W,H),(255,255,255)); c.paste(im,((W-im.width)//2,(H-im.height)//2))
    for q in (85,75,65,55):
        c.save(B+out,quality=q,optimize=True)
        import os
        if os.path.getsize(B+out)<190000: break
    print(out,c.size,os.path.getsize(B+out))
mk("wt.jpg","mang-den-chong-no-philips-pacific-led-wt492c.jpg",True)
mk("cn01b.jpg","bo-den-chong-no-rang-dong-cn01-1200-40w.jpg",True)
