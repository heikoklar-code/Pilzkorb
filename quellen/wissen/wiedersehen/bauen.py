#!/usr/bin/env python3
# Schreibt die Wiedersehen-Texte (*.md hier) als KTW in index.html.
import re,json,glob,os
H=os.path.dirname(os.path.abspath(__file__));I=os.path.join(H,'..','..','..','index.html')
fett=lambda t:re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',t.strip())
K={}
for f in sorted(glob.glob(os.path.join(H,'*.md'))):
    k=os.path.basename(f)[:-3]
    if k=='LIESMICH': continue
    L=[]
    for z in open(f,encoding='utf-8'):
        z=z.strip()
        if m:=re.match(r'\d+\.\s+(.*)',z): L.append({'t':fett(m[1])})
        elif z.startswith('- Frage:'): L[-1]['f']=fett(z[8:])
        elif z.startswith('- ✔'):
            o=[x.strip() for x in z[2:].split('·')]
            assert o[0][0]=='✔' and len(o)==3 and all(x[0]=='✘' for x in o[1:]),(k,z)
            L[-1]['o']=[fett(x[1:]) for x in o]
    assert len(L)==7 and all('f' in x and 'o' in x for x in L),(k,len(L))
    K[k]=L
s=open(I,encoding='utf-8').read()
neu='/*KTW-START*/const KTW='+json.dumps(K,ensure_ascii=False,separators=(',',':'))+';/*KTW-END*/'
if '/*KTW-START*/' in s: s=re.sub(r'/\*KTW-START\*/.*?/\*KTW-END\*/',lambda m:neu,s,flags=re.S)
else: s=s.replace('const ktFakten=',neu+'\nconst ktFakten=',1)
open(I,'w',encoding='utf-8').write(s)
print(len(K),'Tiere:',' '.join(K))
