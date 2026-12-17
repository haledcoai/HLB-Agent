from PIL import Image, ImageFilter
D="anh/Bai_chip-led-bridgelux/"
def up(n, out, h_max=780):
    im=Image.open(D+"_sach/"+n+".jpg").convert("RGB")
    w,h=im.size; s=820/w
    im=im.resize((820,round(h*s)),Image.LANCZOS)
    if im.height>h_max:
        s=h_max/h; im2=im.resize((round(w*s),h_max),Image.LANCZOS)
        bg=Image.new("RGB",(820,h_max),im.getpixel((2,2))); bg.paste(im2,((820-im2.width)//2,0)); im=bg
    im.save(D+"_sach/"+out+".png")
up("chip-vero-va-vero-se","top")
up("chip-led-bridgelux-cob","cob")
up("chip-led-bridgelux-smd","smd")
up("led-bridgelux-series-E","se")
up("led-bridgelux-series-EB","eb")
g=Image.open(D+"_goc/chip-bridgelux-3030.jpg").convert("RGB").crop((455,10,590,72))
g=g.resize((g.width*5,g.height*5),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,120,2))
bg=Image.new("RGB",(820,500),"white"); bg.paste(g,((820-g.width)//2,(500-g.height)//2)); bg.save(D+"_sach/logo.png")
