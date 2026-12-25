#!/usr/bin/env python3
"""Erzeugt die Bilder einer SerieNN_Prompt.txt über die OpenAI-API (durchsichtige PNG).
Große Ansichten (hof_, wiese_, ws_) entstehen im Querformat in mittlerer Qualität (Wunsch 25.12.2026).
Aufruf (Sammelauftrag, halber Preis, dauert bis zu 24 Stunden, Qualität "low" wie vom Nutzer gewünscht):
  python3 quellen/bilder_api.py ZIELORDNER PROMPTDATEI [name ...]    -> gibt die Auftragsnummer aus
  python3 quellen/bilder_api.py ZIELORDNER --holen batch_...         -> Stand zeigen und fertige Bilder speichern
Den Schlüssel setzt die Netz-Vermittlung der Umgebung selbst ein; er steht nirgends in Dateien."""
import base64,json,os,re,subprocess,sys
MODELL='gpt-image-2.5-flare'
API='https://api.openai.com/v1/'
def curl(*a,roh=False):
    o=subprocess.run(['curl','-s','-m','300',*a],capture_output=True,text=True).stdout
    return o if roh else json.loads(o or '{}')
ziel,datei,nur=sys.argv[1],sys.argv[2],sys.argv[3:]
os.makedirs(ziel,exist_ok=True)
if datei=='--holen':
    b=curl(API+'batches/'+nur[0]); print('Stand:',b.get('status'),b.get('request_counts'),b.get('errors') or '')
    for feld in ('output_file_id','error_file_id'):
        if not b.get(feld): continue
        for z in curl(API+'files/'+b[feld]+'/content',roh=True).splitlines():
            r=json.loads(z); d=(r.get('response') or {}).get('body') or {}
            if 'data' not in d: print(r['custom_id'],'FEHLER',json.dumps(d or r.get('error'))[:300]); continue
            open(f"{ziel}/{r['custom_id']}.png",'wb').write(base64.b64decode(d['data'][0]['b64_json'])); print(r['custom_id'],'ok')
    sys.exit()
text=open(datei,encoding='utf-8').read()
stil=re.sub(r'^Erstelle \d+ einzelne Bilder','Erstelle ein Bild',text.split('\n\n')[0])
extra=''.join('\n'+z for z in text.split('\n') if z.startswith('Bei den Knoten'))
with open(f'{ziel}/auftrag.jsonl','w',encoding='utf-8') as f:
    for name,motiv in re.findall(r'^\d+\. (\w+)\.png: (.+)$',text,re.M):
        if nur and name not in nur: continue
        quer=name.startswith(('hof_','wiese_','ws_'))  # Hof, Wiesenkarte, Nahansichten: Querformat mit Hintergrund
        body=dict(model=MODELL,prompt=f"{stil}\n\nMotiv: {motiv}{extra if name.startswith('knoten') else ''}",size='1536x1024' if quer else '1024x1024',quality='medium' if quer else 'low',background='opaque' if quer else 'transparent',output_format='png')
        f.write(json.dumps(dict(custom_id=name,method='POST',url='/v1/images/generations',body=body))+'\n')
up=curl(API+'files','-F','purpose=batch','-F',f'file=@{ziel}/auftrag.jsonl')
if 'id' not in up: sys.exit('FEHLER beim Hochladen: '+json.dumps(up)[:400])
b=curl(API+'batches','-H','Content-Type: application/json','-d',json.dumps(dict(input_file_id=up['id'],endpoint='/v1/images/generations',completion_window='24h')))
print('Auftrag:',b.get('id') or json.dumps(b)[:400],b.get('status'))
