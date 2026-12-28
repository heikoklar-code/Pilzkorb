#!/usr/bin/env python3
"""Raumbilder mit eingemalter Oma (Variante B) und Opa (Serie 425, Heiko 28.12.2026), mittlere Qualität, Sammelauftrag.
Aufruf aus dem Lager-Ordner. Abholen: python3 quellen/bilder_api.py ZIELORDNER --holen batch_..."""
import base64,io,json,os,re,subprocess
from PIL import Image
ziel='/mnt/project-files/raeume/bilder/Serie425'; os.makedirs(ziel,exist_ok=True)
text=open('quellen/prompts/Serie425_Prompt.txt',encoding='utf-8').read()
stil=re.sub(r'^Erstelle 6 einzelne Bilder.*?\(Serie 425\)\.','Erstelle ein Bild.',text.split('\n\n')[0])
def url(p):
    im=Image.open(p).convert('RGBA'); bg=Image.new('RGBA',im.size,(235,230,220,255)); bg.alpha_composite(im)
    b=io.BytesIO(); bg.convert('RGB').save(b,'JPEG',quality=92)
    return dict(image_url='data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode())
ref={'stube':['img/raeume/stube.webp','img/motive/oma_kraeuter.webp','img/motive/opa_schnitzt.webp'],
 'kueche':['img/raeume/kueche.webp','img/motive/oma_kraeuter.webp'],
 'kraeuter':['img/raeume/kraeuter.webp','img/motive/oma_kraeuter.webp']}
with open(f'{ziel}/auftrag.jsonl','w',encoding='utf-8') as f:
    for name,motiv in re.findall(r'^\d+\. (\w+)\.png: (.+)$',text,re.M):
        raum=name.split('_')[0]
        for v in 'ab':
            body=dict(model='gpt-image-2.5-flare',prompt=f'{stil}\n\nMotiv: {motiv}',images=[url(p) for p in ref[raum]],size='1536x720',quality='medium',background='opaque',output_format='png')
            f.write(json.dumps(dict(custom_id=f'{raum}_{v}',method='POST',url='/v1/images/edits',body=body))+'\n')
API='https://api.openai.com/v1/'
def curl(*a): return json.loads(subprocess.run(['curl','-s','-m','300','-H','Authorization: Bearer dummy',*a],capture_output=True,text=True).stdout or '{}')
up=curl(API+'files','-F','purpose=batch','-F',f'file=@{ziel}/auftrag.jsonl')
assert 'id' in up, up
b=curl(API+'batches','-H','Content-Type: application/json','-d',json.dumps(dict(input_file_id=up['id'],endpoint='/v1/images/edits',completion_window='24h')))
print(b.get('id'),b.get('status'),b.get('errors'))
