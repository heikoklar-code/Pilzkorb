const rBild=(n,x,b,h,z=2)=>`<img class="ro" src="img/motive/${n}.webp" alt="" style="left:${x-h/2}px;bottom:${b}px;width:${h}px;height:${h}px;z-index:${z}">`;
const RAUM={
 stube:{n:'Gute Stube',bild:[['henkelkorb',300,88,100,5]],
  s:[['quiz','Quiz bei Oma',40,132,[55,134,110,64],[136,140]],['korb','Korb zeigen',244,308,[244,200,115,150],[336,222]],['lernen','Naturkunde',150,262,[110,198,90,55],[182,208]],['gesch','Opa erzählt',668,108,[662,140,135,230],[766,148]],['tiere','Tiere am Fenster',150,62,[176,50,130,145],[276,70]]]},
 kueche:{n:'Küche',bild:[],s:[['kueche','Am Herd kochen',34,190,[10,140,160,210],[140,152]],['kueche','Kochbuch',318,70,[276,82,48,46],[318,90]]]},
 gast:{n:'Gaststube',bild:[],s:[]},
 vorrat:{n:'Vorratskammer',bild:[],s:[['vorrat','Dein Vorrat',70,146,[10,60,240,230],[150,132]],['haltbar','Haltbar machen',356,258,[250,170,270,160],[348,186]]]},
 kraeuter:{n:'Kräuterapotheke',bild:[],s:[['kraeuter','Kräuterschrank',30,104,[10,80,145,250],[132,118]],['kraeuter','Tees und Salben',664,102,[670,60,170,285],[796,128]],['kraeuter','Heilkunde-Buch',500,274,[505,215,125,65],[604,236]]]},
 markt:{n:'Marktstand',bild:[['honigglas',258,156,66,5],['einweckglas',324,154,74,5],['holundergelee',390,156,64,5],['seife_kraeuter',462,152,82,5],['eierkorb',540,152,84,5],['pilzkorb_luftig',614,152,82,5],['sackkarre',80,14,130,5],['geldbeutel',766,22,92,5]],
  s:[['markt','Meine Waren verkaufen',320,286,[200,155,430,175],[636,182]],['markt','Waren kaufen',30,236,[20,230,150,140],[112,276]],['markt','Ausrüstung kaufen',660,272,[655,270,170,90],[790,306]]]}};
