# Serie 383/384: Schrittbilder für Futterhaus (1-4) und Krautstampfer (1-6). Krauthobel und Regal bleiben aus.
# Im Hauptordner: python3 quellen/werkstatt/werkbank/bilder383.py
s=open('index.html',encoding='utf-8').read()
def ers(alt,neu):
    global s
    assert s.count(alt)==1,alt
    s=s.replace(alt,neu)
ers("'futter_1','futter_2','futter_3','futter_4'","")
ers("img:'krautstampfer',ob:1,","img:'krautstampfer',")
open('index.html','w',encoding='utf-8').write(s)
