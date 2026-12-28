#!/usr/bin/env python3
"""Setzt Fensterblick und Kamin aus den alten Stuben-Bildern in die neue Stube mit Oma und Opa.
Aufruf: python3 quellen/werkstatt/raeume/jahreszeiten_oma.py NEU.png ZIELORDNER"""
import sys,os
from PIL import Image,ImageDraw,ImageFilter
neu=Image.open(sys.argv[1]).convert('RGB'); ziel=sys.argv[2]; os.makedirs(ziel,exist_ok=True)
FENSTER=(328,136,512,334); KAMIN=(816,242,1182,449)
def maske(box):
    m=Image.new('L',neu.size,0); ImageDraw.Draw(m).rectangle(box,fill=255); return m.filter(ImageFilter.GaussianBlur(3))
neu.save(f'{ziel}/stube.webp',quality=88)
for n in ['fruehling','fruehling-kalt','sommer','herbst','herbst-kalt']:
    alt=Image.open(f'img/raeume/stube-{n}.webp').convert('RGB')
    im=Image.composite(alt,neu,maske(FENSTER))
    im=Image.composite(alt,im,maske(KAMIN))
    im.save(f'{ziel}/stube-{n}.webp',quality=88)
