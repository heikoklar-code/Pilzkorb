#!/usr/bin/env python3
"""Gemeinsamer Zeichner für die Baupläne: Maßmodell (mm), Bilder mit Tiefenpuffer, Maßzeichnungen,
Prüfungen (Platz fürs Werkzeug hinter jeder Schraube, keine Teile ineinander) und die PDF.
Aufruf eines Plans: NODE_PATH=$(npm root -g) python3 PLAN.py ZIEL.pdf"""
import base64,io,math,subprocess,sys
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
def rund(axis,cu,cv,r,a,b,n=14):
    return prism(axis,[(cu+r*math.cos(t),cv+r*math.sin(t)) for t in np.linspace(0,2*math.pi,n+1)[:-1]],a,b)
def profil(punkte,n=16,step=1,kind='holz'):
    '''Drehkörper um die x-Achse: punkte = [(x, Radius), ...]'''
    for (x0,r0),(x1,r1) in zip(punkte,punkte[1:]):
        ring=lambda x,r:[(x,r*math.cos(t),r*math.sin(t)) for t in np.linspace(0,2*math.pi,n+1)[:-1]]
        A,B=ring(x0,r0),ring(x1,r1)
        add(step,[A,B]+[[A[i],A[(i+1)%n],B[(i+1)%n],B[i]] for i in range(n)],kind)
def stab(p,q,r,n=8):
    """runder Stab von Punkt p nach Punkt q"""
    p=np.array(p,float); q=np.array(q,float); d=(q-p)/np.linalg.norm(q-p)
    u=np.cross(d,(0,0,1.) if abs(d[2])<.9 else (1.,0,0)); u/=np.linalg.norm(u); v=np.cross(d,u)
    ring=[r*(math.cos(t)*u+math.sin(t)*v) for t in np.linspace(0,2*math.pi,n+1)[:-1]]
    A=[tuple(p+w) for w in ring]; B=[tuple(q+w) for w in ring]
    return [A,B]+[[A[i],A[(i+1)%n],B[(i+1)%n],B[i]] for i in range(n)]
FARBE={'holz':(222,190,140),'holz2':(198,162,114),'dunkel':(160,122,84),'loch':(70,45,25),'keil':(196,160,110),'dach0':(186,146,100),'dach1':(170,130,88),'stock':(140,100,60),'schnur':(90,70,45),'stamm':(120,88,58),'korn':(196,150,60),
 'stoff':(232,222,196),'metall':(150,154,160),'halm':(206,176,112),'stein':(176,170,158),'schotter':(150,146,136),'laub':(166,112,52),'stroh':(224,192,112),'glas':(196,220,226),'erde':(104,76,52),'blatt':(96,130,60),'weide':(176,128,72)}
NEU={k:tuple(int(a*.3+b*.7) for a,b in zip(v,(240,140,40))) for k,v in FARBE.items()}
for _k in ('loch','stamm','korn','erde','blatt'): NEU[_k]=FARBE[_k]
# ---------- Zeichner mit Tiefenpuffer
def render(upto,neu,punkte=(),az=-38,el=24,W=1500,H=1150,nur=None,fit=None,weg=()):
    a,e=math.radians(az),math.radians(el)
    fw=np.array([-math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),-math.sin(e)])
    rt=np.array([math.cos(a),math.sin(a),0.]); up=np.cross(rt,fw)
    parts=[p for p in PARTS if (p[0]<=upto and (nur is None or p[0] in nur) and p[1] not in weg)]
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
            if (kind in('stamm','stock','halm') or len(faces)>8) and fi>1:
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
def drin(pt,faces):
    cen=np.mean([v for f in faces for v in f],axis=0)
    for f in faces:
        A=np.array(f,float); n=np.zeros(3)
        for i in range(len(A)): n+=np.cross(A[i],A[(i+1)%len(A)])
        n/=np.linalg.norm(n)
        if n@(A.mean(0)-cen)<0: n=-n
        if n@(pt-A.mean(0))>-.2: return False
    return True

def pruefe(schritte,laenge=230):
    '''Hinter jedem Schraubenkopf müssen 230 mm frei sein (Schraube und Schraubendreher).'''
    schlecht=[]
    for i,st in enumerate(schritte,1):
        nur=st.get('nur'); weg={'korn','loch'}|set(st.get('offen',()))
        da=[p for p in PARTS if p[0]<=i and (nur is None or p[0] in nur) and p[1] not in weg]
        for q,n in st.get('schrauben',[]):
            q=np.array(q,float); n=np.array(n,float); n/=np.linalg.norm(n)
            for t in range(4,laenge,4):
                tr=[(p[0],p[1]) for p in da if drin(q+n*t,p[2])]
                if tr: schlecht.append((i,tuple(float(v) for v in q),t,tr[0])); break
    return schlecht
def passung(ohne=('loch','korn','schnur','blatt','erde','laub')):
    '''Keine zwei Teile dürfen ineinander stecken (Stichproben im gemeinsamen Kasten).'''
    da=[p for p in PARTS if p[1] not in ohne]; rng=np.random.default_rng(1); schlecht=[]
    box_=[(np.min([v for f in p[2] for v in f],axis=0),np.max([v for f in p[2] for v in f],axis=0)) for p in da]
    for i in range(len(da)):
        for j in range(i+1,len(da)):
            lo=np.maximum(box_[i][0],box_[j][0])+.6; hi=np.minimum(box_[i][1],box_[j][1])-.6
            if np.any(hi<=lo): continue
            n=sum(1 for q in rng.uniform(lo,hi,(200,3)) if drin(q,da[i][2]) and drin(q,da[j][2]))
            if n>6: schlecht.append((da[i][0],da[i][1],da[j][0],da[j][1],n,[round(float(v)) for v in (lo+hi)/2]))
    return schlecht
def zuschnitt(teile,rest=()):
    '''teile: (Name, Punkte in mm, [Maße (a,b,Versatz,Text)], Maßstab). rest: Zeilen für Teile ohne Zeichnung.'''
    g=Svg(700,100,1,0,0); cur=14
    for name,pts,dims,sc in teile:
        g.sc=1; g.ox=0; g.oy=0; g.text(14,-cur,name,'start',13,bold=True)
        h=(max(v for u,v in pts)-min(v for u,v in pts))*sc; y=cur+32+h; cur=y+40
        g.sc=sc; g.ox=60; g.oy=y; g.poly(pts)
        for dm in dims: g.mass(*dm)
    g.sc=1; g.ox=0; g.oy=0
    for t in rest: g.text(14,-cur,t,'start',13,bold=True); cur+=20
    g.h=int(cur)+4
    return g.out()
def brett(name,l,b,sc=1.0,dicke=None):
    '''rechteckiges Teil l × b mit beiden Maßen'''
    sc=min(sc,540/l,190/b)
    return (name,[(0,0),(l,0),(l,b),(0,b)],[((0,b),(l,b),10,str(l)),((l,0),(l,b),-24,str(b))],sc)
def pfeile(g,liste):
    '''rote Schraubpfeile in einer 2D-Zeichnung: (u1,v1,u2,v2,Text,tu,tv)'''
    for u1,v1,u2,v2,t,tu,tv in liste:
        (a,b),(c,d)=g.p(u1,v1),g.p(u2,v2)
        g.e.append(f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="#b00" stroke-width="3" marker-end="url(#r)"/>')
        if t: g.text(tu,tv,t)
def fertig(g):
    return g.out().replace('<defs>','<defs><marker id="r" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="#b00"/></marker>')
HAND={'Anreißen': 'Maß mit dem Zollstock abtragen und mit einem kleinen Haken markieren. Den Winkel an die Kante legen und die Linie durchziehen. Ein Kreuz auf die Seite, die Abfall wird.', 'Sägen': 'Das Holz mit der Zwinge festspannen. Den Daumennagel als Führung neben die Linie stellen, die Säge zwei-, dreimal leicht zu dir ziehen, dann ruhig und ohne Druck sägen. Auf der Abfallseite der Linie bleiben, sonst wird das Teil um die Blattdicke zu kurz. Am Ende das Abfallstück festhalten, damit nichts ausreißt.', '45°-Schnitt (Gehrung)': 'Die Leiste in die Gehrungslade legen, an die hintere Wand drücken und die Säge in den 45°-Schlitz setzen. Vorher auf der Leiste andeuten, in welche Richtung die Schräge laufen soll.', 'Vorbohren und ansenken': 'Durch das Teil unter dem Schraubenkopf so dick bohren wie die Schraube, in das Teil darunter dünner: bei 3-mm-Schrauben 2 mm, bei 4-mm-Schrauben 3 mm, bei 5-mm-Schrauben 3,5 mm. Mit dem Senker eine kleine Mulde machen, damit der Kopf bündig sitzt. So spaltet nichts.', 'Schrauben': 'Teile zusammenpressen (Zwinge), Schraube gerade ansetzen, mit Druck langsam eindrehen und aufhören, sobald der Kopf bündig ist.', 'Schleifen': 'Nach dem Sägen alle Kanten mit 80er, dann 120er Papier um einen Holzklotz brechen, immer in Faserrichtung.'}
CSS='<style>svg{max-height:232mm}@page{size:A4;margin:12mm 13mm}body{font:11.5pt/1.4 Arial,sans-serif;color:#222;margin:0}h1{font-size:20pt;margin:0 0 4px}h2{font-size:14pt;margin:0 0 6px;border-bottom:2px solid #8a5a32;padding-bottom:3px}h3{font-size:12pt;margin:8px 0 3px}\ntable{border-collapse:collapse;width:100%;font-size:10.5pt}td,th{border:1px solid #999;padding:2px 6px;text-align:left;vertical-align:top}section{break-after:page}section:last-child{break-after:auto}img{display:block;width:100%}ol{margin:4px 0;padding-left:20px}li{margin-bottom:3px}.k{color:#555;font-size:10pt}.s{break-inside:avoid;margin-bottom:6px}.s img{width:78%;margin:0 auto}</style>'

def tabelle(k,zeilen): return '<table><tr>'+''.join(f'<th>{c}</th>' for c in k)+'</tr>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in z)+'</tr>' for z in zeilen)+'</table>'
def bild(src,br='88%'): return f'<img src="{src}" style="width:{br};margin:0 auto">'
def block(svg,br='90%'): return f'<div style="width:{br};margin:0 auto">{svg}</div>'
def baue(P):
    '''P: titel, einleitung, hinweise, titelbild, holz, schrauben, ausserdem, werkzeug, handgriffe, eigene,
    zeichnungen [[(Titel,svg,Breite,Erklärung)]], zuschnitt, schritte'''
    f=pruefe(P['schritte']); print('Schrauben ohne Platz:',f or 'keine'); assert not f
    q=passung(P.get('ohne_passung',('loch','korn','schnur','blatt','erde','laub'))); print('Teile ineinander:',q[:8] or 'keine'); assert not q
    H=['<!doctype html><meta charset="utf-8">',CSS]
    tb=dict(upto=99,neu=(),az=-38,el=22,W=1400,H=1100); tb.update(P.get('titelbild',{}))
    H.append(f"<section><h1>{P['titel']}</h1><p>{P['einleitung']}</p>{bild(render(**tb),'78%')}"+''.join(f'<p class="k">{t}</p>' for t in P['hinweise'])+'</section>')
    M="<section><h2>Materialliste</h2><h3>"+P.get('matkopf','Holz und Werkstoffe')+"</h3>"+tabelle(['Teil','Stück','Maße (mm)','Einkaufen'],P['holz'])
    if P.get('schrauben'): M+='<h3>Schrauben (Edelstahl, Holzschrauben mit Senkkopf)</h3>'+tabelle(['Größe','gebraucht','kaufen','wofür'],P['schrauben'])
    if P.get('ausserdem'): M+=f"<h3>Außerdem</h3><p>{P['ausserdem']}</p>"
    H.append(M+f"<h3>Werkzeug</h3><p>{P['werkzeug']}</p></section>")
    hh={**HAND,**P.get('eigene',{})}
    H.append('<section><h2>Handgriffe, die du hier brauchst</h2>'+''.join(f'<h3>{n}</h3><p>{hh[n]}</p>' for n in P['handgriffe'])+'</section>')
    nr=0
    for seite in P.get('zeichnungen',[]):
        t_=''
        for z in seite:
            nr+=1; t_+=f'<h2>Zeichnung {nr}: {z[0]}</h2>{block(z[1],z[2])}'+(f'<p class="k">{z[3]}</p>' if len(z)>3 else '')
        H.append(f'<section>{t_}</section>')
    if P.get('zuschnitt'): H.append(f"<section><h2>Zuschnitt: alle Teile</h2>{block(P['zuschnitt'],'82%')}<p class=\"k\">Die Teile sind nicht alle im selben Maßstab gezeichnet, es gilt immer die Zahl.</p></section>")
    for i,st in enumerate(P['schritte'],1):
        if st.get('svg'): b=block(st['svg'],st.get('breite','92%'))
        else:
            kw=dict(upto=i,neu=st.get('neu',(i,)),nur=st.get('nur'),weg=st.get('weg',()),az=-38,el=24,W=1400,H=1000,punkte=st.get('schrauben',[])); kw.update(st.get('blick',{}))
            b=bild(render(**kw),st.get('breite','88%'))
        k=st.get('teile','')
        if not st.get('svg'): k+=(' Orange = neu in diesem Schritt.' if st.get('neu',(i,)) and any(p_[0]==i for p_ in PARTS) else '')+(' Rote Pfeile zeigen, von wo geschraubt wird (hinten liegende sind nicht zu sehen).' if st.get('schrauben') else '')
        H.append(f'<section><h2>Schritt {i}: {st["titel"]}</h2><p class="k">{k}</p>{b}<ol>'+''.join(f'<li>{t}</li>' for t in st['text'])+'</ol></section>')
    ziel=sys.argv[1]; html=ziel.split('/')[-1][:-4]; html=f'/tmp/{html}.html'
    open(html,'w').write(''.join(H))
    subprocess.run(['node','-e',f"const{{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch(),p=await b.newPage();await p.goto('file://{html}');await p.pdf({{path:'{ziel}',preferCSSPageSize:true,printBackground:true}});await b.close()}})()"],check=True)
    print('ok',ziel)
