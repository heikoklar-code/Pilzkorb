# Baut Antwortbilder (hk_k_*) aus vorhandenen Bildern zusammen. Aufruf aus dem Hauptordner:
# python3 -B quellen/werkstatt/heilkunde/muster/komposit.py
from PIL import Image, ImageDraw, ImageFont
P = 'img/motive/'
S = 360

def lad(n):
    return Image.open(P + n + '.webp').convert('RGBA').resize((S, S))

def leer():
    return Image.new('RGBA', (S, S), (0, 0, 0, 0))

def setz(ziel, bild, x, y, w):
    h = round(bild.height * w / bild.width)
    ziel.alpha_composite(bild.resize((w, h)), (x, y))

def maske(bild, punkte, oval=False):
    m = Image.new('L', bild.size, 0)
    d = ImageDraw.Draw(m)
    (d.ellipse if oval else d.polygon)(punkte, fill=255)
    out = Image.new('RGBA', bild.size, (0, 0, 0, 0))
    out.paste(bild, (0, 0), Image.composite(bild.split()[3], m.point(lambda v: 0), m))
    return out

def sonne():
    return maske(lad('hk_q_sonne'), [60, 0, 300, 165], oval=True)

def mond(r=34):
    m = Image.new('L', (r * 8, r * 8), 0)
    d = ImageDraw.Draw(m)
    d.ellipse([0, 0, r * 8 - 1, r * 8 - 1], fill=255)
    d.ellipse([r * 3, -r, r * 11, r * 7], fill=0)
    out = Image.new('RGBA', m.size, (92, 108, 160, 255))
    out.putalpha(m)
    return out.resize((r * 2, r * 2))

def schrift(g):
    return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf', g)

def kalender(zahl, wort):
    k = Image.new('RGBA', (150, 160), (0, 0, 0, 0))
    d = ImageDraw.Draw(k)
    d.rounded_rectangle([4, 14, 146, 156], 14, fill=(245, 232, 200, 255), outline=(110, 70, 35, 255), width=4)
    d.rounded_rectangle([4, 14, 146, 52], 14, fill=(160, 62, 40, 255), outline=(110, 70, 35, 255), width=4)
    for x in (42, 108):
        d.rounded_rectangle([x - 6, 2, x + 6, 30], 5, fill=(90, 60, 40, 255))
    d.text((75, 92), zahl, font=schrift(54), fill=(70, 45, 25, 255), anchor='mm')
    d.text((75, 135), wort, font=schrift(24), fill=(70, 45, 25, 255), anchor='mm')
    return k

def flocke():
    f = Image.new('RGBA', (240, 240), (0, 0, 0, 0))
    d = ImageDraw.Draw(f)
    import math
    for i in range(6):
        a = math.radians(60 * i)
        c, s = math.cos(a), math.sin(a)
        d.line([120, 120, 120 + 108 * c, 120 + 108 * s], fill=(70, 135, 190, 255), width=14)
        for b in (-1, 1):
            px, py = 120 + 66 * c, 120 + 66 * s
            d.line([px, py, px + 38 * math.cos(a + b * .8), py + 38 * math.sin(a + b * .8)], fill=(70, 135, 190, 255), width=11)
    return f.resize((110, 110))

def speichern(n, b):
    b.save(P + n + '.webp', 'WEBP', quality=90)
    print(n)

def mit_sonne(n, motiv):
    b = leer()
    setz(b, lad(motiv), 0, 80, 280)
    b.alpha_composite(sonne().resize((300, 300)), (112, -34))
    speichern(n, b)

def mit_mond(n, motiv):
    b = leer()
    setz(b, lad(motiv), 0, 60, 300)
    b.alpha_composite(mond(46), (260, 14))
    speichern(n, b)

mit_sonne('hk_k_dose_sonne', 'hk_haustee_fertig')
mit_sonne('hk_k_brombeer_sonne', 'hk_brombeerblatt_trocknen')
mit_sonne('hk_k_schafgarbe_sonne', 'hk_schafgarbe_buendel')
mit_sonne('hk_k_koenig_sonne', 'hk_koenigstee_trocknen')
# Eibisch-Glas in der Sonne: das Glas aus dem zweiten Schritt
import json
eib = json.load(open('quellen/werkstatt/heilkunde/muster/anwendungen/eibisch.json'))
glas = eib['bilder'][eib['schritte'][1]['b'][0]]
mit_sonne('hk_k_eibisch_sonne', glas)
mit_mond('hk_k_koenig_dunkel', 'hk_koenigstee_trocknen')

# Haustee den ganzen Tag ziehen: Tasse mit Sonne und Mond
b = leer()
setz(b, lad('hk_haustee_tasse'), 30, 90, 270)
b.alpha_composite(sonne().resize((260, 260)), (-60, -40))
b.alpha_composite(mond(40), (262, 24))
speichern('hk_k_tasse_tag', b)

# Melisse zum Trocknen aufhaengen
zweig = lad('melisse').rotate(180)
b = leer()
setz(b, zweig, 62, 58, 236)
d = ImageDraw.Draw(b)
d.rounded_rectangle([20, 24, 340, 48], 11, fill=(150, 103, 58, 255), outline=(95, 62, 32, 255), width=4)
d.line([180, 48, 180, 90], fill=(120, 88, 52, 255), width=7)
for y in (78, 88, 98):
    d.line([158, y, 202, y], fill=(188, 150, 98, 255), width=8)
speichern('hk_k_melisse_haengt', b)

# Zeit am Leinsamen-Glas
lein = json.load(open('quellen/werkstatt/heilkunde/muster/anwendungen/leinsamen.json'))
sg = lein['bilder'][lein['schritte'][1]['b'][0]]
b = leer()
setz(b, lad(sg), 0, 60, 290)
b.alpha_composite(mond(46), (262, 16))
speichern('hk_k_lein_nacht', b)
b = leer()
setz(b, lad(sg), 0, 70, 260)
setz(b, lad('taschenuhr'), 195, 0, 165)
d = ImageDraw.Draw(b)
d.text((300, 190), '1 Min.', font=schrift(32), fill=(70, 45, 25, 255), anchor='mm')
speichern('hk_k_lein_minute', b)
b = leer()
setz(b, lad('klares_wasser'), 0, 40, 310)
samen = json.load(open('quellen/werkstatt/heilkunde/muster/anwendungen/leinsamen.json'))
setz(b, lad(samen['bilder'][samen['schritte'][0]['b'][0]]), 160, 170, 200)
speichern('hk_k_lein_glas', b)

# Kalender
b = leer()
setz(b, lad(eib["bilder"]["fertig"]), 0, 70, 280)
b.alpha_composite(kalender('7', 'Tage'), (206, 4))
speichern('hk_k_eine_woche', b)
b = leer()
setz(b, lad('hk_q_schlucken'), 0, 60, 300)
b.alpha_composite(kalender('+7', 'Tage'), (210, 0))
speichern('hk_k_warten_woche', b)

# Tee wird kalt / Tasse zugedeckt
b = leer()
setz(b, lad('hk_bauchtee_fertig'), 0, 60, 300)
b.alpha_composite(flocke(), (245, 5))
speichern('hk_k_tee_kalt', b)
deckel = maske(lad('hk_haustee_tasse'), [44, 58, 262, 132], oval=True)
deckel = deckel.crop(deckel.getbbox())
tasse = lad('hk_bauchtee_fertig')
b = leer()
b.alpha_composite(tasse)
setz(b, deckel, 18, 22, 236)
speichern('hk_k_tasse_deckel', b)

# Nasse Blaetter im Glas
blatt = maske(lad('brombeerblatttee'), [268, 190, 312, 182, 355, 232, 352, 290, 300, 345, 252, 300])
blatt = blatt.crop(blatt.getbbox())
b = lad('klares_wasser')
setz(b, blatt, 108, 150, 110)
setz(b, blatt.rotate(75, expand=True), 140, 215, 115)
setz(b, blatt.rotate(-60, expand=True), 90, 205, 110)
schleier = lad('klares_wasser')
schleier.putalpha(schleier.split()[3].point(lambda v: v * 70 // 255))
b.alpha_composite(schleier)
speichern('hk_k_nass_im_glas', b)

# Gaensebluemchen am Strassenrand
rand = maske(lad('hk_q_strasse'), [0, 262, S, 215, S, S, 0, S])
b = leer()
b.alpha_composite(rand)
setz(b, lad(json.load(open('quellen/werkstatt/heilkunde/muster/anwendungen/gaensebl.json'))['bilder'][json.load(open('quellen/werkstatt/heilkunde/muster/anwendungen/gaensebl.json'))['schritte'][0]['b'][0]]), 20, 10, 270)
speichern('hk_k_gaense_strasse', b)

# Eiche am stehenden Stamm schaelen
hand = maske(lad('hk_q_ritzen'), [150, 190, 232, 176, 300, 96, S, 66, S, 215, 250, 228, 160, 210])
b = lad('eiche_rinde')
d = ImageDraw.Draw(b)
d.polygon([(130, 120), (160, 112), (196, 186), (170, 196)], fill=(196, 150, 100, 255), outline=(120, 82, 48, 255))
b.alpha_composite(hand)
speichern('hk_k_eiche_schaelen', b)

# Blutwurz zerstossen
blut = json.load(open('quellen/werkstatt/heilkunde/muster/anwendungen/blutwurz.json'))
schale = lad(blut['bilder'][blut['schritte'][0]['b'][0]])
b = leer()
setz(b, lad('g_moersern'), 110, 0, 250)
setz(b, schale, 0, 150, 220)
speichern('hk_k_blutwurz_stossen', b)

# Dose im Kuehlschrank (deckt das Tuch im Fach ab)
b = lad('hk_q_kuehlschrank')
setz(b, lad('hk_haustee_fertig'), 72, 50, 148)
speichern('hk_k_dose_kuehlschrank', b)
