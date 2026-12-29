#!/usr/bin/env python3
# Plakat "Der Wissenshof auf einen Blick". Aufruf: python3 build.py SPIELORDNER ZIEL.html
# Bilder und Schrift kommen aus dem Spielordner. Zahlen: Stand wissenshof, 28.12.2026.
import sys, pathlib

GAME = pathlib.Path(sys.argv[1]).resolve().as_uri()
W, H = 2400, 1697

def img(n, s=80, cls=''):
    return f'<img class="{cls}" src="{GAME}/img/motive/{n}.webp" style="width:{s}px;height:{s}px" alt="">'

def box(x, y, w, h, inner, cls=''):
    return f'<div class="box {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{inner}</div>'

def lock(t):
    return f'<span class="lock">🔑 {t}</span>'

def pin(n):
    return f'<b class="pin">{n}</b>'

# Währungen als kleine Marken
WI = '<b class="c wi">Wissen</b>'
PU = '<b class="c pu">Punkte</b>'
TA = '<b class="c ta">Taler</b>'
HS = '<b class="c hs">Handschlag</b>'

out = []
a = out.append
arrows = []   # (Pfad, Farbe, gestrichelt)

def arrow(d, col='#8a5a32', dash=False, w=6):
    arrows.append((d, col, dash, w))

# ---------- Kopf ----------
a(f'''<header><div><h1>Der Wissenshof auf einen Blick</h1>
<p>Teil 1: Der Pilzkorb · Was du tun kannst und was wozu führt</p></div>
<div class="money">
<div>{WI}<span>für neue Wissensstufen und Baupläne</span></div>
<div>{PU}<span>machen deinen Ruf: höhere Preise, Omas Geschichten</span></div>
<div>{TA}<span>für Ausrüstung, Zutaten und Material</span></div>
<div>{HS}<span>5 davon öffnen Garten oder Stall</span></div>
</div></header>''')

# ---------- Kreislauf ----------
a('<h2 style="left:40px;top:170px">Der Kreislauf: so spielst du</h2>')
steps = [
    ('henkelkorb', '1 Sammeln', 'Wald, Wiese und Bach.<br>Ein Besuch = ein Monat.'),
    ('oma_sitzend', '2 Bestimmen', f'Deine Oma prüft den Korb.<br>Bringt {PU} und {WI}.'),
    ('einweckglas', '3 Bevorraten', 'Trocknen, einwecken,<br>Sauerkraut, dörren.'),
    ('abkochtopf', '4 Zubereiten', f'Kochbuch und Heilkunde.<br>Neu gelernt: {PU} {WI}'),
    ('taler_stapel', '5 Nutzen', f'Essen, Gäste bewirten,<br>helfen {HS}<br>verkaufen {TA}'),
]
for i, (p, t, s) in enumerate(steps):
    x = 40 + i * 470
    a(box(x, 222, 430, 138, f'{img(p,112)}<div><h3>{t}</h3><p>{s}</p></div>', 'step'))
    if i < 4:
        arrow(f'M{x+434} 291 L{x+466} 291', '#c8642a', False, 8)
arrow('M2135 362 C2135 408 2000 402 1200 402 C400 402 255 408 255 366', '#c8642a', True, 5)
a('<div class="tag" style="left:1000px;top:387px">und im nächsten Monat wieder hinaus</div>')

# ---------- Was führt wozu ----------
a('<h2 style="left:40px;top:428px">Was führt wozu</h2>')
a('<div class="note" style="left:360px;top:440px;width:560px;font-size:19px"><span class="lock">🔑 Stufe 1</span> heißt: Naturkunde-Stufe 1 bestanden.</div>')

def node(x, y, w, h, pic, title, cond, text, cls=''):
    a(box(x, y, w, h, f'{img(pic,86) if pic else ""}<div><h3>{title}</h3>{lock(cond) if cond else ""}<p>{text}</p></div>', 'node ' + cls))

# Spalte A: Start
node(40, 500, 370, 150, 'stein', f'{pin(1)} Wald und Wiese', '', 'Von Anfang an 35 Arten, dazu die Zutaten deiner Gerichte. Essbares nehmen, Geschütztes stehen lassen.', 'start')
node(40, 668, 370, 140, 'wissensbuch', 'Naturkunde', '', 'Omas Wissensbuch mit 7 Stufen (unten). Jede Stufe öffnet Neues.', 'key')
node(40, 826, 370, 148, 'fisch_forelle', f'{pin(2)} Angeln am Bach', 'Stufe 1', 'Wurm und Brotteig, dazu 3 Fliegen im Monat. Würmer aus dem Kompost.')
node(40, 992, 370, 150, 'huehner_eier', f'{pin(3)} Hof', '', 'Hühner: Eier und Federn. Kompost: Würmer und Erde für die Beete. Jeden Monat einmal.', 'start')

# Spalte B: Küche und Heilkunde
node(470, 500, 420, 150, 'kraeuterquark', f'{pin(4)} Küche und Kochbuch', 'Stufe 1', '5 Stufen, je 12 Gerichte. <b>10 öffnen die nächste.</b> Übung: schönere Teller.')
node(470, 668, 420, 140, 'brotzeitbrett', f'{pin(5)} Gaststube', 'Stufe 1', f'3 Gäste je Monat. Gerichte bringen {TA}: 5 bis 20. Wünsche passen zum Monat.')
node(470, 826, 420, 162, 'hk_teekanne_zu', f'{pin(6)} Offizin', 'Stufe 2 + 10 Gerichte', 'Heilkunde in 7 Stufen: Tee, Auskochen, Hausmittel, Essige, Salben, Säfte, Bonbons. 10 öffnen die nächste.')
node(470, 1006, 420, 136, 'sauerkraut_topf', f'{pin(7)} Vorrat', '', 'Lager und Haltbarmachen: trocknen, mahlen, einwecken, Gärtopf, dörren.', 'start')

# Spalte C: Nachbarn
node(950, 500, 380, 150, 'nb_gaertner', 'Der Gärtner klopft', 'Küche offen', f'Gib ihm, was er braucht: {HS} und Saatgut. Ab 15: guter Nachbar.')
node(950, 668, 380, 150, 'garten', f'{pin(8)} Eigener Garten', '5× Gärtner', f'18 Gemüse und Kräuter, 4 Beete. Säen, pflegen, ernten. {PU} {WI}')
node(950, 836, 380, 150, 'obstpresse', 'Streuobstwiese', 'eigener Garten', 'Obstbäume und Haselnuss. Pflanzen im Herbst oder Frühjahr, Ernte nach 9 Monaten.')
node(950, 1006, 380, 136, 'kartoffelsuppe', 'Frische Zutaten', '', f'Vom Hof und aus dem Garten: beim Kochen 3 {PU} je Sorte extra.', 'soft')
node(1390, 500, 380, 150, 'nb_baeuerin', 'Die Bäuerin klopft', 'Küche offen', f'Hilf ihr: {HS}, Milch und Eier. Ab 15: gute Nachbarin.')
node(1390, 668, 380, 150, 'ziege_weiss', f'{pin(9)} Stall und Butter', '5× Bäuerin', 'Zwei Ziegen: Milch von März bis November, Frischkäse. Butter schütteln.')
node(1390, 836, 380, 150, 'schaf', 'Schafe', '3 Ziegen-Monate', 'Schur von April bis Juni. Ab 6 Ziegen-Monaten auch zwei Kaninchen.')

node(1390, 1006, 380, 136, 'opa_imker', f'{pin(12)} Opas Bienen', 'eigener Garten', 'Auf der Wiese. 7 Stufen, 15 Handgriffe, eigenes Volk: Honig und Wachs.')

# Pfeile Zusammenhänge
arrow('M225 652 L225 662', '#2f6d8a')
arrow('M412 720 C440 720 440 575 466 575', '#2f6d8a')
arrow('M412 738 L466 738', '#2f6d8a')
arrow('M412 760 C440 760 440 890 466 890', '#2f6d8a')
arrow('M225 810 L225 822', '#2f6d8a')
arrow('M892 575 L946 575', '#7a3b8a')
arrow('M1140 652 L1140 664', '#7a3b8a')
arrow('M1140 820 L1140 832', '#4f7d2a')
arrow('M1140 988 L1140 1002', '#4f7d2a')
arrow('M892 545 C940 545 900 472 1000 472 L1500 472 C1560 472 1580 480 1580 496', '#7a3b8a', True, 4)
arrow('M1580 652 L1580 664', '#7a3b8a')
arrow('M1580 820 L1580 832', '#4f7d2a')
arrow('M1388 790 C1345 800 1375 1062 1334 1066', '#4f7d2a')
a('<div class="tag" style="left:1130px;top:458px">gekocht oder gemischt → Nachbarn helfen</div>')

# ---------- Hofbild mit Nummern ----------
hx, hy, hw, hh = 1810, 500, 550, 256
a(f'<div class="hof" style="left:{hx}px;top:{hy}px;width:{hw}px;height:{hh}px;background-image:url({GAME}/img/hof/herbst.jpg)"></div>')
# Lage der Orte im Hofbild (Koordinaten des Spiels: 844 x 390)
def at(n, gx, gy):
    # Bild wird auf die Höhe gefüllt und seitlich beschnitten
    s = hh / 390
    ox = (844 * s - hw) / 2
    gx = max(24, min(820, gx))
    a(f'<b class="pin big" style="left:{hx+gx*s-ox-20}px;top:{hy+gy*s-20}px">{n}</b>')
at(1, 792, 96); at(3, 130, 318); at(4, 318, 166); at(5, 528, 150); at(6, 182, 180); at(7, 522, 220); at(8, 60, 250); at(9, 72, 98); at(10, 674, 170); at(11, 765, 300)
a(f'<div class="cap" style="left:{hx}px;top:{hy+hh+6}px;width:{hw}px">Dein Hof: die Zahlen zeigen, wo was ist. 2 (Bach) liegt im Wald, 12 (Bienen) auf der Wiese.</div>')

node(1810, 808, 550, 158, 'sackkarre', f'{pin(10)} Werkbank und Bastelstube', '', f'Baupläne kosten {WI}, dazu Material. 3× fehlerfrei gebaut = <b>Meisterstück</b>: verschenken, weitergeben, Markt im Herbst. In der Bastelstube: <b>Filzen</b>.', 'start')
node(1810, 984, 550, 158, 'geldbeutel', f'{pin(11)} Markt', '', f'Verkaufen und einkaufen, auch Weidenruten. Besserer Ruf = mehr {TA}', 'start')

# ---------- 7 Stufen ----------
a('<h2 style="left:40px;top:1162px">Dein Weg: 7 Stufen Naturkunde</h2>')
a('<div class="note" style="left:668px;top:1174px">Für jede Stufe: alle Gruppen im Quiz bei Oma bestehen (mindestens 80 %) und mit Wissen abschließen. Stufe 1 lesen kannst du sofort.</div>')
stufen = [
    ('stufe1_neuling', 'Neuling', 40, ['Küche, Gaststube, Angeln', 'Doppelgänger im Wald erkennen', 'Mindestmaß beim Angeln', '+40 Arten']),
    ('stufe2_lehrling', 'Lehrling', 80, ['Offizin', 'Nase für Pilze in der Nähe', '1 Angelfliege mehr', '+46 Arten, z. B. Trüffel']),
    ('stufe3_geselle', 'Geselle', 130, ['Pilz, Kraut, Frucht: +1 Punkt', 'seltene Fische öfter', 'Fisch bringt mehr Taler', '+40 Arten']),
    ('stufe4_wandergeselle', 'Wandergeselle', 190, ['1 Fundstelle mehr', '1 Kraut mehr im Monat', '+40 Arten']),
    ('stufe5_meister', 'Meister', 260, ['seltene Pilze öfter', '¼ mehr Punkte bei Oma', '+40 Arten, z. B. Wildkatze']),
    ('stufe6_altmeister', 'Altmeister', 340, ['das Wissen der Stufe 7 wird frei']),
    ('stufe7_hueter', 'Hüter des Wissens', 0, ['der ganze Weg geschafft', 'gib dein Wissen weiter']),
]
for i, (b, t, k, L) in enumerate(stufen):
    x = 40 + i * 334
    preis = f'kostet {k} Wissen' if k else 'kostet nichts'
    a(box(x, 1224, 312, 222, f'<div class="sh">{img(b,74)}<div><h3>{i+1} {t}</h3><span class="lock w">{preis}</span></div></div><ul>' + ''.join(f'<li>{z}</li>' for z in L) + '</ul>', 'stufe'))
    if i < 6:
        arrow(f'M{x+313} 1262 L{x+331} 1262', '#c8642a', False, 6)
a('<div class="cap" style="left:40px;top:1453px;width:2320px">Je Stufe 25 Punkte, ein Titel und ein Abzeichen. Kochbuch Stufe 2 bringt außerdem ¼ mehr Taler für Kräuter und Früchte, Kochbuch Stufe 3 ein Fünftel mehr für alles.</div>')

# ---------- Unterer Streifen ----------
def panel(x, w, title, inner):
    a(box(x, 1482, w, 196, f'<h3>{title}</h3>{inner}', 'panel'))

tiere = [('eichhoernchen_spur', 'Eichhörnchen', 0), ('igel', 'Igel', 0), ('reh', 'Reh', 0), ('fuchs', 'Fuchs', 0),
         ('dachs', 'Dachs', 1), ('buntspecht_t', 'Buntspecht', 0)]
ti = [('Eichhörnchen','0'),('Igel','0'),('Reh','0'),('Fuchs','0'),('Buntspecht','0'),('Frischling','0'),('Waldameise','0'),
      ('Dachs','1'),('Marienkäfer','1'),('Feldhase','1'),('Rothirsch','1'),('Feuersalamander','1'),
      ('Weinbergschnecke','2'),('Blindschleiche','2'),('Erdkröte','2'),('Eisvogel','2'),('Waldkauz','2'),('Frosch','2'),('Siebenschläfer','2'),('Langohr','2'),('Kaisermantel','2'),
      ('Baummarder','4'),('Wildkatze','5')]
grp = {}
for n, s in ti:
    grp.setdefault(s, []).append(n)
namen = {'0': 'ab Start', '1': 'nach Stufe 1', '2': 'nach Stufe 2', '4': 'nach Stufe 4', '5': 'nach Stufe 5'}
panel(40, 620, '23 Tierfreundschaften',
      '<p>Begegnen = 1 Punkt, Futter auslegen = 3. Ab 6 Freunde, ab 20 beste Freunde, jedes Mal mit neuer Hilfe. Ein bester Freund besucht den Hof.</p>'
      + ''.join(f'<p class="sm"><b>{namen[s]}:</b> {", ".join(v)}</p>' for s, v in grp.items()))
panel(678, 420, 'Ausrüstung am Markt',
      '<table>' + ''.join(f'<tr><td>{n}</td><td class="r">{t}</td><td>{w}</td></tr>' for n, t, w in [
          ('Wanderschuhe', 40, '1 Fundstelle mehr'), ('Kupfertopf', 70, '+2 Taler je Gast'), ('Pilzmesser', 90, '+1 Punkt je Pilz'),
          ('Marktstand', 120, 'Preise +⅕'), ('Bestimmungsbuch', 150, '+1 Wissen je Fund'), ('Kräutergarten', 260, 'Vorrat jeden Monat')]) + '</table>')
panel(1116, 430, 'Baupläne (Preis in Wissen)',
      '<p class="sm"><b>Tiere:</b> Igelhaufen 30, Insektenhotel, Nistkasten, Futterhaus 45.</p>'
      '<p class="sm"><b>Hof, Garten:</b> Besen 30, Trockenrahmen, Korb 60, Frühbeet 75.</p>'
      '<p class="sm"><b>Vorrat:</b> Stampfer 30, Hobel 45, Kellerregal 60.</p>'
      '<p class="sm"><b>Handwerk:</b> Nesselschnur 25, Löffel 35, Mauer 55.</p>'
      '<p class="sm"><b>Bienen:</b> 7 Pläne von 15 bis 50.<br><b>Filzen:</b> Seife 20, Kissen 35, Hausschuhe 55.</p>')
panel(1564, 380, 'Selbst essen hilft',
      '<table>' + ''.join(f'<tr><td><b>{n}</b></td><td>{w}</td></tr>' for n, w in [
          ('Scharfe Augen', 'mehr Kräuter'), ('Warm ums Herz', 'mehr Funde im Winter'), ('Gestärkt', 'Punkte extra'),
          ('Ruhige Hand', 'leichter angeln'), ('Wegzehrung', '3 Monate Punkte'), ('Heller Kopf', 'Wissen im Quiz')]) + '</table><p class="sm">Immer nur ein Gericht wirkt.</p>')
panel(1962, 398, 'Ruf, Quiz, Abzeichen',
      '<p class="sm"><b>Ruf:</b> Waldneuling bis Waldlegende, 10 Titel: Punkte (200 bis 15000) und Naturkunde-Stufe.</p>'
      '<p class="sm"><b>Quiz:</b> Wald-Quiz, Verwechslungen, Vogelstimmen. <b>Sicher im Ohr:</b> ab 5 Stimmen Gartenhelfer.</p>'
      '<p class="sm"><b>Abzeichen:</b> Fernglas, Naturschützer, Schmetterlingsfreund. <b>Übersicht:</b> 🏆 oben neben den Talern.</p>')

# ---------- Seite ----------
svg = f'<svg class="arrows" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
defs = ''.join(f'<marker id="m{c[1:]}" markerUnits="userSpaceOnUse" markerWidth="22" markerHeight="22" refX="14" refY="11" orient="auto"><path d="M2 2 L18 11 L2 20 Z" fill="{c}"/></marker>' for c in {c for _, c, _, _ in arrows})
svg += f'<defs>{defs}</defs>' + ''.join(
    f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" {"stroke-dasharray=\"2 14\"" if dash else ""} marker-end="url(#m{c[1:]})"/>'
    for d, c, dash, w in arrows) + '</svg>'

font = lambda f: f"@font-face{{font-family:G;font-weight:600 800;src:url({GAME}/fonts/{f}.woff2)}}"
css = font('grandstander-latin') + '''
@page{size:2400px 1697px;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
body{width:2400px;height:1697px;overflow:hidden;background:#f3e2bc radial-gradient(ellipse at 50% 30%,#fdf6e3,#f1ddb2);font-family:G,sans-serif;font-weight:600;color:#2a1a0e;-webkit-print-color-adjust:exact;position:relative}
body:before{content:"";position:absolute;inset:12px;border:6px solid #8a5a32;border-radius:28px}
header{position:absolute;left:40px;top:34px;width:2320px;display:flex;justify-content:space-between;align-items:center}
h1{font-size:76px;font-weight:800;color:#8a3b12;line-height:1.05}
header p{font-size:28px}
.money{display:grid;grid-template-columns:auto auto;gap:10px 28px;font-size:19px;white-space:nowrap}
.money div{display:flex;gap:10px;align-items:center}
.c{display:inline-block;border-radius:12px;padding:0 9px;color:#fff;font-weight:800;font-size:.95em;white-space:nowrap}
.wi{background:#2f6d8a}.pu{background:#b5521d}.ta{background:#8f6a00}.hs{background:#7a3b8a}
h2{position:absolute;font-size:40px;font-weight:800;color:#8a3b12}
.box{position:absolute;background:#fffaec;border:3px solid #8a5a32;border-radius:20px;box-shadow:0 5px 0 rgba(90,58,30,.18)}
.step,.node{display:flex;gap:12px;align-items:center;padding:8px 14px}
.step h3{font-size:30px}.step p{font-size:19px;line-height:1.3}
.node h3{font-size:22px;line-height:1.15;font-weight:800}.node p{font-size:17px;line-height:1.25}
.node img{flex:none}
.node.start{border-color:#4f7d2a}.node.key{background:#e4f1f4;border-color:#2f6d8a;border-width:5px}.node.soft{border-style:dashed}
.lock{display:inline-block;background:#f2b632;border-radius:10px;padding:0 8px;font-size:15px;font-weight:800;margin:2px 0}
.lock.w{background:#cfe6ee}
.pin{display:inline-flex;align-items:center;justify-content:center;width:27px;height:27px;border-radius:50%;background:#c8642a;color:#fff;font-size:16px;vertical-align:2px}
.pin.big{position:absolute;width:40px;height:40px;font-size:21px;border:3px solid #fff;box-shadow:0 2px 6px rgba(0,0,0,.45);z-index:3}
.hof{position:absolute;background-size:cover;background-position:center;border:5px solid #8a5a32;border-radius:20px}
.cap,.note{position:absolute;font-size:19px;text-align:center}
.note{text-align:left;font-size:21px;width:1700px}
.tag{position:absolute;background:#f3e2bc;padding:0 12px;font-size:19px;border-radius:12px;z-index:2}
svg.arrows{position:absolute;left:0;top:0;pointer-events:none;z-index:1}
.stufe{padding:10px 12px}.sh{display:flex;gap:8px;align-items:center}.stufe h3{font-size:21px;line-height:1.15}
.stufe ul{list-style:none;margin-top:6px}.stufe li{font-size:17px;line-height:1.28;padding-left:14px;position:relative}
.stufe li:before{content:"•";position:absolute;left:0;color:#c8642a}
.panel{padding:6px 14px;overflow:hidden}.panel h3{font-size:22px;color:#8a3b12}.panel p{font-size:15.5px;line-height:1.18}
.panel p.sm{font-size:14px;margin-top:1px}
table{border-collapse:collapse;font-size:15.5px;width:100%}td{padding:0 4px 0 0;line-height:1.19;white-space:nowrap}td.r{text-align:right;padding-right:10px;color:#8a3b12;font-weight:800}
.panel th{font-weight:800}
'''
html = f'<!DOCTYPE html><html lang="de"><meta charset="utf-8"><title>Wissenshof Plakat</title><style>{css}</style><body>{"".join(out)}{svg}</body></html>'
pathlib.Path(sys.argv[2]).write_text(html, encoding='utf-8')
