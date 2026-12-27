#!/usr/bin/env python3
"""Obstwiese Fassung 3: gemalte Hintergründe (Obstwiese/Hecke je Jahreszeit) und die 24 Bilder ob_*.
Aufruf: python3 -I quellen/werkstatt/obst/einbauen3.py index.html   (setzt Fassung 2 voraus, nur einmal)"""
import re,sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
a=s.index('// ===== Streuobstwiese: Obstb'); e=s.find('// ===== Gaststube: Gerichte aus dem Lager servieren',a)
if e<0: e=len(s)
b=s[a:e]
assert 'obBild' not in b,'Fassung 3 ist schon drin'
def r(alt,neu,n=1):
    global b
    assert b.count(alt)==n,(alt,b.count(alt))
    b=b.replace(alt,neu)

# 1) Hintergründe: eigener Aufruf, der nach zeig() das Jahreszeitenbild dahinterlegt
n=len(re.findall(r'(?<![\w$])zeig\(',b))
b=re.sub(r'(?<![\w$])zeig\(','obstZ(',b)
assert n>=5,n
r(",bg:'garten_eigen'}",'}',2)
r("let oFrage=null,oPlatz=-1,oTeil=0;","""let oFrage=null,oPlatz=-1,oTeil=0;
const obstZ=(html,bild,o)=>{zeig(html,bild,o);$('fundP').style.backgroundImage=`url(img/${SCN[sea()]}/${oTeil?'hecke':'obstwiese'}.jpg)`};
// Bilder: Namen mit "ob_" sind Obstbilder, alles andere wie bisher
const obBild=x=>x.startsWith('ob_')?`<div class="nbIc" aria-hidden="true"><img src="img/motive/${x}.webp" alt=""></div>`:nbBild(x);
const OBIMG={hage:'ob_hagebutte'},obName=a=>OBIMG[a]||'ob_'+a;
const obMini=b=>`<img class="obK" src="img/motive/${st.lvl-b.m<3?'ob_jungbaum':obName(b.a)}.webp" alt="">`;
// Auf welcher Art das Krankheitsbild aufgenommen ist
const OKBILD={feuerbrand:['birne','an der Birne'],schorf:['apfel','am Apfel'],mehltau:['apfel','am Apfel'],spitzen:['sauerkirsche','an der Sauerkirsche'],faeule:['apfel','am Apfel'],krebs:['apfel','am Apfel'],rost:['birne','an der Birne'],wickler:['apfel','am Apfel'],spanner:['apfel','am Apfel'],fliege:['kirsche','an der Süßkirsche'],bohrer:['hasel','an der Hasel']};""")
r("</div>`,nbBild(bild),obstBack)};\nconst obstSagen","</div>`,obBild(bild),obstBack)};\nconst obstSagen")
r("obstZ(t,nbBild(bild),obstBack)","obstZ(t,obBild(bild),obstBack)")

# 2) Wiese und Hecke: kleines Bild im Feld, großes Bild links
r("`${O.ic} ${O.f} ernten`","`${obMini(b)}${O.f} ernten`")
r("`🔍 ${O.n}: nachsehen`","`${obMini(b)}${O.n}: 🔍 nachsehen`")
r("`${O.ic} ${O.n}: ${p[1]}`","`${obMini(b)}${O.n}: ${p[1]}`")
r('<span class="beet">${O.ic} ${O.n}:','<span class="beet">${obMini(b)}${O.n}:')
r(".obstT>*{",".obK{width:30px;height:30px;object-fit:contain;vertical-align:middle;margin-right:3px}.obstT>*{")
r("nbBild(oTeil?'🌿':'🌳'),obstZu","'<i class=\"obWeg\"></i>',obstZu")
r("<style>.obstG>*{","<style>#fundP .celeImg:has(.obWeg){display:none}#fundP .bubble:has(.obstG){padding-top:5px!important;padding-bottom:5px!important;margin-bottom:0!important}#fundP .nbG.obstG,#fundP .nbG.obstT{margin:4px 0!important}#fundP .card:has(.obWeg) .go[data-fund]{min-height:36px!important;padding-top:4px!important;padding-bottom:4px!important}.obstG>*{")
r("`${OBST[k].ic} ${OBST[k].n}${obstAnz(k)?' ('+obstAnz(k)+')':''}`","`<img class=\"obK\" src=\"img/motive/${obName(k)}.webp\" alt=\"\">${OBST[k].n}${obstAnz(k)?' ('+obstAnz(k)+')':''}`")
r('<div class="nbG obstW">','<style>.obK{width:30px;height:30px;object-fit:contain;vertical-align:middle;margin-right:3px}</style><div class="nbG obstW">')
r("nbBild('🌱'),obstBack","obBild('ob_jungbaum'),obstBack")

# 3) Ernte: der Baum, den man aberntet
r("""obstSagen(ok?'<b>Richtig, +2 Wissen.</b>':`„Nicht ganz. Merk dir: <b>${richtig}</b>.“`,'🧑‍🌾')})};""",
  """obstSagen(ok?'<b>Richtig, +2 Wissen.</b>':`„Nicht ganz. Merk dir: <b>${richtig}</b>.“`,'🧑‍🌾')},obName(b.a))};""")

# 4) Krankheiten: Bild des Schadens bei beiden Fragen
r("const K=OKRANK[b.k],andere","const K=OKRANK[b.k],bk='ob_k_'+b.k,wo=OKBILD[b.k][0]===b.a?'':` <small>(Das Bild zeigt es ${OKBILD[b.k][1]}.)</small>`,andere")
r("`<b>${OBST[b.a].n}:</b> ${K.z}`","`<b>${OBST[b.a].n}:</b> ${K.z}${wo}`")
r("return obstSagen('„Schau noch einmal genau hin.“ Der Baum wartet auf der Wiese.','🧑‍🌾')}","return obstSagen('„Schau noch einmal genau hin.“ Der Baum wartet auf der Wiese.',bk)}")
r("""Diesmal trägt der Baum etwas weniger.`,'🧑‍🌾')}})})};""","""Diesmal trägt der Baum etwas weniger.`,'🧑‍🌾')}},bk)},bk)};""")

# 5) Obstkeller
r("nbBild('🧺'),obstBack","obBild('ob_keller'),obstBack")
r("},'🧺')},'🧺')};","},'ob_keller')},'ob_keller')};")
open(p,'w',encoding='utf-8').write(s[:a]+b+s[e:])
print('Obstwiese Fassung 3 eingesetzt')
