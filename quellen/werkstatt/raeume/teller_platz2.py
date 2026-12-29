#!/usr/bin/env python3
"""Legt Gerichte auf die Plätze der Gaststube (Serie 451, 1536x720) und prüft jede Geschirrstufe.
Jeder Platz ist ein Kasten auf dem Tischtuch: Mitte x, Unterkante y je Bild, höchstens 190 x 190.
Aufruf aus dem Lager-Ordner: python3 quellen/werkstatt/raeume/teller_platz.py BILD.png ZIELORDNER"""
import glob,os,re,sys
from PIL import Image,ImageChops,ImageDraw,ImageFilter
PLATZ={'c':([366,562,752,964,1154],550),'d':([348,548,750,958,1154],546)}
X,BODEN=PLATZ[os.path.basename(sys.argv[1])[-5]]; BREIT,HOCH=186,172
bg=Image.open(sys.argv[1]).convert('RGBA'); ziel=sys.argv[2]; os.makedirs(ziel,exist_ok=True)
def glatt(im):
    # Am Bildrand abgeschnittene Teller (gerade Kante) rund beschneiden, schwachen Lichtkasten entfernen
    a=im.getchannel('A').point(lambda v:0 if v<60 else v); hell=im.getchannel('A').point(lambda v:0 if v<150 else v); w,h=im.size
    if max(sum(1 for y in range(h) if a.getpixel((x,y))>40) for x in (0,w-1))>25:
        a=hell; m=Image.new('L',(w*4,h*4),0); d=ImageDraw.Draw(m)
        for y in range(h*4):
            q=1-((max(y/4,150)-245)/190)**2; r=(w/2)*4*max(q,0)**0.5; d.line((w*2-r,y,w*2+r,y),fill=255)
        a=ImageChops.multiply(a,m.resize((w,h),Image.LANCZOS))
    im.putalpha(a); return im
def teller(p):
    im=Image.open(p).convert('RGBA'); im=glatt(im); im=im.crop(im.getchannel('A').point(lambda a:255 if a>40 else 0).getbbox())
    f=min(BREIT/im.width,HOCH/im.height); return im.resize((round(im.width*f),round(im.height*f)),Image.LANCZOS)
def lege(b,p,i):
    d=teller(p); x=X[i]; sh=Image.new('RGBA',b.size,(0,0,0,0))
    ImageDraw.Draw(sh).ellipse((x-d.width//2,BODEN-24,x+d.width//2,BODEN+5),fill=(60,20,10,120))
    b.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8))); b.alpha_composite(d,(x-d.width//2,BODEN-d.height))
basen=sorted({re.sub(r'_s\d$','',os.path.basename(p)[:-5]) for p in glob.glob('img/motive/*_s[1345].webp')})
alle=[f'img/motive/{n}{s}.webp' for n in basen for s in ('_s1','','_s3','_s4','_s5')]
alle=[p for p in alle if os.path.exists(p)]
# Übersicht: jedes Gericht einmal auf einem Platz (reihum)
for bl in range(0,len(alle),100):
    bogen=Image.new('RGB',(1350,1290),'white')
    for n,p in enumerate(alle[bl:bl+100]):
        i=(bl+n)%5; b=bg.copy(); lege(b,p,i)
        bogen.paste(b.crop((X[i]-120,BODEN-210,X[i]+120,BODEN+20)).resize((135,129)).convert('RGB'),((n%10)*135,(n//10)*129))
    bogen.save(f'{ziel}/alle_{bl//100+1}.jpg',quality=85)
# Beispiele: fünf Stufen nebeneinander
for name,gerichte in {'beispiel_1':['pilz_ruehrei_s1','apfelstrudel','kartoffelsuppe_s3','sauerbraten_s4','forelle_blau_s5'],
                      'beispiel_2':['pilz_ruehrei_s5','apfelstrudel_s5','kartoffelsuppe_s5','sauerbraten_s5','kraeuterquark_s5']}.items():
    b=bg.copy()
    for i,g in enumerate(gerichte): lege(b,f'img/motive/{g}.webp',i)
    b.convert('RGB').save(f'{ziel}/{name}.jpg',quality=90)
print(len(basen),'Gerichte,',len(alle),'Bilder geprüft')
