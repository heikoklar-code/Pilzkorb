# Heiko, 26.12.: Futterhaus ohne Silo, so wie es fertig auf dem Hof steht, mit neuen Bauschritten.
# Bild 5 und 6 kommen aus vorhandenen Fotos (liegen schon in img/motive). Bild 1 bis 4: Serie 383,
# bis dahin zeigt das Spiel dafür die Ersatzansicht. Im Hauptordner: python3 quellen/werkstatt/werkbank/futterhaus.py
s=open('index.html',encoding='utf-8').read()
def teil(anfang,ende,neu):
    global s
    a=s.index(anfang); b=s.index(ende,a); s=s[:a]+neu+s[b:]
teil("  futter:{g:'tier',n:'","  rahmen:{g:'hof'",
"""  futter:{g:'tier',n:'Futterhaus',img:'vogelhaus_futter',w:45,p:10,t:22,hof:[199,222,54],pfahl:1,mat:{bretter:2,schnur:1},wz:['Säge','Schrauben und Schraubendreher'],falsch:['Fettfarbe innen','Brotreste'],
    nutz:'Im Winter kommen Vögel. Von November bis Februar bringt dir das Zuschauen jeden Monat 2 Wissen.',
    s:['Die Futterschale bauen: ein Boden mit niedrigem Rand und kleinen Ablauflöchern','In jede Ecke der Schale einen Pfosten festschrauben','Die Pfosten oben mit Leisten verbinden und schräg abstützen','Die Sparren für das spitze Dach aufsetzen','Das Dach von unten nach oben mit Brettchen decken und die Firststange festbinden','Auf einen Stamm schrauben, sicher vor Katzen, und Körner einfüllen'],
    merk:['Das weite Dach hält das Futter trocken. Fülle lieber wenig und öfter nach.','Brot und Salziges gehören nicht ins Futterhaus.','Liegen kranke oder tote Vögel da, hört man mit dem Füttern auf und reinigt alles.']},
""")
teil("futter:()=>zT(","  besen:()=>",
"""futter:()=>zT(110,42,'von vorn','middle',11)+zT(266,42,'darauf achten','middle',11)+
    zP('M28 100 L112 52 L196 100 L188 110 L112 68 L36 110 Z','#b98a52')+zR(104,48,16,8)+zR(58,98,10,82)+zR(156,98,10,82)+zR(58,112,108,8)+zL(68,140,88,120,'#6b4522',6)+zL(156,140,136,120,'#6b4522',6)+
    zR(44,180,136,18)+[0,1,2,3,4,5,6,7,8,9,10].map(i=>zC(60+i*10,178-(i%2)*3,3,'#d8a03c')).join('')+
    zM(44,214,180,214,'35')+zM(194,180,194,198,'4')+zM(36,82,36,180,'25')+
    zT(266,70,'Boden 35 × 30','middle',11)+zT(266,90,'Rand 4 hoch','middle',11)+zT(266,118,'Dach steht über,','middle',11)+zT(266,134,'Futter bleibt trocken','middle',11)+zT(266,162,'Kleine Löcher im','middle',11)+zT(266,178,'Boden lassen Wasser ab','middle',11),
""")
alt="SCHRITT_FEHLT=['insekt_5'"
assert s.count(alt)==1,'SCHRITT_FEHLT passt nicht'
s=s.replace(alt,"SCHRITT_FEHLT=['futter_1','futter_2','futter_3','futter_4','insekt_5'")
open('index.html','w',encoding='utf-8').write(s)
