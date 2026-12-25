import sys,json,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from daten3 import E
def wahl(x):
    if isinstance(x,str):
        if '~' in x:
            n,a=x.split('~'); return n if os.path.exists('/home/user/pilzkorb/img/motive/'+n+'.webp') else a
        return x
    if isinstance(x,dict): return {k:wahl(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)): return type(x)(wahl(v) for v in x)
    return x
E=[wahl(x) for x in E]
H='/home/user/pilzkorb/quellen/werkstatt/heilkunde'
def pr(x): return repr(x)
o=['# -*- coding: utf-8 -*-','"""Heilkunde Stufe 3 "Hausmittel aus der Küche" (Informationstexte, noch nicht im Spiel). Aufbau wie stufe5.py."""',
'def r(k, n, bilder, wald, dazu, schritte, falsch, oma, text):',"    return {'k': k, 'n': n, 'img': bilder[-1], 'bilder': bilder, 'w': wald, 'z': dazu, 's': schritte, 'f': falsch, 'o': oma, 't': text}",'',
"NAME = 'Hausmittel aus der Küche'",
"EINLEITUNG = ['Vieles, was hilft, steht längst in der Küche: Zwiebeln, Kartoffeln, Quark, Kohl, ein Topf heißes Wasser.',","    'Hausmittel können angenehm sein und gut tun. Sie ersetzen aber keinen Arzt. Probier Wärme immer zuerst an deinem eigenen Unterarm, und denk daran: Kleine Kinder und alte Menschen spüren Hitze oft anders als du.']",'','STUFE = [']
for x in E:
    o.append(' r(%s, %s, %s, {},'%(pr(x['k']),pr(x['n']),pr(x['bilder'])))
    for f in ('z','s','f'): o.append('   %s,'%pr(x[f]))
    o.append('   %s,'%pr(x['o'])); o.append('   [%s]),'%',\n    '.join(pr(t) for t in x['t']))
o.append(']')
open(H+'/stufe3.py','w').write('\n'.join(o)+'\n')
l=['# -*- coding: utf-8 -*-','"""Wissen und Lernkontrolle zu Stufe 3. Je Eintrag 3 Merksätze und 3 Fragen (Frage, richtig, falsch, falsch)."""','LERNEN = {']
for x in E:
    l.append(' %s: (%s, [\n   %s]),'%(pr(x['k']),pr(x['merk']),',\n   '.join(pr(tuple(q)) for q in x['fragen'])))
l.append('}'); open(H+'/lernen3.py','w').write('\n'.join(l)+'\n')
for x in E:
    bez=['; '.join(x['z'])]
    hg=x['griff']
    for s in x['schritte']:
        pass
    j={'name':x['n'],'dauer':x['dauer'],'oma':x['oma'],'lob':x['lob'],
       'bereit':{'zutaten':', '.join(x['z']),'geraete':x['geraete']}}
    j['schritte']=x['schritte']
    j['handgriff']={'name':hg[0],'titel':hg[1],'bilder':[list(b) for b in hg[2]]}
    # Handgriff-Knopf am ersten passenden Schritt
    erste=hg[2][0][0]
    for s in j['schritte']:
        if any(b==n for b in s['b'] for n,_ in hg[2]): s['hg']=1; break
    j['zutaten']=x['z']; j['falsch']=x['falsch']; j['fragen']=x['mit']; j['merkfrage']=x['merkfrage']; j['warum']=x['warum']
    namen={'fertig':x['bilder'][-1] if x['k'] not in ('fussbad',) else 'hk3_fuss_socken','bereit':'hk3_%s_bereit'%x['k']}
    if x['k']=='kirschkern': namen['fertig']=wahl('hk3_kern_kissen~kirschkernkissen')
    if x['k']=='zwiebelsirup': namen['fertig']='hk3_sirup_fertig'
    if x['k'] in ('wadenwickel',): namen['fertig']='wadenwickel'
    if x['k']=='haferbad': namen['fertig']='haferstroh'
    if x['k']=='zwiebelsack': namen['fertig']='zwiebelsaeckchen'
    for s in j['schritte']:
        for b in s['b']: namen[b]=b
    for b,_ in hg[2]: namen[b]=b
    for q in j['fragen']:
        for op in q['o']: namen[op['b']]=op['b']
    j['bilder']=namen
    open(H+'/muster/anwendungen/%s.json'%x['k'],'w').write(json.dumps(j,ensure_ascii=False,indent=1)+'\n')
m=os.path.abspath(H+'/../../../img/motive')
alle=set()
for x in E:
    j=json.load(open(H+'/muster/anwendungen/%s.json'%x['k']))
    alle|=set(j['bilder'].values())|set(x['bilder'])
fehl=sorted(a for a in alle if not os.path.exists(m+'/'+a+'.webp'))
print(len(E),len(fehl),fehl)
print('vorhanden:',' '.join(sorted(alle-set(fehl))))
