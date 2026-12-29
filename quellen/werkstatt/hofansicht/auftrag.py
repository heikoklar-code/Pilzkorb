#!/usr/bin/env python3
"""Tierecke (Heiko 29.12.2026), mittlere Qualität, Sammelauftrag mit Vorlage.
Aufruf aus dem Lager-Ordner: auftrag.py SERIE VORLAGE.  Abholen: python3 quellen/bilder_api.py ZIEL --holen batch_..."""
import base64,io,json,os,re,subprocess,sys
from PIL import Image
serie,vorlage=sys.argv[1],sys.argv[2]
ziel=f'/mnt/project-files/hofansicht/Serie{serie}'; os.makedirs(ziel,exist_ok=True)
assert not os.path.exists(f'{ziel}/auftrag.jsonl'), 'schon bestellt'
text=open(f'quellen/prompts/Serie{serie}_Prompt.txt',encoding='utf-8').read()
stil=text.split('\n\n')[0]
b=io.BytesIO(); Image.open(vorlage).convert('RGB').save(b,'JPEG',quality=92)
ref='data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
with open(f'{ziel}/auftrag.jsonl','w',encoding='utf-8') as f:
    for name,motiv in re.findall(r'^\d+\. (\w+)\.png: (.+)$',text,re.M):
        body=dict(model='gpt-image-2.5-flare',prompt=f'{stil}\n\nMotiv: {motiv}',images=[dict(image_url=ref)],size='1536x720',quality='medium',background='opaque',output_format='png')
        f.write(json.dumps(dict(custom_id=name,method='POST',url='/v1/images/edits',body=body))+'\n')
API='https://api.openai.com/v1/'
def curl(*a): return json.loads(subprocess.run(['curl','-s','-m','300','-H','Authorization: Bearer dummy',*a],capture_output=True,text=True).stdout or '{}')
up=curl(API+'files','-F','purpose=batch','-F',f'file=@{ziel}/auftrag.jsonl')
assert 'id' in up, up
r=curl(API+'batches','-H','Content-Type: application/json','-d',json.dumps(dict(input_file_id=up['id'],endpoint='/v1/images/edits',completion_window='24h')))
print(r.get('id'),r.get('status'),r.get('errors'))
