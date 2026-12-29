import sys
from PIL import Image,ImageDraw,ImageFilter,ImageFont
M='/tmp/wt/wh/img/motive/'
def put(bg,name,cx,cy,w,shadow=None):
    im=Image.open(M+name+'.webp').convert('RGBA').resize((w,w),Image.LANCZOS)
    if shadow:
        sy,sw=shadow
        s=Image.new('RGBA',bg.size,(0,0,0,0)); ImageDraw.Draw(s).ellipse((cx-sw,sy-9,cx+sw,sy+9),fill=(0,0,0,110))
        bg.alpha_composite(s.filter(ImageFilter.GaussianBlur(5)))
    bg.alpha_composite(im,(int(cx-w/2),int(cy-w/2)))
def scene(path):
    bg=Image.open(path).convert('RGBA')
    put(bg,'nistkasten',150,270,135)
    d=ImageDraw.Draw(bg); d.line((505,165,505,212),fill=(74,50,28,255),width=3)
    put(bg,'wk_knoedel',505,240,65)
    put(bg,'insektenhotel_dunkel',1150,385,130)
    put(bg,'futterstamm',720,520,120,(575,48))
    put(bg,'vogelhaus_futter',720,430,130)
    return bg
scene(sys.argv[1]).convert('RGB').save(sys.argv[2],quality=90)
