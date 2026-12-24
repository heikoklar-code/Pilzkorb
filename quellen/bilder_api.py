#!/usr/bin/env python3
"""Erzeugt die Bilder einer SerieNN_Prompt.txt über die OpenAI-API (durchsichtige PNG).
Aufruf: python3 quellen/bilder_api.py ZIELORDNER PROMPTDATEI [name ...]
Den Schlüssel setzt die Netz-Vermittlung der Umgebung selbst ein; er steht nirgends in Dateien."""
import base64,json,os,re,subprocess,sys
MODELL='gpt-image-2.5-flare'
ziel,datei,nur=sys.argv[1],sys.argv[2],sys.argv[3:]
text=open(datei,encoding='utf-8').read()
stil=text.split('\n\n')[0]
stil=re.sub(r'^Erstelle \d+ einzelne Bilder','Erstelle ein Bild',stil)
os.makedirs(ziel,exist_ok=True)
for name,motiv in re.findall(r'^\d+\. (\w+)\.png: (.+)$',text,re.M):
    if nur and name not in nur: continue
    body=dict(model=MODELL,prompt=f'{stil}\n\nMotiv: {motiv}',size='1024x1024',quality='medium',background='transparent',output_format='png')
    r=json.loads(subprocess.run(['curl','-s','-m','300','https://api.openai.com/v1/images/generations','-H','Content-Type: application/json','-d',json.dumps(body)],capture_output=True,text=True).stdout or '{}')
    if 'data' not in r: print(name,'FEHLER',json.dumps(r)[:300]); continue
    open(f'{ziel}/{name}.png','wb').write(base64.b64decode(r['data'][0]['b64_json']))
    print(name,'ok')
