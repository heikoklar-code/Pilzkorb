# Schrittbild nur dort zeigen, wo es zum Gemüse/Obst passt (z. B. keine Kirschen bei Bohnen).
# Aufruf im Projektordner, nach einbauen.py: python3 -I quellen/werkstatt/vorrat/bilder_passend.py [index.html]
import sys
ziel=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(ziel,encoding='utf-8').read()
def ersetze(alt,neu,n=1):
    global s
    assert s.count(alt)==n,f'Stelle nicht eindeutig gefunden: {alt[:60]}'
    s=s.replace(alt,neu)
assert 'const EI_NUR=' not in s,'schon eingebaut'
ersetze("const eiBild=t=>{const b=EI_SB.find(([r])=>r.test(t));return b?",
 "const EI_NUR={ei_s_fuellen:'kirschen sauerkirschen',ei_s_deckel:'kirschen sauerkirschen',ei_s_kessel:'kirschen sauerkirschen',ei_s_abkuehlen:'kirschen sauerkirschen',ei_s_lake:'sauremoehren',ei_s_beschweren:'saurebohnen',ei_s_salzen:'kraut',ei_s_stampfen:'kraut','hg_apfelstechen_2':'apfelringe'};\nconst eiBild=(t,k)=>{const b=EI_SB.find(([r,i])=>r.test(t)&&(EI_NUR[i]||'').split(' ').includes(k));return b?")
ersetze("eiBild(e.s[ei.n-1])","eiBild(e.s[ei.n-1],ei.k)")
ersetze("eiBild(KSCHRITT[kr.n-1])","eiBild(KSCHRITT[kr.n-1],'kraut')")
open(ziel,'w',encoding='utf-8').write(s)
print('eingebaut')
