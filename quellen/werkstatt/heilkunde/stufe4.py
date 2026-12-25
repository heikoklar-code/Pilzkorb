# -*- coding: utf-8 -*-
"""Heilkunde Stufe 4 "Essige" (noch nicht im Spiel). Aufbau wie stufe5.py.
r(Schlüssel, Name, Bilder[in zeitlicher Reihenfolge, letztes = Hauptbild], Wald-Zutaten, weitere Zutaten, Schritte, falsche Zutaten, kurzer Oma-Satz, Text)"""
def r(k, n, bilder, wald, dazu, schritte, falsch, oma, text):
    return {'k': k, 'n': n, 'img': bilder[-1], 'bilder': bilder, 'w': wald, 'z': dazu, 's': schritte, 'f': falsch, 'o': oma, 't': text}

NAME = 'Essige'
EINLEITUNG = ['Diesmal holen wir die Kraft der Pflanzen mit Essig heraus. Das nennt man einen Auszug: Die Pflanze liegt eine Weile darin, und dann wird abgeseiht, also durch ein Tuch gegossen, damit die '
 'Pflanzenteile zurückbleiben.',
 'Essig ist sauer und hält gut. Alles muss bedeckt sein, und Deckel aus Metall mag er nicht.']

STUFE = [
 r('kraeuteressig', 'Kräuteressig', ['thymian', 'apfelessig', 'hk_kraeuteressig_fertig'], {'baer': 1},
   ['guter Apfelessig', 'Thymian', 'eine saubere Flasche'],
   ['Die Kräuter waschen und gut trocknen', 'In die Flasche stecken', 'Mit Essig auffüllen, bis alles bedeckt ist', 'Einige Wochen ziehen lassen', 'Abseihen'],
   ['mit Wasser verlängern', 'Kräuter herausschauen lassen', 'Backpulver dazu'],
   'Was aus dem Essig herausschaut, schimmelt.',
   ['Im Frühling, wenn der Bärlauch kommt, haben wir uns den Geschmack in die Flasche geholt. Ein Schuss davon an den Salat, und der halbe Winter ist vergessen.',
    'Beim Bärlauch schaust du jedes Blatt an, denn Maiglöckchen und Herbstzeitlose sehen ihm ähnlich und sind sehr giftig. Bist du nicht ganz sicher, nimmst du nur Thymian. Die Kräuter werden gewaschen, gut abgetrocknet und in eine saubere Flasche gesteckt. Guter Apfelessig mit mindestens fünf Prozent Säure kommt darüber, bis alles bedeckt ist. Nach zwei bis drei Wochen seihen wir ab, also gießen durch ein Tuch.',
    'Die Säure im Essig hält die Flasche haltbar, aber nur, wenn nichts herausschaut. Siehst du Schimmel oder wird es seltsam schleimig, kommt alles weg.']),
 r('salbeiessig', 'Salbeiessig', ['salbei', 't_salbei', 'hk_salbeiessig_fertig'], {},
   ['Salbeiblätter', 'Apfelessig', 'ein Glas'],
   ['Die Blätter anwelken lassen', 'Grob schneiden', 'Mit Essig bedecken', 'Ziehen lassen und ab und zu schütteln', 'Abseihen und verdünnt benutzen'],
   ['unverdünnt trinken', 'Milch', 'Öl und Wasser'],
   'Ein Schuss ins Waschwasser bei schwitziger Haut. Immer verdünnt.',
   ['Im Hochsommer, wenn alle schwitzten, stand bei uns eine Flasche Salbeiessig neben der Waschschüssel. Ein Schuss ins Wasser, damit wurde sich abgerieben.',
    'Wir schneiden die Blätter am Vormittag und lassen sie einen Tag anwelken, also etwas schlapp werden. Dann grob schneiden, ins Glas geben und mit Apfelessig bedecken. Zwei bis drei Wochen steht es und wird ab und zu geschüttelt. Danach seihen wir es durch ein Tuch ab.',
    'Benutzt wird er immer verdünnt: ein Schuss auf eine Schüssel Wasser. Dass Waschen damit gegen Schwitzen hilft, ist nicht bewiesen, es erfrischt aber. Nimm ihn nicht in die Augen und nicht auf wunde Haut. Getrunken wird er nicht, denn Salbei in großen Mengen bekommt nicht gut, schon gar nicht in der Schwangerschaft.']),
 r('oxymel', 'Sauerhonig', ['t_thymian', 'apfelessig', 'hk_oxymel_fertig'], {},
   ['Honig', 'Apfelessig', 'getrockneter Thymian', 'ein Glas'],
   ['Thymian ins Glas geben', 'Honig und Essig verrühren', 'Darübergießen', 'Ein paar Wochen ziehen lassen und schütteln', 'Abseihen und löffelweise in Wasser nehmen'],
   ['kochend heiß rühren', 'Salz bis zum Rand', 'für den Säugling'],
   'Schon die alten Griechen mischten Honig mit Essig. Für Kinder unter einem Jahr ist er nichts.',
   ['Oxymel heißt einfach Sauerhonig. Schon vor sehr langer Zeit haben die Griechen Honig mit Essig gemischt. Bei uns gab es ihn im Winter, wenn der Husten anfing.',
    'Getrockneter Thymian kommt ins Glas. Honig und Apfelessig werden verrührt, etwa drei Löffel Honig auf einen Löffel Essig, und darübergegossen. Zwei bis drei Wochen steht das Glas und wird geschüttelt. Dann seihen wir ab, also gießen durch ein Tuch. Genommen wird ein Löffel in einem Glas Wasser.',
    'Thymian ist bei verschleimtem Husten auch heute anerkannt, als Tee oder Auszug. Unser Sauerhonig selbst ist ein Hausmittel. Wegen des Honigs nie für Kinder unter einem Jahr. Bei Fieber, Luftnot oder Husten, der länger als eine Woche geht, gehst du zum Arzt.']),
 r('nesselessig', 'Brennnessel-Haarwasser', ['nessel', 'nessel_spitzen', 'hk_nesselessig_fertig'], {'nessel': 2},
   ['Apfelessig', 'Wasser', 'eine Flasche'],
   ['Brennnesseln mit Handschuhen schneiden', 'Mit Wasser aufkochen und ziehen lassen', 'Abseihen und abkühlen', 'Einen Schuss Essig dazu', 'Nach dem Waschen über den Kopf gießen'],
   ['heiß auf den Kopf', 'Zucker', 'Speiseöl'],
   'Deine Uroma hatte Zöpfe bis zum Gürtel und schwor darauf. Augen zu dabei.',
   ['Deine Uroma hatte Zöpfe bis zum Gürtel und schwor auf ihr Brennnesselwasser. Jeden Samstag nach dem Waschen wurde es über den Kopf gegossen.',
    'Die jungen Spitzen schneiden wir mit Handschuhen. Sie kommen in den Topf mit Wasser, werden aufgekocht und ziehen dann, bis das Wasser dunkelgrün ist. Abseihen, also durch ein Tuch gießen, ganz abkühlen lassen und einen Schuss Apfelessig dazu.',
    'Das Haar fühlt sich danach glatt an und glänzt, dafür sorgt vor allem der Essig. Dass Brennnessel Haare wachsen lässt, ist nicht bewiesen. Das Wasser hält sich nicht lange: in den Kühlschrank und in zwei Tagen verbrauchen. Augen zu beim Gießen, und bei Ausfall in Büscheln oder wunder Kopfhaut fragst du den Arzt.']),
]
