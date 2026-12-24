#!/usr/bin/env python3
"""Genaue Vorlagen (1024x1024) für Bilder, die die Bild-KI falsch macht. ChatGPT soll sie nur verschönern.
Aufruf: python3 quellen/vorlagen/zeichnen.py   (braucht Playwright)"""
import os,subprocess,itertools,sys
ORT=os.path.dirname(os.path.abspath(__file__))
HELL,BLAU='#e8d9b5','#3f7fc4'

def kurve(P,n=40):
    """weiche Kurve durch Punkte (x,y,z)"""
    Q=[P[0]]+P+[P[-1]];out=[]
    for i in range(1,len(Q)-2):
        a,b,c,d=Q[i-1:i+3]
        for k in range(n):
            t=k/n
            f=lambda j:.5*(2*b[j]+(-a[j]+c[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(-a[j]+3*b[j]-3*c[j]+d[j])*t**3)
            out.append((f(0),f(1),b[2]+(c[2]-b[2])*t))
    out.append(P[-1]);return out

def seile(S,hinten='',vorn='',kappen=True):
    """S: Liste (Punkte, Farbe, Dicke). Was höheres z hat, liegt oben."""
    St=[]
    for P,farbe,w in S:
        K=kurve(P)
        for i in range(len(K)-1):
            a,b=K[i],K[i+1];St.append(((a[2]+b[2])/2,a,b,farbe,w,kappen and (i==0 or i==len(K)-2)))
    St.sort(key=lambda s:s[0]);o=hinten
    for z,a,b,farbe,w,ende in St:
        l=lambda c,br,cap:f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{c}" stroke-width="{br}" stroke-linecap="{cap}"/>'
        if ende:o+=l('#33261a',w+10,'round')
        o+=l('#33261a',w+10,'butt')+l(farbe,w,'round')
    return o+vorn

# ---------- Kreuzknoten, mit rechnerischer Prüfung ----------
def kreuz_punkte():
    """Blaue Bucht (B) liegt an beiden Seiten oben, die helle (A) in der Mitte."""
    A=[(-430,-55),(-290,-55),(-205,-52),(-85,-55),(80,-120),(165,-115),(245,0),(165,115),(80,120),(-85,55),(-205,52),(-290,55),(-430,55)]
    B=[(-x,y) for x,y in A]
    def z(P,wer):
        r=[]
        for x,y in P:
            if abs(x)>160: v=0 if wer=='A' else 1
            elif abs(x)<=90: v=1 if wer=='A' else 0
            else: v=.5
            r.append((x,y,v))
        return r
    return z(A,'A'),z(B,'B')

def jones(weg):
    """weg: geschlossene Punktliste (x,y,z). Klammerpolynom mit Verwindungs-Korrektur."""
    n=len(weg);X=[]
    def schnitt(p,p2,q,q2):
        d=(p2[0]-p[0])*(q2[1]-q[1])-(p2[1]-p[1])*(q2[0]-q[0])
        if abs(d)<1e-9:return None
        t=((q[0]-p[0])*(q2[1]-q[1])-(q[1]-p[1])*(q2[0]-q[0]))/d;u=((q[0]-p[0])*(p2[1]-p[1])-(q[1]-p[1])*(p2[0]-p[0]))/d
        return (t,u) if 0<=t<1 and 0<=u<1 else None
    for i in range(n):
        for j in range(i+2,n):
            if i==0 and j==n-1:continue
            p,p2,q,q2=weg[i],weg[(i+1)%n],weg[j],weg[(j+1)%n]
            s=schnitt(p,p2,q,q2)
            if not s:continue
            zi=p[2]+(p2[2]-p[2])*s[0];zj=q[2]+(q2[2]-q[2])*s[1]
            assert abs(zi-zj)>.3,'Überkreuzung nicht eindeutig'
            a=(i+s[0],(p2[0]-p[0],p2[1]-p[1]));b=(j+s[1],(q2[0]-q[0],q2[1]-q[1]))
            X.append((a,b) if zi>zj else (b,a))   # (oben, unten)
    halte=sorted([(o[0],c) for c,(o,u) in enumerate(X)]+[(u[0],c) for c,(o,u) in enumerate(X)])
    m=len(halte);stelle={s:i for i,(s,c) in enumerate(halte)};PD=[];w=0
    for o,u in X:
        iu,io=stelle[u[0]],stelle[o[0]]
        kreuzpr=u[1][0]*o[1][1]-u[1][1]*o[1][0]
        ein,aus,oe,oa=(iu-1)%m,iu,(io-1)%m,io
        w+=1 if kreuzpr<0 else -1
        PD.append((ein,oe,aus,oa) if kreuzpr>0 else (ein,oa,aus,oe))
    poly={}
    for wahl in itertools.product((0,1),repeat=len(PD)):
        e=list(range(m))
        def f(x):
            while e[x]!=x:e[x]=e[e[x]];x=e[x]
            return x
        for (a,b,c,d),s in zip(PD,wahl):
            for x,y in (((a,b),(c,d)) if s==0 else ((a,d),(b,c))):e[f(x)]=f(y)
        kreise=len({f(x) for x in range(m)});term={len(PD)-2*sum(wahl):1}
        for _ in range(kreise-1):
            neu={}
            for k,v in term.items():
                for dk in (2,-2):neu[k+dk]=neu.get(k+dk,0)-v
            term=neu
        for k,v in term.items():poly[k]=poly.get(k,0)+v
    return {k-3*w:v*(-1)**(w%2) for k,v in poly.items() if v},len(X)

def kreuzknoten():
    A,B=kreuz_punkte()
    weg=kurve(A,12)+[(-520,240,.5),(0,300,.5),(520,240,.5)]+kurve(B,12)[::-1]+[(520,-240,.5),(0,-300,.5),(-520,-240,.5)]
    p,n=jones(weg)
    # Jones-Polynom des Kreuzknotens (zwei spiegelbildliche Kleeblattschlingen); Altweiberknoten und Diebsknoten fallen durch
    assert n==6 and p=={-12:-1,-8:1,-4:-1,0:3,4:-1,8:1,12:-1},('Kein Kreuzknoten',n,p)
    print('Kreuzknoten geprüft');return A,B

def mastwurf():
    holz='<rect x="-500" y="-95" width="1000" height="190" fill="#9a7044" stroke="#33261a" stroke-width="5"/>'
    S=[([(-10,500,0),(-20,260,0),(-60,110,0),(-105,20,0),(-140,-60,0),(-150,-118,0)],HELL,62),
       ([(-150,118,1),(-140,75,1),(-70,30,1),(0,0,1),(70,-30,1),(140,-75,1),(150,-118,1)],HELL,62),
       ([(150,118,0),(140,60,0),(105,-20,0),(60,-110,0),(20,-260,0),(10,-500,0)],HELL,62)]
    return seile(S,holz,kappen=False)

def schotstek():
    bucht=[(-85,440,.5),(-85,200,.5),(-85,40,.4),(-85,-110,.4),(-55,-200,.4),(0,-225,.4),(55,-200,.4),(85,-110,.4),(85,40,.4),(85,200,.5),(85,330,.5)]
    duenn=[(-330,-390,0),(-150,-300,0),(-30,-215,0),(-10,-135,.3),(0,-80,.7),(30,-30,1),(85,0,1),(150,25,.8),(185,70,.4),(150,105,0),(85,100,0),(0,90,0),(-85,80,0),(-150,70,.2),(-180,20,.6),(-145,-30,.9),(-85,-55,.9),(-20,-65,.2),(50,-90,.6),(85,-100,.9),(160,-115,.9),(300,-130,.9)]
    return seile([(bucht,BLAU,72),(duenn,HELL,50)])

def palstek():
    # Stehende Part von oben, kleines Auge (weiterlaufendes Seil liegt oben), große Schlaufe; das Ende liegt INNEN in der Schlaufe
    seil=[(-190,-520,.3),(-172,-340,.5),(-158,-260,.5),(-125,-130,.2),(-80,-30,.3),(0,10,.3),(80,-25,.3),(105,-90,.3),(75,-160,.3),(0,-185,.3),(-80,-155,.5),(-135,-95,.8),(-200,-25,.6),(-255,100,.5),(-225,260,.5),(-100,375,.5),(60,385,.5),(195,305,.5),(225,170,.5),(165,75,.3),(90,45,.2),(40,30,0),(15,-40,.6),(0,-110,.7),(0,-185,.9),(-25,-240,.6),(-80,-265,.2),(-180,-265,0),(-245,-305,.2),(-215,-355,.7),(-145,-360,1),(-40,-350,.8),(35,-295,.7),(55,-215,.8),(58,-170,.9),(55,-90,.7),(55,-20,.05),(55,15,.05),(65,110,.6),(80,200,.7),(85,285,.7)]
    return seile([(seil,HELL,40)])

def prusik():
    o='<rect x="-75" y="-520" width="150" height="1040" fill="#d9d4c7" stroke="#33261a" stroke-width="6"/>'
    for y in [-200,-140,-80,80,140,200]:
        o+=seile([([(-112,y-6,.5),(-60,y+4,.5),(0,y+8,.5),(60,y+4,.5),(112,y-6,.5)],BLAU,46)],kappen=False)
    # beide Schlaufenarme kommen UNTER dem senkrechten Steg hervor
    o+=seile([([(-95,-80,.3),(-50,-74,.3),(20,-68,.3),(75,-42,.5),(140,-30,.5),(260,-65,.5),(380,-60,.5),(430,0,.5),(380,60,.5),(260,65,.5),(140,30,.5),(75,42,.5),(20,68,.3),(-50,74,.3),(-95,80,.3)],BLAU,46),
              ([(-30,-196,.9),(-42,-120,.9),(-48,0,.9),(-42,120,.9),(-30,206,.9)],BLAU,46)],kappen=False)
    return o

def dachs():
    o='<rect x="-460" y="-460" width="920" height="920" rx="180" fill="#8a7258"/>'
    for i,(x,y) in enumerate([(-270,-30),(-145,-150),(0,-190),(145,-150),(270,-30)]):
        o+=f'<ellipse cx="{x}" cy="{y}" rx="58" ry="72" fill="#4a3a2a"/><ellipse cx="{x*1.28:.0f}" cy="{y-135}" rx="14" ry="30" fill="#2e2318" transform="rotate({x/12:.0f} {x*1.28:.0f} {y-135})"/>'
    return o+'<path d="M-270 160 C-280 50 -150 20 0 20 C150 20 280 50 270 160 C260 270 120 250 0 250 C-120 250 -260 270 -270 160Z" fill="#4a3a2a"/>'

def hase():
    o='<rect x="-460" y="-490" width="920" height="980" rx="200" fill="#eef2f7"/>'
    def pfote(x,y,rx,ry):
        t=''.join(f'<circle cx="{x+dx*rx:.0f}" cy="{y-ry+dy*rx:.0f}" r="{rx*.27:.0f}" fill="#7e8da3"/>' for dx,dy in [(-.75,.15),(-.27,-.25),(.27,-.25),(.75,.15)])
        return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#9aa8bc"/>'+t
    # Laufrichtung nach oben: vorn (oben) die zwei großen Hinterläufe nebeneinander, dahinter die kleinen hintereinander
    return o+pfote(-150,-190,85,190)+pfote(150,-190,85,190)+pfote(-10,165,52,70)+pfote(15,355,52,70)

def falter():
    o=''
    for s in (1,-1):
        o+=f'<g transform="scale({s} 1)"><path d="M20 -30 C60 40 230 60 300 160 C310 270 170 290 90 230 C40 180 20 80 20 -30Z" fill="#c4596a" stroke="#33261a" stroke-width="5"/>'
        o+='<circle cx="175" cy="170" r="58" fill="#20242c"/><circle cx="175" cy="170" r="38" fill="#4f86c6"/><circle cx="175" cy="170" r="14" fill="#20242c"/>'
        o+='<path d="M25 -90 C130 -170 330 -250 470 -250 C440 -190 420 -170 390 -130 C420 -110 400 -70 330 -40 C220 10 100 20 25 -10Z" fill="#8c7562" stroke="#33261a" stroke-width="5"/>'
        o+='<path d="M50 -70 C170 -130 300 -190 440 -240 M70 -30 C180 -50 260 -80 370 -125" stroke="#5e4b3c" stroke-width="12" fill="none"/>'
        o+='<path d="M15 -170 C50 -240 90 -280 140 -300" stroke="#5e4b3c" stroke-width="13" fill="none" stroke-linecap="round"/></g>'
    return o+'<ellipse cx="0" cy="-140" rx="42" ry="45" fill="#6b5545"/><ellipse cx="0" cy="-55" rx="55" ry="75" fill="#7a6250"/><path d="M-48 0 C-60 140 -25 270 0 290 C25 270 60 140 48 0Z" fill="#8a7260" stroke="#33261a" stroke-width="4"/>'

def bilder():
    A,B=kreuzknoten()
    return {'knoten_kreuz':seile([(A,HELL,50),(B,BLAU,50)]),'knoten_mastwurf':mastwurf(),'knoten_schot':schotstek(),
            'knoten_palstek':palstek(),'knoten_prusik':prusik(),'dachs_spur':dachs(),'hase_spur':hase(),'abendpfauenauge':falter()}

sys.dont_write_bytecode=True
if __name__=='__main__':
    B=bilder()
    for n,i in B.items():
        open(f'{ORT}/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="-512 -512 1024 1024"><rect x="-512" y="-512" width="1024" height="1024" fill="#fff"/>{i}</svg>')
    js="const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1024,height:1024}});for(const n of process.argv.slice(1)){await p.goto('file://'+n+'.svg');await p.screenshot({path:n+'.png'})}await b.close()})()"
    subprocess.run(['node','-e',js,*[f'{ORT}/{n}' for n in B]],check=True)
    for n in B:os.remove(f'{ORT}/{n}.svg')
