#!/usr/bin/env python3
"""Sammelauftrag für die Raum-Hintergründe (Serie 159): Querformat, deckend, niedrige Qualität.
Abholen mit: python3 quellen/bilder_api.py ZIELORDNER --holen batch_..."""
import json,os,re,subprocess
ziel='/mnt/project-files/raeume/bilder/Serie159'; os.makedirs(ziel,exist_ok=True)
text=open('quellen/prompts/Serie159_Prompt.txt',encoding='utf-8').read()
stil=re.sub(r'^Erstelle \d+ einzelne Bilder','Erstelle ein Bild',text.split('\n\n')[0])
def curl(*a): return json.loads(subprocess.run(['curl','-s','-m','300',*a],capture_output=True,text=True).stdout or '{}')
API='https://api.openai.com/v1/'
with open(f'{ziel}/auftrag.jsonl','w',encoding='utf-8') as f:
    for name,motiv in re.findall(r'^\d+\. (\w+)\.png: (.+)$',text,re.M):
        body=dict(model='gpt-image-2.5-flare',prompt=f'{stil}\n\nMotiv: {motiv}',size='1536x720',quality='low',background='opaque',output_format='png')
        f.write(json.dumps(dict(custom_id=name,method='POST',url='/v1/images/generations',body=body))+'\n')
up=curl(API+'files','-F','purpose=batch','-F',f'file=@{ziel}/auftrag.jsonl')
assert 'id' in up, up
b=curl(API+'batches','-H','Content-Type: application/json','-d',json.dumps(dict(input_file_id=up['id'],endpoint='/v1/images/generations',completion_window='24h')))
print(b.get('id'),b.get('status'),b.get('errors'))
