# Übernimmt die Bilder der Serie 387 nach img/motive/ (360 x 360, WebP) und beschriftet die Dosen.
# Aufruf im Hauptordner: python3 -B quellen/werkstatt/heilkunde/quelle7/bilder.py ORDNER_MIT_PNG
import glob, os, sys
from PIL import Image, ImageDraw, ImageFont
SCHRIFT = 'fonts/grandstander-latin.woff2'
NAMEN = {'salbeibonbon': ['Salbei-', 'bonbons'], 'wegbonbon': ['Spitzwegerich-', 'bonbons'], 'thymianbonbon': ['Thymian-', 'bonbons'],
 'minzbonbon': ['Pfefferminz-', 'bonbons'], 'fichtenbonbon': ['Fichtenspitzen-', 'bonbons'], 'eibischpastille': ['Eibisch-', 'Pastillen'],
 'anisfenchel': ['Anis-Fenchel-', 'Bonbons'], 'honigbonbon': ['Honig-', 'bonbons'], 'malzbonbon': ['Malz-', 'bonbons'],
 'melissebonbon': ['Melissen-', 'bonbons'], 'holubonbon': ['Holunderblüten-', 'bonbons'], 'hagebonbon': ['Hagebutten-', 'bonbons']}

def font(g, w):
    f = ImageFont.truetype(SCHRIFT, g); f.set_variation_by_axes([w]); return f

def etikett(im):
    """Findet das leere cremefarbene Etikett (größte helle, warme Fläche unten) und gibt sein Rechteck."""
    r, g, b, a = im.split(); px = im.load(); W, H = im.size
    m = Image.new('L', im.size, 0); mp = m.load()
    for y in range(H // 3, H):
        for x in range(W):
            R, G, B, A = px[x, y]
            if A > 240 and R > 190 and G > 185 and B > 165 and 5 < R - B < 45: mp[x, y] = 255
    best = None
    for sx in range(200, 700, 50):
        for sy in range(560, 820, 30):
            if mp[sx, sy] != 255: continue
            ImageDraw.floodfill(m, (sx, sy), 128)
            teil = m.point(lambda v: 255 if v == 128 else 0); n = teil.histogram()[255]
            if not best or n > best[0]: best = (n, teil.getbbox())
            ImageDraw.floodfill(m, (sx, sy), 64)
    return best[1]

def beschrifte(im, k):
    x0, y0, x1, y1 = (103, 575, 646, 815) if k == 'holubonbon' else etikett(im); b, h = x1 - x0, y1 - y0
    d = ImageDraw.Draw(im); z = NAMEN[k]; g = int(h * .26)
    while max(d.textlength(t, font=font(g, 800)) for t in z) > b * .88: g -= 2
    for i, t in enumerate(z):
        d.text(((x0 + x1) / 2, y0 + h * (.31 + .27 * i)), t, font=font(g, 800), fill=(110, 52, 20, 255), anchor='mm')
    d.text(((x0 + x1) / 2, y0 + h * .83), 'Datum: ________', font=font(int(h * .13), 600), fill=(90, 70, 50, 255), anchor='mm')

q = sys.argv[1]
for p in sorted(glob.glob(os.path.join(q, 'hk7_*.png'))):
    n = os.path.basename(p)[:-4]
    if n == 'hk7_minzbonbon_einruehren':  # gleicher Topf wie bei der Melisse
        p = os.path.join(q, 'hk7_melissebonbon_einruehren.png')
    im = Image.open(p).convert('RGBA')
    if n == 'hk7_hagebonbon_seihen':  # Schleier im Hintergrund entfernen
        im.putalpha(im.getchannel('A').point(lambda v: 0 if v < 150 else v))
    if n.endswith('_dose'): beschrifte(im, n[4:-5])
    im.resize((360, 360), Image.LANCZOS).save(f'img/motive/{n}.webp', quality=86)
