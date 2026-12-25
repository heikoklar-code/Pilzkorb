# -*- coding: utf-8 -*-
"""Heilkunde Zusatz A, Nachtrag: Wacholderbeere (25.12.2026). Siehe LIESMICH_Zusatz_A.md."""
def r(k, n, bilder, wald, dazu, schritte, falsch, oma, text):
    return {'k': k, 'n': n, 'img': bilder[-1], 'bilder': bilder, 'w': wald, 'z': dazu, 's': schritte, 'f': falsch, 'o': oma, 't': text}

STUFE = [
 r('wacholderbeere', 'Wacholderbeeren für die Verdauung', ['z_wacholder', 'hka_wacholder_moersern', 'hka_wacholder_seihen'], {},
   ['getrocknete Wacholderbeeren', 'Wasser'],
   ['Einen knappen Teelöffel Beeren abmessen', 'Im Mörser andrücken', 'Mit sprudelnd kochendem Wasser übergießen', 'Zugedeckt zehn Minuten ziehen lassen', 'Abseihen und zum Essen trinken'],
   ['Beeren vom Sadebaum', 'Beeren vom Zierstrauch im Garten', 'eine Handvoll auf eine Tasse'],
   'Ein paar kleine Kugeln, und der schwere Braten liegt leichter.',
   ['Wacholder gehört seit alter Zeit zu fettem Essen: ins Sauerkraut, an den Braten, ans Wild. Das war nicht nur für den Geschmack. Die Beeren regen die Verdauungssäfte an und helfen bei Völlegefühl, Aufstoßen und Blähungen. Pfarrer Kneipp ließ sie bei schwachem Magen kauen, und Hildegard von Bingen kochte daraus einen Trank für Brust, Lunge und Leber.',
    'Für den Tee nimmst du einen knappen Teelöffel getrockneter Beeren, das sind etwa zwei Gramm. Drück sie im Mörser an, damit das Öl herauskommt. Sprudelnd kochendes Wasser darüber, Deckel drauf, zehn Minuten warten, abseihen. Eine Tasse zum Essen, höchstens drei am Tag. Bekannt ist auch die Beerenkur: am ersten Tag fünf Beeren kauen, jeden Tag eine mehr bis fünfzehn, dann ebenso wieder zurück.',
    'Als Gewürz kann ihn jeder nehmen. Als Tee oder Kur ist er nichts für Schwangere, für Kinder und Jugendliche und für alle mit kranken Nieren, denn sein scharfes Öl kann die Nieren reizen. Nach vier Wochen ist Pause. Und sammle nur vom Gemeinen Wacholder mit spitzen Nadeln: Der Sadebaum ist sehr giftig.']),
]

LERNEN = {
 'wacholderbeere': {
  'merk': ['Andrücken, dann zehn Minuten zugedeckt ziehen lassen.',
           'Ein knapper Teelöffel je Tasse, höchstens drei Tassen am Tag und höchstens vier Wochen.',
           'Als Tee oder Kur nicht in der Schwangerschaft, nicht für Kinder und nicht bei kranken Nieren.'],
  'fragen': [
   ['Warum drückst du die Beeren an?', 'damit das Öl herauskommt', 'damit sie süß werden', 'damit sie schneller trocknen'],
   ['Wie viel kommt in eine Tasse?', 'ein knapper Teelöffel', 'eine Handvoll', 'eine ganze Schale'],
   ['Wer lässt den Tee weg?', 'wer kranke Nieren hat', 'wer gern Sauerkraut isst', 'wer früh aufsteht'],
  ]},
}
