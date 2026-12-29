#!/usr/bin/env python3
"""Gaststube mit fünf Gästen (Serie 451, Heiko 29.12.2026), neuer Versuch, mittlere Qualität, Sammelauftrag.
Aufruf: python3 auftrag_gast2.py MUELLER.png LEHRERIN.png  (aus dem Lager-Ordner)
Abholen: python3 quellen/bilder_api.py ZIELORDNER --holen batch_..."""
import base64,io,json,os,re,subprocess,sys
from PIL import Image
ziel='/mnt/project-files/gaststube/Serie451'; os.makedirs(ziel,exist_ok=True)
text=open('quellen/prompts/Serie451_Prompt.txt',encoding='utf-8').read()
kopf=text.split('\n\n'); stil=re.sub(r'^Erstelle 2 einzelne Bilder.*?\(Serie 451\)\.','Erstelle ein Bild.',kopf[0])+'\n\n'+kopf[1]
def url(p):
    im=Image.open(p).convert('RGBA'); bg=Image.new('RGBA',im.size,(235,230,220,255)); bg.alpha_composite(im)
    if max(bg.size)>1536: bg.thumbnail((1536,1536))
    b=io.BytesIO(); bg.convert('RGB').save(b,'JPEG',quality=92)
    return dict(image_url='data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode())
ref=['img/raeume/gaststube.webp','img/motive/nb_wanderer.webp','img/motive/nb_postbotin.webp','img/motive/nb_foerster.webp']+sys.argv[1:3]
with open(f'{ziel}/auftrag.jsonl','w',encoding='utf-8') as f:
    for name,motiv in re.findall(r'^\d+\. (\w+)\.png: (.+)$',text,re.M):
        body=dict(model='gpt-image-2.5-flare',prompt=f'{stil}\n\nMotiv: {motiv}',images=[url(p) for p in ref],size='1536x720',quality='medium',background='opaque',output_format='png')
        f.write(json.dumps(dict(custom_id=name,method='POST',url='/v1/images/edits',body=body))+'\n')
API='https://api.openai.com/v1/'
def curl(*a): return json.loads(subprocess.run(['curl','-s','-m','300','-H','Authorization: Bearer dummy',*a],capture_output=True,text=True).stdout or '{}')
up=curl(API+'files','-F','purpose=batch','-F',f'file=@{ziel}/auftrag.jsonl')
assert 'id' in up, up
b=curl(API+'batches','-H','Content-Type: application/json','-d',json.dumps(dict(input_file_id=up['id'],endpoint='/v1/images/edits',completion_window='24h')))
print(b.get('id'),b.get('status'),b.get('errors'))
