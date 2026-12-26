// ---------- Opas Werkbank: Baupläne, Material, Bauen wie beim Kochen, Verkaufen ----------
// Material: was man sammelt (Reisig, Schilf, Weide, Zapfen, Federn) und was man für Taler holt
const MAT={reisig:{img:'reisigbuendel',n:'Reisig',e:'Bündel',wo:'im Wald bei den dürren Ästen'},schilf:{img:'mat_schilf',n:'Schilfrohr',e:'Bund',wo:'auf der feuchten Wiese, Oktober bis Februar'},
  weide:{img:'weidenruten',n:'Weidenruten',e:'Bund',wo:'auf der feuchten Wiese und an der Hecke, Oktober bis Februar'},
  bretter:{img:'mat_bretter',n:'Bretter und Leisten',e:'Stück',t:4},draht:{img:'mat_draht',n:'Draht',e:'Rolle',t:2},schnur:{img:'mat_schnur',n:'Schnur',e:'Knäuel',t:2},leinen:{img:'mat_leinen',n:'Leinen',e:'Tuch',t:4},stroh:{img:'strohbuendel',n:'Stroh',e:'Bund',t:2},klinge:{n:'Hobelklinge vom Schmied',e:'Stück',t:6},rundholz:{n:'Buchenholz',e:'Stück',t:3},fenster:{img:'mat_fenster',n:'Altes Fenster',e:'Stück',t:10}};
const matSt=()=>st.mat=st.mat||{};
const matDa=k=>matSt()[k]||0;
const matZu=k=>{const n=st.hofbau&&st.hofbau.korb?2:1;matSt()[k]=matDa(k)+n;return n};

// Zeichnungen: Baupläne mit Maßen, alles in cm
const zR=(x,y,w,h,f='#e3c48a',r=2)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${f}" stroke="#5a3a1e" stroke-width="1.6"/>`;
const zL=(x1,y1,x2,y2,c='#5a3a1e',w=1.6)=>`<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${c}" stroke-width="${w}" stroke-linecap="round"/>`;
const zP=(d,f='#e3c48a',w=1.6)=>`<path d="${d}" fill="${f}" stroke="#5a3a1e" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"/>`;
const zC=(x,y,r,f='#3a2410')=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${f}" stroke="#5a3a1e" stroke-width="1.2"/>`;
const zT=(x,y,t,a='middle',s=12,c='#3a2410')=>`<text x="${x}" y="${y}" text-anchor="${a}" font-size="${s}" font-family="Grandstander,sans-serif" font-weight="700" fill="${c}">${t}</text>`;
// Maßlinie: waagrecht oder senkrecht, Zahl daneben
const zM=(x1,y1,x2,y2,t)=>{const v=x1===x2,B='#1f567a';
  return zL(x1,y1,x2,y2,B,1.1)+(v?zL(x1-4,y1,x1+4,y1,B,1.1)+zL(x2-4,y2,x2+4,y2,B,1.1)+`<g transform="translate(${x1-5} ${(y1+y2)/2}) rotate(-90)">${zT(0,0,t,'middle',11,B)}</g>`
   :zL(x1,y1-4,x1,y1+4,B,1.1)+zL(x2,y2-4,x2,y2+4,B,1.1)+zT((x1+x2)/2,y1-5,t,'middle',11,B))};
const zBlatt=(n,inhalt)=>`<svg class="plan" viewBox="0 0 340 250" role="img" aria-label="Bauplan ${n}"><rect width="340" height="250" rx="10" fill="#f6ecca"/><rect x="5" y="5" width="330" height="240" rx="7" fill="none" stroke="#8a5a32" stroke-width="1.5"/>${zT(14,22,'Bauplan: '+n,'start',13,'#8a3b12')}${inhalt}</svg>`;
const ZEICH={
  nist:()=>zT(80,42,'von vorn','middle',11)+zT(245,42,'von der Seite','middle',11)+
    zP('M40 72 L120 72 L120 200 L40 200 Z')+zP('M30 72 L80 52 L130 72 Z','#b98a52')+zC(80,104,11)+zM(40,216,120,216,'13')+zM(24,72,24,200,'25')+zM(140,104,140,200,'17 oder mehr')+zT(80,132,'Loch 3,2 cm')+
    zP('M200 78 L262 66 L262 210 L200 200 Z')+zP('M188 76 L276 58 L278 68 L190 86 Z','#b98a52')+zL(262,66,262,214,'#5a3a1e',5)+zM(200,226,262,226,'17')+zM(292,66,292,210,'28')+zM(180,86,180,200,'25')+zT(170,243,'Bretter 2 cm stark, Boden 13 × 13 mit vier kleinen Löchern','middle',10.5),
  insekt:()=>zT(92,42,'von vorn','middle',11)+zT(258,42,'Schnitt durch einen Halm','middle',11)+
    zP('M22 92 L92 54 L162 92 Z','#b98a52')+zR(32,92,120,118,'#c9a06a')+zR(40,100,104,50,'#e8d3a0')+[0,1,2,3,4,5,6].map(i=>zC(48+i*15,112,5)+zC(55+i*14,128,4)+zC(48+i*15,141,3)).join('')+
    zR(40,156,104,46,'#a9743f')+[0,1,2,3,4].map(i=>zC(52+i*20,170,2+i*.6)+zC(62+i*19,188,3)).join('')+zM(32,226,152,226,'30')+zM(14,92,14,210,'30')+
    zR(196,86,122,22,'#e8d3a0',10)+zL(302,86,302,108,'#5a3a1e',5)+zT(250,101,'hohl','middle',10)+zM(196,126,318,126,'10 bis 20')+zT(302,78,'Knoten hinten','end',10.5)+zT(196,78,'offen','start',10.5)+
    zT(258,158,'Halme: 3 bis 9 mm weit','middle',11)+zT(258,176,'Hartholz: 3 bis 8 mm','middle',11)+zT(258,194,'Abstand: 1 bis 2 cm','middle',11)+zT(258,212,'Kasten 18 tief, hinten zu','middle',11),
  rahmen:()=>zT(100,42,'von oben','middle',11)+zT(266,42,'von der Seite','middle',11)+
    zR(30,62,150,110,'#c9a06a')+zR(42,74,126,86,'#f4efe0')+[1,2,3,4,5,6,7].map(i=>zL(42+i*16,74,42+i*16,160,'#cbbf9f',.7)).join('')+[1,2,3,4].map(i=>zL(42,74+i*17,168,74+i*17,'#cbbf9f',.7)).join('')+zT(105,120,'Leinen straff')+zM(30,192,180,192,'60')+zM(18,62,18,172,'40')+
    zR(212,106,110,16,'#c9a06a')+zL(218,104,316,104,'#e8e0c8',3)+zR(216,122,14,34,'#a9743f')+zR(304,122,14,34,'#a9743f')+zM(332,122,332,156,'5')+zT(266,96,'Kräuter in einer Lage','middle',10.5)+zT(266,180,'Luft kommt von unten','middle',10.5)+zT(170,232,'4 Leisten, 3 × 5 cm, unbehandelt, die Ecken verschraubt','middle',11),
  igel:()=>zT(170,42,'Schnitt durch den Haufen','middle',11)+
    zP('M24 204 Q40 70 170 62 Q300 70 316 204 Z','#b0793a')+zP('M58 204 Q74 106 170 100 Q266 106 282 204 Z','#8c6a3c')+zP('M96 204 Q108 144 170 140 Q232 144 244 204 Z','#f0d9a0')+
    zL(100,148,240,150,'#4a2f16',7)+zL(112,160,150,128,'#4a2f16',5)+zL(228,162,192,128,'#4a2f16',5)+zL(70,126,130,96,'#6b4522',2.5)+zL(214,98,272,132,'#6b4522',2.5)+zL(150,88,198,80,'#6b4522',2.5)+
    zT(170,180,'Höhle mit Stroh','middle',11)+zT(170,118,'dicke Äste','middle',11,'#fff')+zT(170,78,'Laub und Reisig','middle',11,'#fff')+zR(34,184,28,20,'#3a2410')+zM(34,178,62,178,'10 × 10')+zM(24,222,316,222,'etwa 150 breit')+zM(330,62,330,204,'etwa 80')+zT(170,243,'schattig, ruhig, Eingang weg vom Wetter','middle',10.5),
  futter:()=>zT(110,42,'von vorn','middle',11)+zT(266,42,'darauf achten','middle',11)+
    zP('M34 86 L112 46 L190 86 L182 96 L112 62 L42 96 Z','#b98a52')+zR(60,86,10,108)+zR(154,86,10,108)+zR(82,90,60,90,'#dbeef2')+[0,1,2,3,4,5,6,7,8].map(i=>zC(90+(i%3)*22,140+Math.floor(i/3)*12,3,'#d8a03c')).join('')+zR(44,194,136,14)+
    zM(44,226,180,226,'30')+zM(150,180,150,194,'2')+zM(34,96,34,194,'25')+zT(112,82,'Silo','middle',10.5)+
    zT(266,70,'Boden 30 × 25','middle',11)+zT(266,90,'mit Rand, 2 hoch','middle',11)+zT(266,118,'Dach steht über,','middle',11)+zT(266,134,'Futter bleibt trocken','middle',11)+zT(266,162,'Vögel stehen nicht','middle',11)+zT(266,178,'im Futter','middle',11)+zT(266,212,'Plexiglas vorn und hinten','middle',10.5),
  besen:()=>zL(30,120,230,120,'#a9743f',9)+zP('M180 108 L314 82 L320 160 L180 132 Z','#8c6a3c')+[0,1,2,3,4,5,6].map(i=>zL(186,112+i*3,316,86+i*11.5,'#4a2f16',1.1)).join('')+zL(196,104,196,137,'#8a8f94',4)+zL(222,99,222,142,'#8a8f94',4)+
    zM(30,66,320,66,'150 im Ganzen')+zM(30,150,180,150,'Stiel aus Hasel, 3 dick')+zM(184,186,320,186,'Reiser 50 bis 60')+zT(209,88,'Draht 2,5 mm','middle',11)+zT(170,222,'Birken- oder Haselreisig, im Herbst oder Winter geschnitten','middle',11),
  korb:()=>zT(86,42,'Boden von oben','middle',11)+zT(252,42,'Korb von der Seite','middle',11)+
    zC(86,126,66,'#e3c48a')+[0,1,2,3].map(i=>zL(20,117+i*6,152,117+i*6,'#6b4522',3.5)+zL(77+i*6,60,77+i*6,192,'#6b4522',3.5)).join('')+[22,34,46].map(r=>`<circle cx="86" cy="126" r="${r}" fill="none" stroke="#8a5a32" stroke-width="3"/>`).join('')+zM(20,212,152,212,'22')+
    zP('M196 96 L308 96 L292 184 L212 184 Z')+[0,1,2,3,4,5].map(i=>zL(201+i*2,108+i*13,303-i*2,108+i*13,'#8a5a32',3)).join('')+[0,1,2,3,4,5,6,7].map(i=>zL(204+i*14,80,215+i*11,184,'#4a2f16',2)).join('')+zP('M200 96 Q252 40 304 96','none',4)+zM(322,96,322,184,'15')+
    zT(252,204,'17 Staken: ungerade Zahl','middle',11)+zT(170,232,'Boden: 4 Ruten durch 4 gespaltene Ruten stecken','middle',11),
  beet:()=>zT(170,42,'Schnitt von der Seite','middle',11)+
    zR(60,122,14,82,'#c9a06a')+zR(250,96,14,108,'#c9a06a')+zP('M52 122 L268 88 L270 100 L54 134 Z','#dbeef2')+zR(74,176,176,28,'#6a4a2e')+[0,1,2,3,4,5].map(i=>zL(96+i*28,176,96+i*28,160,'#4f8a2e',3)+zC(96+i*28,158,4,'#6aa84f')).join('')+zL(20,204,320,204,'#5a3a1e',2)+
    zM(44,122,44,204,'vorn 25')+zM(286,96,286,204,'hinten 40')+zM(60,222,264,222,'100 lang, 80 tief')+zT(36,66,'Süden','start',12,'#8a3b12')+zP('M96 62 L126 82','none',2)+zP('M126 82 L116 80 M126 82 L122 72','none',2)+zT(236,66,'Fenster als Deckel','middle',11)+zT(170,243,'Bei Sonne einen Holzklotz unterlegen und lüften','middle',10.5)};

Object.assign(ZEICH,{
  hobel:()=>zT(170,42,'von oben','middle',11)+zR(30,86,280,70,'#c9a06a')+zR(30,76,280,12,'#a9743f')+zR(30,154,280,12,'#a9743f')+zP('M150 90 L172 90 L196 152 L174 152 Z','#8a8f94')+zP('M140 90 L150 90 L174 152 L164 152 Z','#3a2410')+
    zR(208,92,62,58,'#e3c48a',8)+zC(239,121,16,'#a9743f')+zM(30,196,310,196,'60')+zM(20,76,20,166,'18')+zT(160,66,'Klinge schräg, Spalt 2 mm','middle',11)+zT(239,182,'Halter schützt die Finger','middle',10.5)+zT(170,232,'Brett aus Buche, 2 cm stark, Leisten als Führung','middle',11),
  stampfer:()=>zT(170,42,'von der Seite','middle',11)+zP('M60 108 Q46 108 46 122 Q46 136 60 136 L190 134 L204 146 L292 150 Q304 121 292 92 L204 96 L190 110 Z','#c9a06a')+
    zL(214,110,284,108,'#a9743f',1)+zL(214,134,284,136,'#a9743f',1)+zM(46,184,298,184,'40 im Ganzen')+zM(46,82,190,82,'Griff, 3,5 dick')+zM(316,92,316,150,'8')+zT(170,218,'Aus einem Stück trockener Buche, ohne Lack','middle',11),
  regal:()=>zT(110,42,'von vorn','middle',11)+zT(266,42,'darauf achten','middle',11)+zR(48,56,12,168,'#a9743f')+zR(168,56,12,168,'#a9743f')+[64,106,148,190].map(y=>zR(60,y+24,108,8,'#c9a06a')+[0,1,2].map(i=>zR(70+i*32,y+2,22,22,'#dbeef2',5)).join('')).join('')+
    zM(48,238,180,238,'90')+zM(32,56,32,224,'150')+zM(196,96,196,138,'35')+zT(268,80,'30 tief','middle',11)+zT(268,110,'an der Wand','middle',11)+zT(268,126,'festschrauben','middle',11)+zT(268,156,'Schweres','middle',11)+zT(268,172,'nach unten','middle',11)+zT(268,202,'kühl und dunkel','middle',11)});
const hobelBild=()=>zP('M6 46 L62 20 L74 32 L18 60 Z','#c9a06a')+zP('M34 34 L42 30 L48 44 L40 48 Z','#8a8f94');
const stampferBild=()=>zP('M10 58 L44 36 L40 26 L64 12 Q78 24 70 40 L50 46 L44 40 L14 64 Z','#c9a06a');

// Die Baupläne. w = Wissen für den Plan, mat = Material, wz = Werkzeug, hof = Platz auf dem Hof [x,y,Größe], t = Verkaufspreis
const PLAN={
  igel:{g:'tier',n:'Reisighaufen für den Igel',img:'totholz_haufen',w:30,p:8,t:14,ort:'wiese',mat:{reisig:5,stroh:1},wz:['Handschuhe','Gartenschere'],falsch:['Draht','Holzschutzmittel'],
    nutz:'Ein Igel zieht ein und frisst Schnecken. Jede Ernte im Garten bringt 2 Punkte mehr.',
    s:['Einen schattigen, ruhigen Platz aussuchen','Aus dicken Ästen eine Höhle mit Eingang legen','Trockenes Stroh in die Höhle geben','Dünnes Reisig darüber schichten','Mit einer dicken Schicht Laub abdecken','Obenauf ein paar Zweige legen, damit nichts wegweht'],
    merk:['Bis zum Herbst muss der Haufen stehen.','Von November bis April wird nicht nachgesehen und nichts umgesetzt.','Der Eingang ist klein, etwa 10 mal 10 cm, damit Katzen draußen bleiben.']},
  insekt:{g:'tier',n:'Insektenhotel',img:'insektenhotel_dunkel',w:45,p:10,t:22,hof:[251,138,40],mat:{schilf:2,bretter:1,draht:1},wz:['Säge','Gartenschere','Handbohrer','Schleifpapier'],falsch:['Glasröhrchen','Holzschutzmittel'],
    nutz:'Wildbienen ziehen ein. Von März bis August bringt dir das Zuschauen jeden Monat 2 Wissen.',
    s:['Aus Brettern einen Kasten mit Dach bauen','Schilfhalme hinter dem Knoten auf 10 bis 20 cm schneiden','Halme ohne Splitter fest in den Kasten stecken','In ein Stück Esche oder Buche Löcher von der Rindenseite her bohren','Bohrmehl ausklopfen und die Eingänge glatt schleifen','Sonnig und regengeschützt fest anbringen'],
    merk:['Nur Halme, die vorn offen und hinten zu sind, werden gern bewohnt.','Splitter verletzen die Flügel der Bienen.','Es bleibt auch im Winter draußen, in den Halmen schläft der Nachwuchs.','Schilf darf man nur von Oktober bis Februar schneiden, und nur ein kleines Stück vom Bestand.']},
  nist:{g:'tier',n:'Nistkasten',img:'nistkasten',w:45,p:10,t:22,hof:[20,128,54],mat:{bretter:3},wz:['Säge','Handbohrer','Schrauben und Schraubendreher'],falsch:['Sitzstange','Holzschutzmittel'],
    nutz:'Meisen brüten darin. Von April bis Juli bringt dir das Zuschauen jeden Monat 2 Wissen.',
    s:['Die Bretter nach Plan anzeichnen und sägen','Das Einflugloch bohren und vier kleine Löcher in den Boden','Boden und Seitenwände an die Rückwand schrauben','Vorderwand so befestigen, dass man sie öffnen kann','Das Dach aufschrauben','Im Herbst in 2 bis 3 m Höhe aufhängen, Loch nach Osten'],
    merk:['32 mm für die Kohlmeise, 26 bis 28 mm für die Blaumeise.','Keine Sitzstange: Sie hilft nur den Räubern.','Nach der Brutzeit das alte Nest herausnehmen.']},
  futter:{g:'tier',n:'Futterhaus mit Silo',img:'vogelhaus_futter',w:45,p:10,t:22,hof:[199,222,54],pfahl:1,mat:{bretter:2,schnur:1},wz:['Säge','Schrauben und Schraubendreher'],falsch:['Fettfarbe innen','Brotreste'],
    nutz:'Im Winter kommen Vögel. Von November bis Februar bringt dir das Zuschauen jeden Monat 2 Wissen.',
    s:['Den Boden mit einem niedrigen Rand bauen','Zwei Pfosten auf den Boden schrauben','Die Scheiben für das Silo einsetzen, unten 2 cm Spalt lassen','Ein Dach mit Überstand aufschrauben','Hoch aufhängen oder auf einen Stamm setzen, sicher vor Katzen','Körner einfüllen und das Haus sauber halten'],
    merk:['Im Silo bleibt das Futter trocken und sauber.','Brot und Salziges gehören nicht ins Futterhaus.','Liegen kranke oder tote Vögel da, hört man mit dem Füttern auf und reinigt alles.']},
  rahmen:{g:'hof',n:'Trockenrahmen',img:'trockenrahmen',w:60,p:12,t:24,hof:[0,-52,50],tf:'translate(150 226) skewX(14) skewY(10) scale(.62 1)',mat:{bretter:2,leinen:1},wz:['Säge','Schrauben und Schraubendreher','Tacker'],falsch:['Plastikfolie','Lack'],
    nutz:'Deine Kräuter trocknen sauber. Jede Anwendung in der Heilkunde bringt 2 Punkte mehr.',
    s:['Vier Leisten auf Länge sägen','Die Leisten zu einem Rahmen verschrauben','Leinen straff darüber spannen und festtackern','Vier kleine Füße unter die Ecken schrauben','Kräuter locker in einer Lage auflegen','Luftig und schattig aufstellen, bis die Kräuter rascheln'],
    merk:['Luft von unten lässt nichts schimmeln.','Pralle Sonne nimmt Farbe und Duft.','Trockene Kräuter kommen dunkel in ein Glas mit Deckel.']},
  besen:{g:'hof',n:'Reisigbesen',img:'reisigbesen',w:30,p:8,t:14,hof:[436,184,52],mat:{reisig:3,draht:1},wz:['Gartenschere','Messer','Zange','Zurrgurt'],falsch:['Leim','Nägelbox'],
    nutz:'Der Hühnerstall bleibt sauber. Du findest jeden Monat ein Ei mehr in den Nestern.',
    s:['Den Haselstiel entasten, schälen und anspitzen','Reisig auf 50 bis 60 cm schneiden','Kleine Bündel mit dem Gurt zusammenziehen und mit Draht binden','Die Bündel an zwei Stellen fest zusammendrahten','Die Spitzen gleichmäßig kürzen','Den Stiel in den Kopf stoßen'],
    merk:['Geschnitten wird im Herbst oder Winter.','Trockene Reiser vor dem Binden zwei Tage wässern.','Ein Besen hängt am Stiel, dann bleibt er in Form.']},
  korb:{g:'hof',n:'Weidenkorb',img:'henkelkorb',w:60,p:14,t:28,hof:[636,192,44],mat:{weide:3},wz:['Gartenschere','Messer','Ahle'],falsch:['Draht','Säge'],
    nutz:'Du trägst mehr heim: Jeder Fund an Reisig, Schilf und Weide zählt doppelt.',
    s:['Die Ruten einweichen, bis sie sich ums Handgelenk biegen lassen','Vier Ruten spalten und vier andere durchstecken','Den Boden rund flechten, bis er 22 cm misst','Die Seitenstaken in den Boden stecken und hochbiegen','Die Wand Reihe um Reihe flechten','Den Rand abschließen und den Henkel einsetzen'],
    merk:['Weiden schneidet man von Oktober bis Februar, wenn der Saft ruht.','Trockene Ruten mit Rinde brauchen 7 bis 10 Tage im Wasser.','Jeder Baum treibt neu aus, wenn man sauber und knapp über dem Kopf schneidet.']},
  hobel:{g:'vorrat',n:'Krauthobel',img:null,icon:'hobelBild',ob:1,ort:'vorrat',w:45,p:10,t:24,mat:{bretter:2,klinge:1},wz:['Säge','Stechbeitel','Schrauben und Schraubendreher','Schleifpapier'],falsch:['Spanplatte','Lack'],
    nutz:'Der Kohl wird fein und gleichmäßig. Jeder Topf Sauerkraut gibt eine Portion mehr.',
    s:['Ein Brett aus Buche glatt schleifen','In die Mitte eine schräge Öffnung sägen','Die Klinge schräg einsetzen, sodass ein schmaler Spalt bleibt','Die Klinge festschrauben','Zwei Leisten als Führung aufschrauben','Einen Halter für den Kohlkopf bauen'],
    merk:['Der Halter schützt die Finger, gerade beim letzten Rest.','Je schmaler der Spalt, desto feiner das Kraut.','Nach dem Hobeln trocken wischen, sonst rostet die Klinge und das Holz quillt.']},
  stampfer:{g:'vorrat',n:'Krautstampfer',img:null,icon:'stampferBild',ob:1,ort:'vorrat',w:30,p:8,t:14,mat:{rundholz:1},wz:['Säge','Schnitzmesser','Raspel','Schleifpapier'],falsch:['Lack','Leim'],
    nutz:'Der Saft steht sicher. Ein Fehler beim Ansetzen kostet keine Portion.',
    s:['Ein trockenes Stück Buche aussuchen','Auf 40 cm absägen','Kopf und Griff anzeichnen','Den Griff dünner schnitzen','Alles mit Raspel und Schleifpapier glätten','Mit heißem Wasser abspülen und gut trocknen lassen'],
    merk:['Buche ist hart und gibt keinen Geschmack ab.','Ohne Lack, denn der Kopf steht im Kraut.','Gestampft wird, bis der Saft über dem Kraut steht.']},
  regal:{g:'vorrat',n:'Kellerregal',img:'vorratsregal',ob:1,ort:'vorrat',w:60,p:14,t:40,mat:{bretter:5},wz:['Säge','Schrauben und Schraubendreher','Handbohrer','Wasserwaage'],falsch:['Spanplatte','Wäscheleine'],
    nutz:'Mehr Platz: Du kannst drei Töpfe Sauerkraut gleichzeitig ansetzen statt zwei.',
    s:['Die Bretter für Seiten und Böden zusägen','Die Schraubenlöcher vorbohren','Die Böden zwischen die Seitenwände schrauben','Hinten eine schräge Leiste gegen das Wackeln anschrauben','Aufstellen und mit der Wasserwaage ausrichten','Oben an der Wand festschrauben'],
    merk:['Vorräte mögen es kühl, dunkel und trocken.','Auf jedes Glas gehört das Datum.','Schwere Töpfe stehen unten.']},
  beet:{g:'hof',n:'Frühbeet',img:'fruehbeet',ort:'garten',w:75,p:16,t:36,mat:{bretter:3,fenster:1},wz:['Säge','Schrauben und Schraubendreher','Spaten'],falsch:['Spanplatte','Teerpappe'],
    nutz:'Die Saat ist geschützt. Was du von März bis Mai säst, ist einen Monat früher reif.',
    s:['Einen sonnigen Platz nach Süden aussuchen','Die Bretter zusägen, hinten höher als vorn','Den Kasten zusammenschrauben','Den Kasten aufstellen und gute Erde einfüllen','Das alte Fenster als Deckel auflegen','An sonnigen Tagen einen Klotz unterlegen und lüften'],
    merk:['Die Schräge lässt den Regen ablaufen und das Licht herein.','Unter Glas wird es auch bei kühler Luft schnell heiß.','Spanplatten quellen in der Nässe auf und zerfallen.']}};
const PGRUPPE={tier:'Für die Tiere',hof:'Für Hof und Garten',vorrat:'Für die Vorratskammer'};
const planBild=(k,kl='wbi')=>PLAN[k].img?`<img class="${kl}" src="img/motive/${PLAN[k].img}.webp" alt="">`:`<svg class="${kl}" viewBox="0 0 80 80" aria-hidden="true">${PLAN[k].icon==='hobelBild'?hobelBild():PLAN[k].icon==='stampferBild'?stampferBild():fruehbeetBild()}</svg>`;
const fruehbeetBild=()=>zP('M8 40 L68 28 L72 58 L12 66 Z','#c9a06a')+zP('M8 40 L58 18 L68 28 L18 50 Z','#dbeef2')+zL(33,29,43,39)+zL(20,56,66,48,'#8a5a32',2);
// Die Kleinigkeiten ohne eigenen Bauplan
const BAU={anz:{n:'Zapfen-Anzünder',z:3,p:4,w:2,s:['Die Zapfen ein paar Tage trocknen, bis sie ganz offen sind.','Bienenwachs im Wasserbad schmelzen, nie direkt auf der Herdplatte.','Die Zapfen eintauchen und auf Papier fest werden lassen.']},
  futter:{n:'Futterzapfen für Vögel',z:2,p:3,w:3,s:['Kokosfett oder Rindertalg mit Sonnenblumenkernen und Haferflocken verkneten.','Die Masse zwischen die Schuppen drücken.','Mit einer Schnur aus Baumwolle oder Jute aufhängen.']},
  holz:{n:'Anzündholz im Bund',r:1,p:2,w:1,s:['Trockenes Reisig auf etwa 20 cm brechen.','Zu fingerdicken Bündeln zusammenlegen und mit Bast binden.','Luftig lagern, bis es beim Brechen knackt.']},
  kiel:{n:'Schreibfeder',f:1,p:2,w:2,s:['Eine große Feder trocknen lassen und den Kiel säubern.','Den Kiel unten schräg anschneiden, mit deiner Oma zusammen.','Die Spitze ein kleines Stück längs einschneiden und in Tinte tauchen.']},
  kranz:{n:'Federkranz für die Tür',f:6,p:6,w:3,s:['Aus biegsamen Weidenruten einen Ring drehen.','Die Federn mit Bindfaden festbinden.','An die Tür hängen.']}};

// Wo die Bauten stehen: auf dem Hof, auf der Wiese, im Garten oder in der Vorratskammer
const ORT={hof:'steht auf dem Hof',wiese:'liegt auf der Wiese',garten:'steht in deinem Garten',vorrat:'steht in der Vorratskammer'};
const ortText=p=>ORT[p.ort||'hof'];
const werkHof=()=>Object.entries(PLAN).map(([k,p])=>{if(!(st.hofbau&&st.hofbau[k])||!p.hof)return'';const [x,y,w]=p.hof;
  const b=p.img?`<image class="hz" data-hof="werk" href="img/motive/${p.img}.webp" x="${x}" y="${y}" width="${w}" height="${w}"${p.tf?` transform="${p.tf}"`:''}/>`:'';
  // Futterhaus: auf einen Stamm gesetzt, gut von der Stube aus zu sehen
  return p.pfahl?`<ellipse cx="${x+w/2}" cy="${y+w+34}" rx="17" ry="4" fill="#000" opacity=".3"/><path d="M${x+w/2-4} ${y+w-8} h8 l1 42 h-10 Z" fill="#5d4128" stroke="#33200f" stroke-width="1.5"/><path d="M${x+w/2-12} ${y+w-7} L${x+w/2} ${y+w+7} L${x+w/2+12} ${y+w-7}" fill="none" stroke="#4a3220" stroke-width="3"/>`+b:b}).join('');
const werkWiese=()=>st.ort==='wiese'&&st.hofbau&&st.hofbau.igel?`<g pointer-events="none" transform="translate(${X({x:1150/MW,y:900/MH})} ${Y({x:1150/MW,y:900/MH})}) scale(${MK})"><ellipse cy="38" rx="62" ry="13" fill="#000" opacity=".25"/><image href="img/motive/totholz_haufen.webp" x="-75" y="-90" width="150" height="150"/></g>`:'';
const gartenBeetBild=()=>st.hofbau&&st.hofbau.beet?`<img src="img/motive/fruehbeet.webp" alt="Dein Frühbeet" style="float:right;width:72px;height:72px;object-fit:contain">`:'';
// Vorratskammer: was die Bauten beim Sauerkraut bringen
const topfMax=()=>st.hofbau&&st.hofbau.regal?3:2;
const topfPortionen=f=>Math.max(2,4-Math.max(0,f-(st.hofbau&&st.hofbau.stampfer?1:0)))+(st.hofbau&&st.hofbau.hobel?1:0);
const planGesperrt=k=>PLAN[k].ort==='garten'&&nbHand().g<HANDN&&!(st.hofbau||{})[k];
const planHat=k=>!!((st.plan||{})[k]||(st.hofbau||{})[k]);
const matKosten=(k,n)=>MAT[k].t?MAT[k].t*n:0;
const planGeht=k=>Object.entries(PLAN[k].mat).every(([m,n])=>matDa(m)>=n);
let wk=null;// was gerade an der Werkbank offen ist
const matBild=m=>!m.img?'':`<img class="wmb" src="img/motive/${m.img}.webp" alt="">`;
// Zu diesem Schritt gibt es (noch) kein passendes Bild
const SCHRITT_FEHLT=['insekt_5'];
const schrittBild=(k,i,ersatz)=>i<0||PLAN[k].ob||SCHRITT_FEHLT.includes(`${k}_${i+1}`)?ersatz:`<img class="wgross" src="img/motive/werk_${k}_${i+1}.webp" alt="">`;
const werkZeig=()=>{const c=$('werkC');let h='';
  const kopf=(t,zur)=>`<div class="wkopf"><button class="go alt" type="button" data-w="${zur}">← Zurück</button><h2>${t}</h2><span>${st.know} Wissen · ${st.taler||0} Taler</span></div>`;
  if(!wk){const vk=(st.bauten||{});
    h=kopf('Opas Werkbank','zu')+`<p class="hint">Erst erwirbst du mit deinem Wissen einen Bauplan, dann sammelst du das Material und baust. Das erste Stück bleibt bei dir, weitere kannst du verkaufen.</p>`+
    Object.entries(PGRUPPE).map(([g,n])=>`<h3>${n}</h3><div class="wgrid">${Object.entries(PLAN).filter(([,p])=>p.g===g).map(([k,p])=>`<button class="wbp" type="button" data-w="p:${k}">${planBild(k)}<span>${p.n}</span><small>${(st.hofbau||{})[k]?'✓ '+ortText(p)+(vk[k]?` · ${vk[k]} übrig`:''):planHat(k)?(planGeht(k)?'Material ist da':'Material fehlt'):p.w+' Wissen für den Plan'}</small></button>`).join('')}</div>`).join('')+
    `<h3>Kleinigkeiten</h3><p class="hint">Du hast ${st.zapfen||0} Zapfen, ${st.federn||0} Federn und ${matDa('reisig')} Bündel Reisig.</p><div class="bauG">${Object.entries(BAU).map(([k,b])=>`<button class="go bau" type="button" data-bau="${k}"${bauDa(b)?'':' disabled'}><b>${b.n}</b><span>${b.z?b.z+' Zapfen':b.r?b.r+' Bündel Reisig':b.f+(b.f===1?' Feder':' Federn')}${(st.werk||{})[k]?` · ${st.werk[k]}× gebaut`:''}</span></button>`).join('')}</div>`+
    `<h3>Material</h3><ul class="wiss">${Object.entries(MAT).map(([k,m])=>`<li>${matBild(m)}${m.n}: <b>${matDa(k)}</b> ${m.t?`<button class="go alt klein" type="button" data-w="hol:${k}"${(st.taler||0)<m.t?' disabled':''}>1 holen: ${m.t} Taler</button>`:`<span class="hn">(${m.wo})</span>`}</li>`).join('')}</ul>`}
  else{const k=wk.k,p=PLAN[k],blatt=zBlatt(p.n,ZEICH[k]());
    if(wk.ph==='plan'){const hat=planHat(k);
      if(!hat)h=kopf(p.n,'liste')+`<div class="wzwei"><div class="wbild">${planBild(k,'wgross')}</div><div><p>${p.nutz}</p><p>Der Bauplan zeigt dir Maße, Material, Werkzeug und jeden Arbeitsschritt.</p><button class="go" type="button" data-w="kauf"${st.know<p.w||planGesperrt(k)?' disabled':''}>Bauplan erwerben: ${p.w} Wissen</button>${planGesperrt(k)?'<p class="hint">Dafür brauchst du zuerst deinen eigenen Garten.</p>':''}${st.know<p.w?`<p class="hint">Dir fehlen noch ${p.w-st.know} Wissen. Das bekommst du im Quiz und beim Erkennen.</p>`:''}</div></div>`;
      else h=kopf(p.n,'liste')+`<div class="wzwei"><div class="wbild">${blatt}</div><div><b>Material</b><ul class="wmat">${Object.entries(p.mat).map(([m,n])=>`<li class="${matDa(m)>=n?'da':'fehlt'}">${matBild(MAT[m])}${n} × ${MAT[m].n} <span class="hn">du hast ${matDa(m)}</span>${matDa(m)<n?(MAT[m].t?` <button class="go alt klein" type="button" data-w="hol:${m}"${(st.taler||0)<MAT[m].t?' disabled':''}>holen: ${MAT[m].t} Taler</button>`:`<br><span class="hn">${MAT[m].wo}</span>`):''}</li>`).join('')}</ul>`+
        `<p><b>Werkzeug:</b> ${p.wz.join(', ')}</p><button class="go" type="button" data-w="bau"${planGeht(k)?'':' disabled'}>${(st.gebaut||{})[k]?'Noch eines bauen':'Zuschauen und bauen'}</button>${(st.bauten||{})[k]?`<p>Du hast ${st.bauten[k]} zum Verkaufen. ${verkaufKnopf(k)}</p>`:''}</div></div>`+
        `<div class="blern"><b>So geht es</b><ol class="bauS">${p.s.map(x=>`<li>${x}</li>`).join('')}</ol><b>Das merkst du dir</b><ul class="wiss">${p.merk.map(x=>`<li>${x}</li>`).join('')}</ul><p class="hint">${p.nutz}</p></div>`}
    else if(wk.ph==='sehen')h=kopf(p.n,'p:'+k)+`<div class="wzwei"><div class="wbild">${schrittBild(k,wk.n,blatt)}</div><div><p><b>Schau zu. Schritt ${wk.n+1} von ${p.s.length}</b></p><p class="bubble">${p.s[wk.n]}.</p><button class="go" type="button" data-w="weiter">${wk.n+1<p.s.length?'Weiter':'Jetzt selbst'}</button></div></div>`;
    else if(wk.ph==='zeug')h=kopf(p.n,'p:'+k)+`<div class="wbb"><p><b>Was legst du dir auf die Werkbank?</b> Tippe alles an, was du brauchst, und dann auf „Fertig“.</p><div class="acts bchips">${wk.opts.map((o,i)=>`<button class="go${wk.sel[i]?'':' alt'}" type="button" data-w="w:${i}" aria-pressed="${!!wk.sel[i]}">${o}</button>`).join('')}</div>${wk.msg?`<p class="wqr">${wk.msg}</p>`:''}<button class="go" type="button" data-w="pruef">Fertig</button></div>`;
    else if(wk.ph==='ord')h=kopf(p.n,'p:'+k)+`<div class="wzwei"><div class="wbild">${schrittBild(k,wk.n-1,blatt)}</div><div><p><b>In welcher Reihenfolge?</b> Tippe den jeweils nächsten Schritt an.</p>${wk.n?`<p class="hn">${wk.n} von ${p.s.length} geschafft</p>`:''}${wk.msg?`<p class="wqr">${wk.msg}</p>`:''}<div class="wqo">${wk.ord.filter(i=>i>=wk.n).map(i=>`<button class="go alt" type="button" data-w="o:${i}">${p.s[i]}</button>`).join('')}</div></div></div>`;
    else h=kopf(p.n,'liste')+`<div class="wzwei"><div class="wbild">${planBild(k,'wgross')}</div><div><p class="wqr"><b>${wk.msg}</b></p><button class="go" type="button" data-w="liste">Zur Werkbank</button></div></div>`}
  c.innerHTML=h};
const werkbank=()=>{st.werk=st.werk||{};$('werkP').style.display='grid';wk=null;werkZeig();$('werkC').scrollTop=0};
const planBauen=()=>{const k=wk.k,p=PLAN[k];if(!planGeht(k))return;Object.entries(p.mat).forEach(([m,n])=>{matSt()[m]-=n});
  st.gebaut=st.gebaut||{};st.hofbau=st.hofbau||{};const erst=!st.hofbau[k];st.gebaut[k]=(st.gebaut[k]||0)+1;
  if(erst){st.hofbau[k]=1;st.score+=p.p}else{st.bauten=st.bauten||{};st.bauten[k]=(st.bauten[k]||0)+1;st.score+=3}
  save();hud();tune([523,659,784,1046]);
  wk={k,ph:'fertig',msg:`${wk.err?'Gut gemacht':'Ohne einen Fehler'}, ${ANR()}! ${erst?`+${p.p} Punkte. ${p.n} ${ortText(p).replace(' ',' jetzt ')}. ${p.nutz}`:`+3 Punkte. Das Stück liegt bereit zum Verkaufen.`}`};
  const h=$('hofP');if(h.style.display==='block')h.innerHTML=navHtml('hof')+hofSvg()};
// Verkaufen: im Dorf finden zwei Stücke im Monat einen Käufer
const verkaufFrei=()=>!st.vkw||st.vkw.lvl!==st.lvl?2:2-st.vkw.n;
const verkaufKnopf=k=>verkaufFrei()>0?`<button class="go" type="button" data-werkvk="${k}">Verkaufen: ${PLAN[k].t} Taler</button>`:'<span class="hn">In diesem Monat kauft niemand mehr, im nächsten wieder.</span>';
const werkVerkauf=k=>{if(!((st.bauten||{})[k]>0)||verkaufFrei()<1)return false;st.bauten[k]--;st.vkw=st.vkw&&st.vkw.lvl===st.lvl?{lvl:st.lvl,n:st.vkw.n+1}:{lvl:st.lvl,n:1};st.taler=(st.taler||0)+PLAN[k].t;save();hud();tune([880,1100]);return true};
const werkMarkt=()=>{const L=Object.keys(st.bauten||{}).filter(k=>st.bauten[k]>0&&PLAN[k]);return L.length?`<h3>Aus deiner Werkstatt</h3>`+L.map(k=>`<div class="stage"><div><b>${PLAN[k].n}</b><span>${st.bauten[k]}× fertig gebaut</span></div>${verkaufKnopf(k)}</div>`).join(''):''};
$('werkP').addEventListener('click',e=>{let b;
  if((b=e.target.closest('[data-werkvk]'))){werkVerkauf(b.dataset.werkvk);werkZeig();return}
  if((b=e.target.closest('[data-bau]'))){$('werkP').style.display='none';basteln(b.dataset.bau);return}
  if(!(b=e.target.closest('[data-w]')))return;const [a,v]=b.dataset.w.split(':');
  if(a==='zu'){$('werkP').style.display='none';if($('hofP').style.display==='block')showHof();return}
  if(a==='liste')wk=null;
  else if(a==='p'){wk={k:v,ph:'plan'}}
  else if(a==='hol'){const m=MAT[v];if((st.taler||0)<m.t)return;st.taler-=m.t;matSt()[v]=matDa(v)+1;save();hud();tune([660,880]);const y=$('werkC').scrollTop;werkZeig();$('werkC').scrollTop=y;return}
  else if(a==='kauf'){const p=PLAN[wk.k];if(planHat(wk.k)||planGesperrt(wk.k)||st.know<p.w)return;st.know-=p.w;st.plan=st.plan||{};st.plan[wk.k]=1;save();hud();tune([660,880,1100])}
  else if(a==='bau'){const p=PLAN[wk.k];if(!planGeht(wk.k))return;
    // Wer es schon einmal gebaut hat, baut aus dem Kopf
    wk=(st.gebaut||{})[wk.k]?{k:wk.k,ph:'ord',n:0,err:0,ord:shuffle(p.s.map((_,i)=>i))}:{k:wk.k,ph:'sehen',n:0}}
  else if(a==='weiter'){const p=PLAN[wk.k];if(wk.n+1<p.s.length)wk.n++;else{const soll=[...Object.keys(p.mat).map(m=>MAT[m].n),...p.wz];wk={k:wk.k,ph:'zeug',soll,opts:shuffle([...soll,...p.falsch]),sel:{},err:0}}}
  else if(a==='w'){wk.sel[v]=!wk.sel[v];wk.msg=''}
  else if(a==='pruef'){const zuviel=wk.opts.filter((o,i)=>wk.sel[i]&&!wk.soll.includes(o)),fehlt=wk.soll.filter(o=>!wk.sel[wk.opts.indexOf(o)]);
    if(zuviel.length||fehlt.length){wk.err++;wk.msg=(zuviel.length?`${zuviel.join(', ')}: das lassen wir weg. `:'')+(fehlt.length?`Es fehlt noch etwas (${fehlt.length}).`:'');beep(260,.25,'square',200)}
    else{const p=PLAN[wk.k];wk={k:wk.k,ph:'ord',n:0,err:wk.err,ord:shuffle(p.s.map((_,i)=>i))};tune([660,880])}}
  else if(a==='o'){if(+v===wk.n){wk.n++;wk.msg='';beep(520+wk.n*60,.1);if(wk.n>=PLAN[wk.k].s.length){planBauen()}}else{wk.err++;wk.msg='Noch nicht. Überleg, was davor kommen muss.';beep(260,.25,'square',200)}}
  werkZeig();$('werkC').scrollTop=0});
const bauDa=b=>b.z?(st.zapfen||0)>=b.z:b.r?matDa('reisig')>=b.r:(st.federn||0)>=b.f;
const basteln=k=>{const b=BAU[k];if(!b||!bauDa(b))return;if(b.z)st.zapfen-=b.z;else if(b.r)matSt().reisig-=b.r;else st.federn-=b.f;st.werk=st.werk||{};st.werk[k]=(st.werk[k]||0)+1;st.score+=b.p;st.know+=b.w;save();hud();tune([660,880,1100]);
  zeig(`<b>Fertig: ${b.n}!</b> +${b.p} Punkte, +${b.w} Wissen.<ol class="bauS">${b.s.map(x=>`<li>${x}</li>`).join('')}</ol>`,b.z?S.zapfen:b.r?S.brennholz:S.hfeder,{zu:werkbank})};
// Was die Bauten beim Monatswechsel bringen
const werkMonat=()=>{const H=st.hofbau||{},m=mon(),L=[];
  if(H.nist&&m>=3&&m<=6)L.push('Die Meisen füttern ihre Jungen');
  if(H.insekt&&m>=2&&m<=7)L.push('Wildbienen fliegen am Insektenhotel');
  if(H.futter&&(m>=10||m<=1))L.push('Am Futterhaus ist Betrieb');
  if(!L.length)return'';st.know+=2*L.length;return `${L.join('. ')}: <b>+${2*L.length} Wissen</b>. `};
