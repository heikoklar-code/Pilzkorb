#!/usr/bin/env python3
"""Spieldatei fürs Claude-Artefakt: Dort sind höchstens 512 Dateien erlaubt.
Die Bilder der genannten Serien werden deshalb direkt in die Seite gepackt.
Aufruf (im Hauptordner): python3 quellen/artefakt_test.py ZIEL.html 36 37 39 40"""
import base64, json, os, re, sys
ziel, serien = sys.argv[1], sys.argv[2:]
inl = {}
for n in serien:
    txt = open(f'quellen/prompts/Serie{n}_Prompt.txt', encoding='utf-8').read()
    for name in dict.fromkeys(re.findall(r'([a-z0-9_]+)\.png', txt)):
        if not os.path.exists(f'img/motive/{name}.webp'): continue
        daten = open(f'img/motive/{name}.webp', 'rb').read()
        inl[name] = 'data:image/webp;base64,' + base64.b64encode(daten).decode()
# Bilder von Küche und Kräuterstube so nehmen, wie sie in der Seite stehen
seite = open('index.html', encoding='utf-8').read()
a_, e_ = seite.index('/*BUCH-START*/') + 14, seite.index('/*BUCH-END*/')
for name in set(re.findall(r'"img":"([a-z0-9_]+)"', seite[a_:e_])):
    daten = open(f'img/motive/{name}.webp', 'rb').read()
    inl[name] = 'data:image/webp;base64,' + base64.b64encode(daten).decode()
s = open('index.html', encoding='utf-8').read()
def pfad(ausdruck):
    return "${INL[%s]||'img/motive/'+%s+'.webp'}" % (ausdruck, ausdruck)
anzahl = 0
def ersetze(m):
    global anzahl
    anzahl += 1
    return pfad(m.group(1))
# nur Vorlagen der Form img/motive/${...}.webp
s = re.sub(r'img/motive/\$\{([^{}]+)\}\.webp', ersetze, s)
s = s.replace("img/motive/b_${k}.webp", "${INL['b_'+k]||'img/motive/b_'+k+'.webp'}")
i = s.index('<script>') + len('<script>')
s = s[:i] + '\nconst INL=' + json.dumps(inl) + ';\n' + s[i:]
open(ziel, 'w', encoding='utf-8').write(s)
print(len(inl), 'Bilder,', anzahl, 'Stellen,', len(s) // 1024, 'KB')
