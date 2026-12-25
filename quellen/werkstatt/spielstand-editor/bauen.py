# Baut Spielstand-Editor.html: setzt die Namen aus dem Spiel (names.json, erzeugt von namen.js) in die Vorlage ein.
import json,sys,pathlib
h=pathlib.Path(__file__).parent
x=json.loads(pathlib.Path(sys.argv[1]).read_text())
keys='SP SURP BV BAUM KT SHOP FRISCH STAGES HSTAGES CSTAGES GSTAGES HOFBAU BAU kb'.split()
n={k:x[k] for k in keys}
n['MON']=['Januar','Februar','März','April','Mai','Juni','Juli','August','September','Oktober','November','Dezember']
j=json.dumps(n,ensure_ascii=False).replace('<','\\u003c')
(h/'Spielstand-Editor.html').write_text((h/'vorlage.html').read_text().replace('/*NAMEN*/',j))
