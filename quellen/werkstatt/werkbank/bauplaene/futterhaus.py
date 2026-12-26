#!/usr/bin/env python3
"""Bauplan Futterhaus: ein Maßmodell (mm) erzeugt alle Zeichnungen, daraus wird die PDF.
Aufruf: NODE_PATH=$(npm root -g) python3 futterhaus.py ZIEL.pdf"""
import base64,io,math,os,subprocess,sys
import numpy as np
from PIL import Image,ImageDraw
# ---------- Modell: x = Länge (First), y = Breite, z = Höhe, Unterkante Boden = 0
def prism(axis,poly,a,b):
    def p(u,v,w): return {'x':(w,u,v),'y':(u,w,v),'z':(u,v,w)}[axis]
    n=len(poly); A=[p(u,v,a) for u,v in poly]; B=[p(u,v,b) for u,v in poly]
    return [A,B]+[[A[i],A[(i+1)%n],B[(i+1)%n],B[i]] for i in range(n)]
def box(x0,x1,y0,y1,z0,z1): return prism('z',[(x0,y0),(x1,y0),(x1,y1),(x0,y1)],z0,z1)
PARTS=[]   # (Schritt, Art, Flächen)
def add(step,f,kind='holz'): PARTS.append((step,kind,f))
add(1,box(-200,200,-150,150,0,18))
for hx in (-130,0,130):
    for hy in (-60,60):
        add(1,prism('z',[(hx+4*math.cos(t),hy+4*math.sin(t)) for t in np.linspace(0,6.29,13)],18,18.6),'loch')
for s in (-1,1):
    add(1,box(-220,220,*sorted((s*150,s*170)),0,50))
    add(1,box(*sorted((s*200,s*220)),-150,150,0,50))
for sx in (-1,1):
    for sy in (-1,1): add(2,box(*sorted((sx*160,sx*200)),*sorted((sy*110,sy*150)),18,268))
for s in (-1,1):
    add(2,box(-200,200,*sorted((s*110,s*150)),268,288))
    add(4,box(*sorted((s*160,s*200)),-110,110,268,288))
for sx in (-1,1):
    for sy in (-1,1):
        add(2,prism('y',[(sx*160,162),(sx*54,268),(sx*110.6,268),(sx*160,218.6)],*sorted((sy*130,sy*150))))
for s in (-1,1):
    xa,xb=sorted((s*160,s*200))
    add(5,prism('x',[(-170,288),(170,288),(150,308),(-150,308)],xa,xb))
    for t in (-1,1): add(6,prism('x',[(0,458),(t*210,248),(t*224.14,262.14),(0,486.28)],xa,xb))
    add(6,prism('x',[(0,486.28),(-50,436.28),(50,436.28)],*sorted((s*200,s*210))),'keil')
R=math.sqrt(.5)
def roofpt(t,s,o):  # s = Abstand vom First entlang der Dachschräge, o = Abstand nach außen
    return (t*(s*R+o*R), 486.28-s*R+o*R)
for t in (-1,1):
    add(7,prism('x',[roofpt(t,300,0),roofpt(t,320,0),roofpt(t,320,10),roofpt(t,300,10)],-260,260))
    for k,(su,sl) in enumerate([(240,320),(180,260),(120,200),(60,140),(-6 if t<0 else 0,80)]):
        add(7,prism('x',[roofpt(t,su,0),roofpt(t,sl,10),roofpt(t,sl,20),roofpt(t,su,10)],-260,260),'dach%d'%(k%2))
add(8,prism('x',[(15*math.cos(a),508+15*math.sin(a)) for a in np.linspace(0,2*math.pi,15)[:-1]],-262,262),'stock')
for cx in (-130,0,130):
    add(8,prism('x',[(17*math.cos(a),508+17*math.sin(a)) for a in np.linspace(0,2*math.pi,15)[:-1]],cx-4,cx+4),'schnur')
    for t in (-1,1): add(8,prism('x',[(t*9,494),(t*24,481),(t*29,485),(t*14,500)],cx-3,cx+3),'schnur')
add(9,prism('z',[(95*math.cos(a),75*math.sin(a)) for a in np.linspace(0,2*math.pi,25)[:-1]],-330,0),'stamm')
rng=np.random.default_rng(3)
for i in range(260):
    cx,cy=rng.uniform(-185,185),rng.uniform(-135,135)
    if abs(cx)>150 and abs(cy)>100: continue
    add(9,prism('z',[(cx+5*math.cos(a),cy+3.5*math.sin(a)) for a in (0,1.57,3.14,4.71)],18,23),'korn')
FARBE={'holz':(222,190,140),'loch':(70,45,25),'keil':(196,160,110),'dach0':(186,146,100),'dach1':(170,130,88),'stock':(140,100,60),'schnur':(90,70,45),'stamm':(120,88,58),'korn':(196,150,60)}
NEU={'holz':(240,156,70),'loch':(70,45,25),'keil':(214,120,45),'dach0':(232,140,60),'dach1':(214,120,45),'stock':(214,110,35),'schnur':(150,60,20),'stamm':(120,88,58),'korn':(214,160,50)}
# ---------- Zeichner mit Tiefenpuffer
def render(upto,neu,punkte=(),az=-38,el=24,W=1500,H=1150,nur=None,fit=None,below=False):
    a,e=math.radians(az),math.radians(el)
    fw=np.array([-math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),-math.sin(e)])
    rt=np.array([math.cos(a),math.sin(a),0.]); up=np.cross(rt,fw)
    parts=[p for p in PARTS if (p[0]<=upto and (nur is None or p[0] in nur))]
    pts=np.array([v for p in (fit or parts) for f in p[2] for v in f],float)
    u=pts@rt; v=pts@up
    sc=min((W-90)/(u.max()-u.min()),(H-90)/(v.max()-v.min()))
    cu,cv=(u.max()+u.min())/2,(v.max()+v.min())/2
    pr=lambda q:((q@rt-cu)*sc+W/2, H/2-(q@up-cv)*sc, q@fw)
    zb=np.full((H,W),1e12); col=np.full((H,W,3),255,np.uint8); ids=np.zeros((H,W),np.int32); fid=0
    light=np.array([-.35,-.6,.72]); light/=np.linalg.norm(light)
    for step,kind,faces in parts:
        cen=np.mean([v for f in faces for v in f],axis=0)
        base=np.array((NEU if step in neu else FARBE)[kind],float)
        smooth=None
        for fi,f in enumerate(faces):
            P=np.array(f,float); n=np.zeros(3)
            for i in range(len(P)): n+=np.cross(P[i],P[(i+1)%len(P)])
            n/=np.linalg.norm(n) or 1
            if n@(P.mean(0)-cen)<0: n=-n
            if n@fw>=-1e-6: continue
            fid+=1; i0=fid
            if kind in('stamm','stock') and fi>1:
                smooth=smooth or fid; i0=smooth
            c=np.clip(base*(.62+.45*max(0,n@light)),0,255).astype(np.uint8)
            X,Y,Z=pr(P)
            for k in range(1,len(P)-1):
                x=np.array([X[0],X[k],X[k+1]]); y=np.array([Y[0],Y[k],Y[k+1]]); z=np.array([Z[0],Z[k],Z[k+1]])
                x0,x1=max(int(x.min()),0),min(int(x.max())+2,W); y0,y1=max(int(y.min()),0),min(int(y.max())+2,H)
                d=(y[1]-y[2])*(x[0]-x[2])+(x[2]-x[1])*(y[0]-y[2])
                if abs(d)<1e-9 or x1<=x0 or y1<=y0: continue
                gx,gy=np.meshgrid(np.arange(x0,x1)+.5,np.arange(y0,y1)+.5)
                l0=((y[1]-y[2])*(gx-x[2])+(x[2]-x[1])*(gy-y[2]))/d; l1=((y[2]-y[0])*(gx-x[2])+(x[0]-x[2])*(gy-y[2]))/d; l2=1-l0-l1
                zz=l0*z[0]+l1*z[1]+l2*z[2]
                m=(l0>=-1e-4)&(l1>=-1e-4)&(l2>=-1e-4)&(zz<zb[y0:y1,x0:x1])
                zb[y0:y1,x0:x1][m]=zz[m]; col[y0:y1,x0:x1][m]=c; ids[y0:y1,x0:x1][m]=i0
    edge=np.zeros((H,W),bool)
    for dy,dx in ((0,1),(1,0),(0,2),(2,0)):
        edge[:H-dy,:W-dx]|=ids[:H-dy,:W-dx]!=ids[dy:,dx:]
    col[edge]=(55,38,22)
    img=Image.fromarray(col); d=ImageDraw.Draw(img)
    for q,n in punkte:
        q=np.array(q,float); n=np.array(n,float); n/=np.linalg.norm(n)
        if n@fw>.3: continue   # Schraube von der abgewandten Seite
        X,Y,Z=pr(q); X2,Y2,_=pr(q+n*75)
        L=math.hypot(X2-X,Y2-Y)
        if L<12: continue
        ux,uy=(X2-X)/L,(Y2-Y)/L
        d.line((X+ux*10,Y+uy*10,X2,Y2),fill=(190,0,0),width=5)
        d.polygon([(X,Y),(X+ux*18-uy*9,Y+uy*18+ux*9),(X+ux*18+uy*9,Y+uy*18-ux*9)],fill=(190,0,0))
    b=io.BytesIO(); img.save(b,'PNG'); return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
# ---------- 2D-Zeichnungen mit Maßen
class Svg:
    def __init__(s,w,h,sc,ox,oy): s.w,s.h,s.sc,s.ox,s.oy,s.e=w,h,sc,ox,oy,[]
    def p(s,u,v): return (s.ox+u*s.sc, s.oy-v*s.sc)
    def poly(s,pts,fill='#f1ddb8',dash=False,sw=1.2):
        s.e.append(f'<polygon points="{" ".join("%.1f,%.1f"%s.p(*q) for q in pts)}" fill="{fill}" stroke="#3a2410" stroke-width="{sw}"{" stroke-dasharray=\"5 3\"" if dash else ""}/>')
    def rect(s,u0,v0,u1,v1,**k): s.poly([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],**k)
    def circ(s,u,v,r,fill='#fff'):
        x,y=s.p(u,v); s.e.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r*s.sc:.1f}" fill="{fill}" stroke="#3a2410"/>')
    def text(s,u,v,t,anchor='middle',size=12,dx=0,dy=0,rot=0,bold=False):
        x,y=s.p(u,v); x+=dx; y+=dy
        s.e.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}"{" font-weight=\"bold\"" if bold else ""}{f" transform=\"rotate({rot} {x:.1f} {y:.1f})\"" if rot else ""}>{t}</text>')
    def mass(s,a,b,off,t=None):
        """Maßlinie von a nach b, um off Pixel versetzt (links bzw. oberhalb der Richtung)"""
        (x1,y1),(x2,y2)=s.p(*a),s.p(*b); L=math.hypot(x2-x1,y2-y1); nx,ny=(y2-y1)/L,-(x2-x1)/L
        A=(x1+nx*off,y1+ny*off); B=(x2+nx*off,y2+ny*off)
        t=t or str(round(math.hypot(b[0]-a[0],b[1]-a[1])))
        for (px,py),(qx,qy) in (((x1,y1),A),((x2,y2),B)):
            s.e.append(f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{qx+nx*4:.1f}" y2="{qy+ny*4:.1f}" stroke="#1d5a8a" stroke-width=".6"/>')
        s.e.append(f'<line x1="{A[0]:.1f}" y1="{A[1]:.1f}" x2="{B[0]:.1f}" y2="{B[1]:.1f}" stroke="#1d5a8a" stroke-width="1" marker-start="url(#a)" marker-end="url(#a)"/>')
        mx,my=(A[0]+B[0])/2,(A[1]+B[1])/2; ang=math.degrees(math.atan2(y2-y1,x2-x1))
        if ang>=90: ang-=180
        if ang<-90: ang+=180
        s.e.append(f'<g transform="translate({mx:.1f} {my:.1f}) rotate({ang:.1f})"><text y="-3" font-size="12" text-anchor="middle" fill="#1d5a8a" stroke="#fff" stroke-width="3" paint-order="stroke">{t}</text></g>')
    def out(s):
        return f'<svg viewBox="0 0 {s.w} {s.h}" width="100%" font-family="Arial, sans-serif"><defs><marker id="a" viewBox="0 0 8 8" refX="4" refY="4" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 4 L7 1 V7 Z" fill="#1d5a8a"/></marker></defs>'+''.join(s.e)+'</svg>'
def vorn():  # Blick auf die lange Seite
    g=Svg(700,620,.93,350,545)
    g.rect(-200,0,200,18,dash=True,fill='none')
    for sx in (-1,1):
        g.rect(*((160,18) if sx>0 else (-200,18)),*((200,268) if sx>0 else (-160,268)))
        g.poly([(sx*160,162),(sx*54,268),(sx*110.6,268),(sx*160,218.6)],fill='#e4c795')
    g.rect(-200,268,200,288,fill='#e9d0a3')
    g.rect(-220,0,220,50,fill='#e4c795')
    for sx in (-1,1):
        x0,x1=sorted((sx*160,sx*200))
        g.rect(x0,288,x1,308); g.rect(x0,308,x1,486,fill='#efe0c2')
    # Dach (Ansicht): 5 Brettreihen
    for k,(su,sl) in enumerate([(240,320),(180,260),(120,200),(60,140),(0,80)]):
        zo=486.28-su*R; zu=486.28-sl*R+14
        g.rect(-260,zu,260,min(zo+10,500),fill=('#c79c6c','#b98d5e')[k%2])
    g.rect(-262,493,262,523,fill='#9b7346')
    for cx in (-130,0,130): g.rect(cx-4,488,cx+4,525,fill='#5a4630')
    g.mass((-220,0),(220,0),-18,'440'); g.mass((-200,0),(200,0),-44,'Boden 400')
    g.mass((-262,523),(262,523),14,'Dach 520')
    g.mass((-220,0),(-220,50),38,'50'); g.mass((200,18),(200,268),-42,'Pfosten 250'); g.mass((200,268),(200,288),-42,'20')
    g.mass((-160,190),(160,190),0,'320 innen'); g.mass((262,0),(262,523),-46,'etwa 520')
    return g.out()
def seite():  # Blick auf den Giebel
    g=Svg(700,660,.93,330,560)
    g.rect(-170,0,170,50,fill='#e4c795'); g.rect(-150,0,150,18,dash=True,fill='none')
    for s in (-1,1): g.rect(*sorted((s*110,s*150)),18,268) if False else g.rect(min(s*110,s*150),18,max(s*110,s*150),268)
    g.rect(-150,268,150,288,fill='#e9d0a3')
    g.poly([(-170,288),(170,288),(150,308),(-150,308)],fill='#e4c795')
    for t in (-1,1): g.poly([(0,458),(t*210,248),(t*224.14,262.14),(0,486.28)])
    for t in (-1,1):
        g.poly([roofpt(t,300,0),roofpt(t,320,0),roofpt(t,320,10),roofpt(t,300,10)],fill='#8c6a44')
        for k,(su,sl) in enumerate([(240,320),(180,260),(120,200),(60,140),(0,80)]):
            g.poly([roofpt(t,su,0),roofpt(t,sl,10),roofpt(t,sl,20),roofpt(t,su,10)],fill=('#c79c6c','#b98d5e')[k%2])
    g.poly([(0,486.28),(-50,436.28),(50,436.28)],fill='#d0a870')
    g.circ(0,508,15,'#9b7346')
    g.mass((-170,0),(170,0),-18,'340'); g.mass((-150,0),(150,0),-44,'Boden 300')
    g.mass((-110,160),(110,160),0,'220 innen')
    g.mass((-170,18),(-170,268),34,'250'); g.mass((-170,268),(-170,288),34,'20')
    g.mass((0,458),(210,248),-30,'Sparren unten 297'); g.mass((0,486.28),(224.14,262.14),48,'Sparren oben 317')
    g.mass((-224,0),(224,0),-72,'Dach etwa 450')
    g.text(-200,440,'Dachneigung 45°','start',12)
    return g.out()
def oben():
    g=Svg(700,520,1.15,350,270)
    g.rect(-220,-170,220,170,fill='#e4c795'); g.rect(-200,-150,200,150)
    for sx in (-1,1):
        for sy in (-1,1): g.rect(min(sx*160,sx*200),min(sy*110,sy*150),max(sx*160,sx*200),max(sy*110,sy*150),fill='#d9b77f')
    for hx in (-130,0,130):
        for hy in (-60,60): g.circ(hx,hy,4,'#4a2f16')
    g.mass((-220,170),(220,170),18,'440'); g.mass((-200,-125),(200,-125),0,'400'); g.mass((220,-170),(220,170),-22,'340')
    g.mass((-130,60),(0,60),10,'130'); g.mass((0,60),(130,60),10,'130'); g.mass((0,-60),(0,60),0,'120'); g.mass((-200,0),(-130,0),8,'70')
    g.mass((160,110),(200,110),-12,'40'); g.mass((-220,-170),(-200,-170),-20,'20')
    g.text(0,-35,'6 Ablauflöcher, 8 mm','middle',12)
    return g.out()
def zuschnitt():
    g=Svg(700,900,1,0,0)
    def lab(y,t,n): g.text(20,y,f'{n}','start',13,bold=True); 
    rows=[]
    cur=[14]
    def teil(_,nr,name,pts,dims,sc=1.0):
        g.text(14,-cur[0],f'{nr}  {name}','start',13,bold=True)
        h=max(v for u,v in pts)*sc; y=cur[0]+32+h; cur[0]=y+40
        g.sc=sc; g.ox=60; g.oy=y
        g.poly(pts)
        for d in dims: g.mass(*d)
        g.sc=1; g.ox=0; g.oy=0
    L=lambda l,w:[(0,0),(l,0),(l,-w),(0,-w)] if False else [(0,0),(l,0),(l,w),(0,w)]
    g.sc=1
    teil(72,'A','Rand lang, 2 Stück (Leiste 20 × 50)',L(440,50),[((0,50),(440,50),10,'440'),((440,0),(440,50),-20 ,'50')])
    teil(160,'B','Rand kurz, 2 Stück (Leiste 20 × 50)',L(300,50),[((0,50),(300,50),10,'300')])
    teil(240,'C','Pfosten, 4 Stück (Kantholz 40 × 40)',L(250,40),[((0,40),(250,40),10,'250'),((250,0),(250,40),-20,'40')])
    teil(320,'D','Rahmen lang, 2 Stück (Leiste 20 × 40)',L(400,40),[((0,40),(400,40),10,'400')])
    teil(400,'E','Rahmen kurz, 2 Stück (Leiste 20 × 40)',L(220,40),[((0,40),(220,40),10,'220')])
    teil(480,'F','Streben, 4 Stück (Leiste 20 × 40), beide Enden 45°',[(0,0),(150,0),(110,40),(40,40)],[((0,0),(150,0),-14,'150'),((40,40),(110,40),10,'70'),((150,0),(150,40),-24,'40')],1.3)
    teil(580,'G','Giebel-Querholz, 2 Stück (Leiste 20 hoch × 40), Enden 45°',[(0,0),(340,0),(320,20),(20,20)],[((0,0),(340,0),-14,'340'),((20,20),(320,20),10,'300'),((340,0),(340,20),-26,'20')],1.2)
    teil(670,'H','Sparren, 4 Stück (20 dick × 40 tief), oben 45°, unten gerade',[(0,0),(297,0),(317,20),(0,20)],[((0,0),(297,0),-14,'297'),((0,20),(317,20),10,'317'),((0,0),(0,20),20,'20')],1.2)
    teil(770,'I','Firstdreieck, 2 Stück (10 dick)',[(0,0),(100,0),(50,50)],[((0,0),(100,0),-14,'100'),((100,0),(100,50),-26,'50')],1)
    g.text(330,-(cur[0]-80),'J  Dachbrettchen: 10 Stück 520 × 80 × 10','start',13,bold=True)
    g.text(330,-(cur[0]-60),'K  Traufleiste: 2 Stück 520 × 20 × 10','start',13,bold=True)
    g.text(330,-(cur[0]-40),'L  Firststab: 1 Haselstock, 3 cm dick, 525','start',13,bold=True)
    g.h=int(cur[0])+4
    return g.out()
# ---------- Seiten
def punkte(step):
    P=[]; S=(-1,1); X=lambda s:(s,0,0); Y=lambda s:(0,s,0); Z=(0,0,1)
    if step==1: P=[((x,s*170,9),Y(s)) for s in S for x in (-150,0,150)]+[((s*220,y,9),X(s)) for s in S for y in (-90,90)]
    if step==2:
        for t in S:
            P+=[((sx*x,t*130,288),Z) for sx in S for x in (170,190)]
            P+=[((sx*200,t*140,190),X(sx)) for sx in S]+[((sx*82,t*140,288),Z) for sx in S]
    if step==3: P=[((sx*170,sy*170,28),Y(sy)) for sx in S for sy in S]+[((sx*220,sy*120,40),X(sx)) for sx in S for sy in S]+[((sx*180,sy*130,0),(0,0,-1)) for sx in S for sy in S]
    if step==4: P=[((sx*180,sy*150,278),Y(sy)) for sx in S for sy in S]
    if step==5: P=[((sx*180,sy*60,308),Z) for sx in S for sy in S]
    if step==6: P=[((sx*210,y,z),X(sx)) for sx in S for y,z in ((-28,446),(-13,460),(13,460),(28,446))]+[((sx*180,sy*174,312),(0,sy,1)) for sx in S for sy in S]
    if step==7: P=[((sx*180,*roofpt(sy,s-12,20 if s!=312 else 20)),(0,sy,1)) for sx in S for sy in S for s in (312,260,200,140,80)]
    if step==9: P=[((x,y,18),Z) for x in (-40,40) for y in (-30,30)]
    return P
def drin(pt,faces):
    cen=np.mean([v for f in faces for v in f],axis=0)
    for f in faces:
        A=np.array(f,float); n=np.zeros(3)
        for i in range(len(A)): n+=np.cross(A[i],A[(i+1)%len(A)])
        n/=np.linalg.norm(n)
        if n@(A.mean(0)-cen)<0: n=-n
        if n@(pt-A.mean(0))>-.2: return False
    return True
def pruefe(laenge=230):
    """Hinter jedem Schraubenkopf müssen 230 mm frei sein (Schraube und Schraubendreher)."""
    schlecht=[]
    for step in range(1,10):
        da=[p for p in PARTS if p[0]<=step and p[1] not in('korn','loch')]
        if step==2: da=[p for p in da if p[0]==2]
        for q,n in punkte(step):
            q=np.array(q,float); n=np.array(n,float); n/=np.linalg.norm(n)
            for t in range(4,laenge,4):
                treffer=[(p[0],p[1]) for p in da if drin(q+n*t,p[2])]
                if step==7: treffer=[h for h in treffer if h[0]!=7]
                if treffer: schlecht.append((step,tuple(q),t,treffer[0])); break
    return schlecht
def wand():
    g=Svg(700,520,1.2,350,440)
    g.rect(-200,268,200,288,fill='#e9d0a3')
    for sx in (-1,1):
        g.rect(min(sx*160,sx*200),18,max(sx*160,sx*200),268)
        g.poly([(sx*160,162),(sx*54,268),(sx*110.6,268),(sx*160,218.6)],fill='#e4c795')
    def pfeil(u1,v1,u2,v2,t,tx,ty,anchor='middle'):
        (a,b),(c,d)=g.p(u1,v1),g.p(u2,v2)
        g.e.append(f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="#b00" stroke-width="3" marker-end="url(#r)"/>')
        if t: g.text(tx,ty,t,anchor,12)
    for sx in (-1,1):
        for x in (170,190): pfeil(sx*x,335,sx*x,291,'',0,0)
        pfeil(sx*82,335,sx*82,291,'',0,0); pfeil(sx*252,190,sx*203,190,'',0,0)
    g.text(-180,344,'2 × 4 × 50'); g.text(180,344,'2 × 4 × 50'); g.text(-82,344,'4 × 40'); g.text(82,344,'4 × 40')
    g.text(-232,200,'4 × 60'); g.text(232,200,'4 × 60')
    g.mass((-200,18),(200,18),-16,'400'); g.text(0,250,'D'); g.text(-180,90,'C'); g.text(180,90,'C'); g.text(-118,215,'F'); g.text(118,215,'F')
    out=g.out()
    return out.replace('<defs>','<defs><marker id="r" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="#b00"/></marker>')
SCHRITTE=[
 ('Die Futterschale bauen','Teile: Bodenbrett, A, B. Schrauben: 10 Stück 4 × 45.',
  ['Auf dem Bodenbrett (400 × 300) die 6 Lochpunkte nach der Draufsicht anzeichnen und mit 8 mm durchbohren. Ein Restholz unterlegen, dann reißt das Holz unten nicht aus.',
   'Eine lange Randleiste A an die lange Kante halten. Sie steht an beiden Enden 20 mm über. Unterkante Leiste und Unterkante Boden sind bündig.',
   'Mit 3 mm vorbohren (durch Leiste in die Brettkante), Loch ansenken, 3 Schrauben eindrehen. Dann die zweite Leiste A gegenüber.',
   'Die kurzen Leisten B passen genau dazwischen. Je 2 Schrauben. Innen ist der Rand jetzt 32 mm hoch.']),
 ('Zwei Seitenwände auf dem Tisch bauen','Teile je Wand: 2 × C, 1 × D, 2 × F. Schrauben je Wand: 4 Stück 4 × 50, 2 Stück 4 × 40, 2 Stück 4 × 60.',
  ['Zwei Pfosten C flach auf den Tisch legen, außen 400 mm breit. Die Leiste D (die 40 mm breite Fläche zeigt zu den Pfosten) oben auflegen, Enden bündig. Winkel prüfen.',
   'Durch D in jeden Pfosten 2 Schrauben 4 × 50 eindrehen (10 mm links und rechts der Mitte, mit 3 mm vorbohren).',
   'Die Streben F in die Ecken legen, die lange Kante zeigt nach unten zur Mitte. Am Pfosten endet die Strebe 106 mm unter D.',
   'Jede Strebe von außen festschrauben: eine Schraube 4 × 40 von oben durch D (82 mm von der Mitte), eine Schraube 4 × 60 seitlich durch den Pfosten (172 mm über dem unteren Pfostenende). Alles liegt frei auf dem Tisch.']),
 ('Die Wände in die Schale stellen','Teile: die zwei fertigen Wände. Schrauben: 8 Stück 4 × 45 (durch den Rand), 4 Stück 5 × 60 (von unten).',
  ['Eine Wand innen an eine lange Randleiste stellen, die Pfosten sitzen genau in den Ecken. Mit dem Winkel senkrecht ausrichten, jemand hält sie.',
   'Von außen durch den Rand in die Pfosten schrauben: auf der langen Seite 28 mm, auf der kurzen 40 mm über der Unterkante, damit sich die Schrauben innen nicht treffen. Ebenso die zweite Wand.',
   'Alles auf die Seite legen und von unten durch den Boden in jeden Pfosten 1 Schraube 5 × 60 eindrehen (Boden 5 mm, Pfosten 3,5 mm vorbohren, Kopf versenken).']),
 ('Die Wände oben verbinden','Teile: 2 × E. Schrauben: 4 Stück 5 × 70.',
  ['Die kurzen Leisten E flach zwischen die beiden Leisten D schieben, außen bündig mit den Pfosten.',
   'Von außen durch D in die Stirnseite von E (quer zur Faser) mit 3,5 mm vorbohren und je Ende 1 Schraube 5 × 70 eindrehen.',
   'Beide Diagonalen über die Ecken messen. Sind sie gleich lang, steht alles rechtwinklig.']),
 ('Die Querhölzer des Daches auflegen','Teile: 2 × G. Schrauben: 4 Stück 4 × 35.',
  ['Querholz G bündig auf ein Ende des Rahmens legen, die längere Seite unten. Es steht vorn und hinten 20 mm über.',
   'Von oben 2 Schrauben durch G in die Leiste E darunter, je etwa 60 mm links und rechts der Mitte. Jetzt ist oben noch alles offen.']),
 ('Die Sparren aufsetzen','Teile: 4 × H, 2 × I. Schrauben: 8 Stück 3 × 25, 4 Stück 4 × 35.',
  ['Auf dem Tisch: zwei Sparren H flach hinlegen, oben berühren sich die 45°-Schnitte. Das Firstdreieck I auflegen, Spitze bündig, mit 4 Schrauben 3 × 25 festschrauben. So entsteht ein Dachwinkel. Zweimal bauen.',
   'Den Dachwinkel so auf G setzen, dass die Sparren auf den schrägen Enden aufliegen. Das Firstdreieck zeigt nach außen.',
   'Von außen schräg durch jeden Sparren in das Ende von G je 1 Schraube 4 × 35 eindrehen (mit 3 mm vorbohren).']),
 ('Das Dach decken','Teile: 2 × K, 10 × J. Schrauben: 4 Stück 3 × 25, 20 Stück 3 × 35.',
  ['Traufleiste K (die Leiste an der unteren Dachkante) unten auf die Sparren schrauben, sie steht 3 mm über das Sparrenende. Sie hebt das erste Brettchen an, damit alle gleich schräg liegen.',
   'Das erste Brettchen unten auflegen, es steht an beiden Enden 60 mm über die Sparren. Nahe der Unterkante je Sparren 1 Schraube 3 × 35 (vorbohren, sonst spaltet das dünne Holz).',
   'Jedes weitere Brettchen überdeckt das untere um 20 mm: Von der Oberkante des unteren 20 mm abmessen und eine Linie ziehen.',
   'Erst eine Dachseite, dann die andere. Am First lässt du das letzte Brettchen der Wetterseite etwa 6 mm überstehen.']),
 ('Den Firststab festbinden','Teile: L. Außerdem 1,5 m Hanfschnur.',
  ['Haselstock oben auf den First legen. Neben dem Stock an drei Stellen (in der Mitte und 130 mm links und rechts davon, so triffst du keinen Sparren) auf jeder Seite ein 4-mm-Loch durch das oberste Brettchen bohren.',
   'Ein 50 cm langes Stück Schnur von innen durch ein Loch nach oben, über den Stab, durch das Loch gegenüber wieder nach innen. Straff ziehen und innen mit einem doppelten Knoten sichern.']),
 ('Aufstellen und füttern','Schrauben: 4 Stück 5 × 70.',
  ['Einen Stamm oder Pfahl von etwa 1,50 m fest setzen, frei stehend, so dass sich keine Katze unbemerkt anschleichen oder von oben hinaufspringen kann. Nicht dicht vor ein Fenster (Vögel fliegen gegen die Scheibe).',
   'Die Oberseite gerade sägen. 4 Löcher durch die Mitte des Bodens bohren, Futterhaus aufsetzen, von der offenen langen Seite hineinfassen und mit 5 × 70 festschrauben.',
   'Lieber wenig und öfter füttern. Feuchtes oder verdorbenes Futter entfernen, Schale sauber halten. Liegen kranke oder tote Vögel da: Füttern einstellen und alles gründlich reinigen.']),
]
def seiten():
    H=['''<!doctype html><meta charset="utf-8"><style>@page{size:A4;margin:12mm 13mm}body{font:11.5pt/1.4 Arial,sans-serif;color:#222;margin:0}h1{font-size:20pt;margin:0 0 4px}h2{font-size:14pt;margin:0 0 6px;border-bottom:2px solid #8a5a32;padding-bottom:3px}h3{font-size:12pt;margin:8px 0 3px}
table{border-collapse:collapse;width:100%;font-size:10.5pt}td,th{border:1px solid #999;padding:2px 6px;text-align:left;vertical-align:top}section{break-after:page}section:last-child{break-after:auto}img{display:block;width:100%}ol{margin:4px 0;padding-left:20px}li{margin-bottom:3px}.k{color:#555;font-size:10pt}.s{break-inside:avoid;margin-bottom:6px}.s img{width:78%;margin:0 auto}</style>''']
    alle=PARTS
    H.append(f'''<section><h1>Futterhaus zum Selberbauen</h1><p>Futterschale mit Rand, vier Pfosten, Satteldach. Etwa 52 cm lang, 45 cm tief, 52 cm hoch. Alle Maße in Millimetern.</p>
<img src="{render(7,(),az=-38,el=20,W=1400,H=1100)}" style="width:82%;margin:0 auto">
<p class="k">Holz: Lärche oder Eiche halten draußen länger, Fichte geht auch. Kein Holzschutzmittel und keine Farbe dort, wo die Vögel sitzen und fressen.</p>
<p class="k">Zeitbedarf und Schwierigkeit hängen von der Übung ab. Du brauchst jemanden, der beim Halten hilft, oder zwei Schraubzwingen. Kinder sägen und bohren nur zusammen mit einem Erwachsenen.</p></section>''')
    H.append('''<section><h2>Materialliste</h2><h3>Holz</h3><table><tr><th>Teil</th><th>Stück</th><th>Maße (mm)</th><th>Einkaufen</th></tr>
<tr><td>Boden</td><td>1</td><td>400 × 300 × 18</td><td>Leimholzplatte, zuschneiden lassen</td></tr>
<tr><td>A, B Rand</td><td>2 + 2</td><td>440 und 300, Querschnitt 20 × 50</td><td>Leiste 2 m</td></tr>
<tr><td>C Pfosten</td><td>4</td><td>250, Querschnitt 40 × 40</td><td>Kantholz 1,2 m</td></tr>
<tr><td>D, E, F, G, H</td><td>2 + 2 + 4 + 2 + 4</td><td>Querschnitt 20 × 40</td><td>Leisten, zusammen 4,5 m</td></tr>
<tr><td>I Firstdreieck</td><td>2</td><td>100 breit, 50 hoch, 10 dick</td><td>aus dem Rest von J</td></tr>
<tr><td>J Dachbrettchen</td><td>10</td><td>520 × 80 × 10</td><td>Brettchen, zusammen 6 m</td></tr>
<tr><td>K Traufleiste</td><td>2</td><td>520 × 20 × 10</td><td>Leiste 1,2 m</td></tr>
<tr><td>L Firststab</td><td>1</td><td>525 lang, 30 dick</td><td>gerader trockener Haselstock</td></tr></table>
<h3>Schrauben (Edelstahl, Holzschrauben mit Senkkopf)</h3><table><tr><th>Größe</th><th>gebraucht</th><th>kaufen</th><th>wofür</th></tr>
<tr><td>3 × 25</td><td>12</td><td>20</td><td>Firstdreiecke, Traufleisten</td></tr><tr><td>3 × 35</td><td>20</td><td>25</td><td>Dachbrettchen</td></tr>
<tr><td>4 × 35</td><td>8</td><td>10</td><td>Querhölzer und Sparren</td></tr><tr><td>4 × 40</td><td>4</td><td>5</td><td>Streben von oben</td></tr><tr><td>4 × 45</td><td>18</td><td>20</td><td>Rand und Pfosten</td></tr><tr><td>4 × 60</td><td>4</td><td>5</td><td>Streben durch den Pfosten</td></tr>
<tr><td>4 × 50</td><td>8</td><td>10</td><td>Leiste D auf den Pfosten</td></tr><tr><td>5 × 60</td><td>4</td><td>5</td><td>Pfosten von unten</td></tr><tr><td>5 × 70</td><td>8</td><td>10</td><td>Rahmen kurz, Befestigung auf dem Stamm</td></tr></table>
<h3>Außerdem</h3><p>1,5 m Hanfschnur · Schleifpapier Körnung 80 und 120</p>
<h3>Werkzeug</h3><p>Zollstock, Bleistift, Anschlagwinkel · Feinsäge oder Fuchsschwanz und eine Gehrungslade für die 45°-Schnitte · Akkuschrauber oder Handbohrer und Schraubendreher · Holzbohrer 2, 3, 3,5, 4, 5 und 8 mm · Senker · 2 Schraubzwingen</p></section>''')
    H.append('''<section><h2>Handgriffe, die du immer wieder brauchst</h2>
<h3>Anreißen</h3><p>Maß mit dem Zollstock abtragen und mit einem kleinen Haken markieren. Den Winkel an die Kante legen und die Linie durchziehen. Ein Kreuz auf die Seite, die Abfall wird.</p>
<h3>Sägen</h3><p>Das Holz mit der Zwinge festspannen. Den Daumennagel als Führung neben die Linie stellen, die Säge zwei-, dreimal leicht zu dir ziehen, dann ruhig und ohne Druck sägen. Auf der Abfallseite der Linie bleiben, sonst wird das Teil um die Blattdicke zu kurz. Am Ende das Abfallstück festhalten, damit nichts ausreißt.</p>
<h3>45°-Schnitt (Gehrung)</h3><p>Die Leiste in die Gehrungslade legen, an die hintere Wand drücken und die Säge in den 45°-Schlitz setzen. Vorher auf der Leiste andeuten, in welche Richtung die Schräge laufen soll.</p>
<h3>Vorbohren und ansenken</h3><p>Durch das Teil unter dem Schraubenkopf so dick bohren wie die Schraube, in das Teil darunter dünner: bei 3-mm-Schrauben 2 mm, bei 4-mm-Schrauben 3 mm, bei 5-mm-Schrauben 3,5 mm. Mit dem Senker eine kleine Mulde machen, damit der Kopf bündig sitzt. So spaltet nichts.</p>
<h3>Schrauben</h3><p>Teile zusammenpressen (Zwinge), Schraube gerade ansetzen, mit Druck langsam eindrehen und aufhören, sobald der Kopf bündig ist.</p>
<h3>Schleifen</h3><p>Nach dem Sägen alle Kanten mit 80er, dann 120er Papier um einen Holzklotz brechen, immer in Faserrichtung.</p></section>''')
    H.append(f'<section><h2>Zeichnung 1: Ansicht auf die lange Seite</h2><div style="width:74%;margin:auto">{vorn()}</div><h2 style="margin-top:14px">Zeichnung 2: Boden mit Rand von oben</h2><div style="width:66%;margin:auto">{oben()}</div></section>')
    H.append(f'<section><h2>Zeichnung 3: Ansicht auf den Giebel</h2>{seite()}<p class="k">Die Dachbrettchen liegen wie Dachziegel übereinander. Unten hebt die Traufleiste K das erste Brettchen an. Der Sparren liegt mit seiner Unterseite genau auf dem schrägen Ende des Querholzes G.</p></section>')
    H.append(f'<section><h2>Zuschnitt: alle Teile</h2><div style="width:82%;margin:0 auto">{zuschnitt()}</div><p class="k">Die Teile sind nicht alle im selben Maßstab gezeichnet, es gilt immer die Zahl.</p></section>')
    for i,(titel,teile,pkt) in enumerate(SCHRITTE,1):
        kw=dict(az=-38,el=24,W=1400,H=1000,punkte=punkte(i))
        if i in(5,6): kw.update(az=-52)
        if i==9: kw.update(el=18)
        if i==2: bild=None
        else: bild=render(i,(2,) if i==3 else (i,),**kw)
        H.append(f'<section><h2>Schritt {i}: {titel}</h2><p class="k">{teile} Orange = neu in diesem Schritt. Rote Pfeile zeigen, von wo geschraubt wird (hinten liegende sind nicht zu sehen).</p>{f'<img src="{bild}" style="width:88%;margin:0 auto">' if bild else '<div style="width:92%;margin:0 auto">'+wand()+'</div>'}<ol>'+''.join(f'<li>{t}</li>' for t in pkt)+'</ol></section>')
    return ''.join(H)
f=pruefe(); print('Schrauben ohne Platz:',f or 'keine')
assert not f
ziel=sys.argv[1]; html=ziel[:-4]+'.html' if False else '/tmp/futterhaus_plan.html'
open(html,'w').write(seiten())
subprocess.run(['node','-e',f"const{{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch(),p=await b.newPage();await p.goto('file://{html}');await p.pdf({{path:'{ziel}',preferCSSPageSize:true,printBackground:true}});await b.close()}})()"],check=True)
print('ok',ziel)
