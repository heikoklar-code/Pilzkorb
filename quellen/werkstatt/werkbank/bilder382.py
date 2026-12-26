# Serie 382: Fotos für Krauthobel, Krautstampfer, Hobelklinge, Buchenholz und Insektenhotel Schritt 5.
# Die Schrittbilder der drei neuen Pläne kommen erst, wenn die ganze Folge zusammenpasst (ob:1 bleibt).
# Im Hauptordner: python3 quellen/werkstatt/werkbank/bilder382.py
s=open('index.html',encoding='utf-8').read()
def ers(alt,neu):
    global s
    assert s.count(alt)==1,alt
    s=s.replace(alt,neu)
ers("klinge:{n:","klinge:{img:'mat_klinge',n:")
ers("rundholz:{n:","rundholz:{img:'mat_rundholz',n:")
ers("img:null,icon:'hobelBild'","img:'krauthobel'")
ers("img:null,icon:'stampferBild'","img:'krautstampfer'")
ers("'futter_4','insekt_5'","'futter_4'")
open('index.html','w',encoding='utf-8').write(s)
