#!/usr/bin/env python3
"""Legt Gerichte auf die Plätze der Gaststube (Serie 445 b, 1536x720) und prüft jede Geschirrstufe.
Jeder Platz ist ein Kasten auf dem Tischtuch: Mitte x, Unterkante y=682, höchstens 220 x 150.
Aufruf aus dem Lager-Ordner: python3 quellen/werkstatt/raeume/teller_platz.py BILD.png ZIELORDNER"""
import glob,os,re,sys
from PIL import Image,ImageDraw,ImageFilter
X=[215,490,760,1055,1325]; BODEN,BREIT,HOCH=682,220,150
bg=Image.open(sys.argv[1]).convert('RGBA'); ziel=sys.argv[2]; os.makedirs(ziel,exist_ok=True)
def teller(p):
    im=Image.open(p).convert('RGBA'); im=im.crop(im.getchannel('A').point(lambda a:255 if a>40 else 0).getbbox())
    f=min(BREIT/im.width,HOCH/im.height); return im.resize((round(im.width*f),round(im.height*f)),Image.LANCZOS)
def lege(b,p,i):
    d=teller(p); x=X[i]; sh=Image.new('RGBA',b.size,(0,0,0,0))
    ImageDraw.Draw(sh).ellipse((x-d.width//2,BODEN-24,x+d.width//2,BODEN+8),fill=(60,20,10,120))
    b.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8))); b.alpha_composite(d,(x-d.width//2,BODEN-d.height))
basen=sorted({re.sub(r'_s\d$','',os.path.basename(p)[:-5]) for p in glob.glob('img/motive/*_s[1345].webp')})
alle=[f'img/motive/{n}{s}.webp' for n in basen for s in ('_s1','','_s3','_s4','_s5')]
alle=[p for p in alle if os.path.exists(p)]
# Übersicht: jedes Gericht einmal auf einem Platz (reihum)
for bl in range(0,len(alle),100):
    bogen=Image.new('RGB',(1350,950),'white')
    for n,p in enumerate(alle[bl:bl+100]):
        i=(bl+n)%5; b=bg.copy(); lege(b,p,i)
        bogen.paste(b.crop((X[i]-135,510,X[i]+135,700)).resize((135,95)).convert('RGB'),((n%10)*135,(n//10)*95))
    bogen.save(f'{ziel}/alle_{bl//100+1}.jpg',quality=85)
# Beispiele: fünf Stufen nebeneinander
for name,gerichte in {'beispiel_1':['pilz_ruehrei_s1','apfelstrudel','kartoffelsuppe_s3','sauerbraten_s4','forelle_blau_s5'],
                      'beispiel_2':['pilz_ruehrei_s5','apfelstrudel_s5','kartoffelsuppe_s5','sauerbraten_s5','kraeuterquark_s5']}.items():
    b=bg.copy()
    for i,g in enumerate(gerichte): lege(b,f'img/motive/{g}.webp',i)
    b.convert('RGB').save(f'{ziel}/{name}.jpg',quality=90)
print(len(basen),'Gerichte,',len(alle),'Bilder geprüft')
