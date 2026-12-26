# -*- coding: utf-8 -*-
"""Quelle für Heilkunde Stufe 6 "Säfte". Bilder: a~b heißt "a, wenn es das Bild schon gibt, sonst b".
S(bild, kurz, Text, woran man es merkt, Oma-Satz, Achtung)   Q(Frage, (richtig, Bild), (falsch, Antwort darauf, Bild), ...)"""
def S(b, was, t, m, w='', a=''):
    return (b, was, t, m, w, a)

EINLEITUNG = [
 'Saft ist die Kraft der Pflanze in flüssiger Form. So hatten wir im Winter etwas vom Sommer im Regal. Drei Wege gibt es, ihn zu gewinnen, und du lernst alle drei.',
 'Erstens mit Dampf: Ein Dampfentsafter hat drei Töpfe übereinander. Unten kocht Wasser, oben liegen die Früchte im Sieb, und in der Mitte sammelt sich der Saft. Er läuft durch einen Schlauch in die Flasche. Zweitens durch Pressen: Blätter, Wurzeln oder Kraut werden zerkleinert und durch ein Tuch ausgedrückt. Das heißt Presssaft. Drittens durch Ziehen und Gären: Heißes Wasser oder Salz holen den Saft heraus, wie bei der Schlehe und beim Sauerkraut.',
 'Beim Lagern kommt es auf Sauberkeit an. Flaschen und Verschlüsse werden heiß gespült und zehn Minuten in kochendem Wasser ausgekocht. Heißer Saft kommt bis knapp unter den Rand hinein, sofort verschlossen. Kühl und dunkel hält er etwa ein Jahr. Offen gehört er in den Kühlschrank und ist in wenigen Tagen ausgetrunken. Frische Presssäfte sind nichts fürs Regal: Sie werden gleich getrunken oder eingefroren. Riecht ein Saft gärig, schäumt er, schimmelt er oder wölbt sich der Deckel, kommt er weg.',
]

E = []
def A(**x):
    E.append(x)

A(k='saftgrund', n='Saft machen und lagern', grund=True,
 dauer='Etwa 1,5 bis 2 Stunden: vorbereiten, 30 bis 90 Minuten entsaften, abfüllen',
 warum='Der Dampf braucht Zeit, bis die Fruchtwände aufplatzen und der Saft abtropft.',
 oma='Erst alles sauber, dann der Saft. So hat es bei uns nie gegoren.', lob='Jetzt kannst du jede Flasche füllen, die der Garten hergibt.',
 z=['reife, gesunde Früchte','Wasser','saubere Flaschen mit Verschluss'], geraete='Dampfentsafter, großer Topf zum Auskochen, Trichter, Tuch, Etiketten', falsch=['faule Früchte','Spülmittel in die Flasche','Essig'],
 schritte=[
  S('hk6_auskochen','Flaschen im kochenden Wasser','Flaschen und Verschlüsse heiß spülen und zehn Minuten in kochendem Wasser auskochen.','Die Flaschen sind klar und riechen nach nichts.','Was nicht sauber ist, fängt an zu gären.','Kaltes Glas in kochendes Wasser kann springen: kalt aufsetzen und zusammen heiß werden lassen.'),
  S('hk6_dampf_aufbau','Wasser im unteren Topf','Unten Wasser einfüllen, so viel wie die Anleitung deines Geräts sagt. Saftauffang und Fruchtsieb daraufsetzen.','Der Schlauch hängt am Saftauffang und ist abgeklemmt.','Ohne Klemme läuft der Saft auf den Herd.'),
  S('hk6_dampf_herd','Entsafter auf dem Herd','Früchte ins Sieb, Deckel darauf, Wasser zum Kochen bringen und je nach Frucht 30 bis 90 Minuten dämpfen.','Im Auffang steht der Saft, die Früchte im Sieb fallen zusammen.','Schau nach, ob unten noch Wasser ist.','Dampf und Saft sind sehr heiß. Kinder bleiben weg.'),
  S('hk6_abfuellen_heiss','Saft läuft in die Flasche','Die heißen Flaschen auf ein feuchtes Tuch stellen, den Saft durch den Schlauch bis knapp unter den Rand füllen und sofort verschließen.','Die Flasche ist fast voll, der Verschluss sitzt fest.','Beim Abkühlen zieht sich der Deckel an.','Flaschen nur mit Tuch anfassen.'),
  S('hk6_lagern','Flaschen im dunklen Regal','Abkühlen lassen, Name und Datum auf das Etikett schreiben und kühl und dunkel stellen.','Kein Deckel wölbt sich, nichts schäumt.','Die älteste Flasche kommt zuerst dran.')],
 griff=('Heiß abfüllen','Heiß abfüllen',[('hk6_auskochen','Flaschen auskochen.'),('hk6_abfuellen_heiss','Heiß bis knapp unter den Rand füllen.'),('hk6_lagern','Verschlossen abkühlen, beschriften, dunkel lagern.')]),
 fragen=[
  ('Die Flaschen sind gespült. Was jetzt?', ('zehn Minuten auskochen','hk6_auskochen'), ('gleich kalt befüllen','Dann gären Reste mit.','hk6_lagern')),
  ('Wohin mit der vollen, kalten Flasche?', ('kühl und dunkel','hk6_lagern'), ('in die Sonne','Licht und Wärme verderben den Saft.','hk_q_sonne')),
  ('Du hast eine Flasche geöffnet. Wohin?', ('in den Kühlschrank','hk_q_kuehlschrank'), ('neben den Herd','Dort verdirbt er in kurzer Zeit.','hk_q_sonne'))],
 merkfrage=('Wann kommt eine Flasche weg?', 'wenn der Deckel gewölbt ist, es schäumt oder gärig riecht', ('wenn der Saft dunkel ist','Dunkel darf er sein.'), ('wenn sie ein halbes Jahr alt ist','Gut verschlossen hält er länger.')),
 merk=['Flaschen und Verschlüsse vorher auskochen.','Heiß füllen, sofort verschließen, kühl und dunkel lagern.','Gewölbter Deckel, Schaum oder Gärgeruch heißt wegwerfen.'])

def dampf(k, n, wald, bereit_z, frucht_bild, vorb1, vorb2, dauer, farbe, oma, lob, text, falsch, fragen, merk, merkfrage):
    """Saft aus dem Dampfentsafter: zwei eigene Vorbereitungsschritte, dann entsaften, abfüllen, beschriften."""
    A(k=k, n=n, wald=wald, t=text, bilder=[frucht_bild, f'hk6_{k}_vor', f'hk6_{k}_fertig'],
      dauer=dauer, warum='Der Dampf braucht Zeit, bis die Früchte aufplatzen und allen Saft hergeben.', oma=oma, lob=lob,
      z=bereit_z, geraete='Dampfentsafter, ausgekochte Flaschen, Tuch, Etikett', falsch=falsch,
      schritte=[vorb1, vorb2,
        S('hk6_dampf_herd','Entsafter auf dem Herd','Unten Wasser, oben die Früchte ins Sieb, Deckel darauf und dämpfen, bis die Früchte zusammengefallen sind.','Im Auffang steht '+farbe+' Saft.','Schau nach, ob unten noch Wasser ist.','Dampf und Saft sind sehr heiß.'),
        S(f'hk6_{k}_abfuellen',n+' läuft in die Flasche','Den heißen Saft in die ausgekochte Flasche füllen und sofort verschließen.','Die Flasche ist voll bis knapp unter den Rand.','Mit dem Tuch anfassen.'),
        S(f'hk6_{k}_fertig','Saftflasche mit Etikett','Abkühlen lassen, Etikett mit Name und Datum aufkleben, kühl und dunkel stellen.','Da steht deine Flasche: '+n+'.','So findest du sie im Winter wieder.')],
      griff=('Entsaften','Mit Dampf entsaften',[('hk6_dampf_aufbau','Unten Wasser, dann Auffang und Sieb.'),('hk6_dampf_herd','Dämpfen und das Wasser im Blick behalten.'),('hk6_abfuellen_heiss','Heiß abfüllen.')]),
      fragen=fragen, merk=merk, merkfrage=merkfrage)

dampf('holunder','Holundersaft',{'holu':3},['reife schwarze Holunderbeeren','Wasser','nach Wunsch Zucker','saubere Flaschen'],'holunder_beeren~holundersaft',
 S('hk6_holunder_vor','Dolden mit reifen Beeren sortieren','Nur ganz reife, schwarze Dolden nehmen. Grüne und rote Beeren und dicke Stiele herausschneiden.','Alle Beeren glänzen dunkel.','Was grün ist, bleibt draußen.'),
 S('hk6_holunder_waschen','Dolden im Wasser waschen','Die Dolden kurz und vorsichtig im Wasser schwenken und abtropfen lassen.','Keine Tierchen und kein Staub mehr.','Zieh Handschuhe an, der Saft färbt.'),
 'Etwa 2 Stunden: sortieren, 45 bis 60 Minuten entsaften, abfüllen','dunkelroter','Roh macht er Bauchweh, gekocht wärmt er durch den Winter.','Das ist der Winterschatz vom Hollerbusch.',
 ['Der Holunder stand bei uns am Stall, und im September hingen die Dolden schwer und schwarz. Daraus wurde Saft für die kalte Zeit. Bei uns hieß er auch Fliederbeersaft.',
  'Wichtig: Roh ist Holunder nicht gut. In den Beeren, Stielen und Kernen steckt ein Stoff, von dem dir übel wird. Beim Erhitzen über 80 Grad wird er abgebaut. Darum nur reife Beeren, grüne heraus, und immer durch den Dampfentsafter. Die Farbe geht kaum aus der Kleidung.',
  'Heiß getrunken, mit etwas Wasser und Honig, galt er als das Mittel, wenn die Erkältung kam: Er wärmt und bringt zum Schwitzen. Bewiesen ist eine Heilwirkung nicht. Honig nie für Kinder unter einem Jahr.'],
 ['rohe Beeren','grüne Beeren','Blätter'],
 [('Die Dolde hat noch grüne Beeren. Was tust du?',('herausschneiden','hk6_holunder_vor'),('mitentsaften','Die unreifen haben am meisten von dem Stoff.','hk6_dampf_herd')),
  ('Darfst du den Saft roh aus den Beeren trinken?',('nein, erst erhitzen','hk6_dampf_herd'),('ja, frisch ist am besten','Roh macht er übel.','hk6_holunder_waschen')),
  ('Wohin mit der vollen Flasche?',('kühl und dunkel','hk6_lagern'),('ans Fenster','Licht nimmt ihm Farbe und Kraft.','hk_q_sonne'))],
 ['Holunder nie roh: erst erhitzen.','Grüne Beeren und Stiele kommen weg.','Heiß getrunken wärmt er, ein Heilmittel ist er nicht bewiesen.'],
 ('Woran erkennst du reifen Holunder?','die Beeren sind glänzend schwarz',('die Beeren sind grün','Dann ist er unreif.'),('die Dolde ist weiß','Das ist die Blüte.')))

A(k='sanddorn', n='Sanddornsaft', bilder=['sanddorn','hk6_sanddorn_passieren','hk6_sanddorn_fertig'], wald={},
 t=['Sanddorn leuchtet im Spätsommer und Herbst orange an dornigen Zweigen. Von der Küste kennt man ihn, er wächst aber auch in vielen Gärten.',
  'Die Beeren platzen beim Pflücken. Darum der alte Trick: Zweige abschneiden, über Nacht einfrieren und am nächsten Morgen die Beeren abschütteln. Wild steht Sanddorn oft unter Schutz. Schneide nur im eigenen Garten oder mit Erlaubnis. Für rohen Saft zerdrückst du die Beeren und streichst sie durch ein feines Sieb. Er ist sehr sauer, also mit Wasser oder Honig mischen.',
  'Sanddorn hat ein Vielfaches an Vitamin C gegenüber der Zitrone. Roh und kalt bleibt das am besten erhalten. Der rohe Saft hält im Kühlschrank nur wenige Tage, eingefroren viele Monate.'],
 dauer='Über Nacht einfrieren, am Morgen etwa 45 Minuten', warum='Erst die Kälte macht die Beeren fest, sodass sie vom Zweig fallen, ohne zu platzen.',
 oma='Sauer ist er, dass es dir das Gesicht zusammenzieht. Aber im Februar dankst du ihm.', lob='So viel Sommer in so kleinen Beeren.',
 z=['Sanddornzweige aus dem eigenen Garten','ein wenig Wasser','nach Wunsch Honig'], geraete='Gartenschere, Handschuhe, Gefrierfach, Schüssel, feines Sieb, saubere Flasche', falsch=['Salz','Essig','fremde Sträucher ohne Erlaubnis'],
 schritte=[
  S('hk6_sanddorn_schneiden','Zweige mit der Schere schneiden','Mit Handschuhen die fruchttragenden Zweige abschneiden. Nur so viele, wie du verarbeiten kannst.','Die Beeren sind kräftig orange.','Lass dem Strauch genug.'),
  S('hk6_sanddorn_schuetteln','gefrorene Beeren abschütteln','Die Zweige über Nacht einfrieren und die Beeren über einer Schüssel abschütteln.','Die Beeren fallen wie Perlen herunter.','So bleiben die Finger heil.'),
  S('hk6_sanddorn_passieren','Beeren durch das Sieb streichen','Die Beeren antauen lassen, zerdrücken, etwas Wasser dazu und durch ein feines Sieb streichen.','Kerne und Schalen bleiben im Sieb.'),
  S('hk6_sanddorn_fertig','Saftflasche mit Etikett','In eine saubere Flasche füllen, Etikett mit Name und Datum, ab in den Kühlschrank.','Der Saft ist dick und leuchtend orange.','Schütteln vor dem Trinken.')],
 griff=('Passieren','Durch das Sieb streichen',[('hk6_sanddorn_passieren','Zerdrückte Beeren mit dem Löffel durch das Sieb streichen.')]),
 fragen=[('Wie bekommst du die Beeren vom Zweig?',('einfrieren und abschütteln','hk6_sanddorn_schuetteln'),('einzeln zerren','Dann platzen sie in der Hand.','hk6_sanddorn_schneiden')),
  ('Der Strauch steht wild am Dünenweg. Was tust du?',('stehen lassen, nur mit Erlaubnis','sanddorn'),('Zweige mitnehmen','Wild ist er oft geschützt.','hk6_sanddorn_schneiden')),
  ('Wohin mit dem rohen Saft?',('in den Kühlschrank','hk_q_kuehlschrank'),('ins warme Regal','Roher Saft verdirbt dort schnell.','hk_q_sonne'))],
 merk=['Zweige einfrieren, dann fallen die Beeren ab.','Wild oft geschützt: nur eigener Garten oder mit Erlaubnis.','Roher Saft hält nur wenige Tage kühl, länger nur gefroren.'],
 merkfrage=('Was bleibt beim kalten Saft am besten erhalten?','das Vitamin C',('die Dornen','Die bleiben draußen.'),('die Kerne','Die bleiben im Sieb.')))

A(k='schlehe', n='Schlehensaft', bilder=['schlehe','hk6_schlehe_giessen','hk6_schlehe_fertig'], wald={},
 t=['Die Schlehe ist die wilde Schwester der Pflaume. Ihre blauen Kugeln ziehen einem den Mund zusammen. Erst der Frost macht sie milder.',
  'Sammle nach dem ersten Frost oder leg die Früchte zwei Tage ins Gefrierfach. Dann in einen Topf, kochendes Wasser darüber und einen Tag ziehen lassen. Abseihen, den Saft wieder aufkochen und erneut darübergießen, drei- bis viermal an drei bis vier Tagen. Zerdrück die Früchte nicht: In den Kernen steckt ein Stoff, aus dem Blausäure werden kann. Ganz bleiben die Kerne unbedenklich.',
  'Schlehen haben Gerbstoffe, die die Schleimhaut zusammenziehen. Darum gurgelte man mit dem Saft, wenn Mund oder Hals leicht entzündet waren. Wird es nach zwei Tagen nicht besser oder kommt Fieber, gehst du zum Arzt.'],
 dauer='Drei bis vier Tage, jeden Tag nur ein paar Minuten', warum='Das heiße Wasser holt jeden Tag ein wenig mehr Farbe und Geschmack aus den ganzen Früchten.',
 oma='Lass den Frost für dich arbeiten, und zerquetsch mir die Kerne nicht.', lob='Geduld gehabt, und dafür Saft wie Rubin.',
 z=['Schlehen nach dem Frost','Wasser','etwas Zucker'], geraete='großer Topf mit Deckel, Sieb, ausgekochte Flaschen', falsch=['Schlehen zerstampfen','Salz','unreife grüne Früchte'],
 schritte=[
  S('hk6_schlehe_sammeln','Schlehen im Reif sammeln','Mit Handschuhen nach dem ersten Frost sammeln und waschen. Den Vögeln bleibt der größte Teil.','Die Früchte sind blau bereift und etwas weich.','Die Dornen stechen böse.'),
  S('hk6_schlehe_giessen','kochendes Wasser auf Schlehen','Die ganzen Früchte in den Topf geben, mit kochendem Wasser bedecken, zudecken und einen Tag stehen lassen.','Das Wasser wird rot.','Nicht rühren und nicht drücken.','Kochendes Wasser verbrüht.'),
  S('hk6_schlehe_seihen','Saft durch das Sieb gießen','Den Saft abseihen, aufkochen und wieder über die Früchte gießen. Das drei- bis viermal.','Jeden Tag wird der Saft dunkler.'),
  S('hk6_schlehe_fertig','Saftflasche mit Etikett','Am Ende mit Zucker nach Geschmack aufkochen, heiß in Flaschen füllen, verschließen, Etikett darauf.','Dunkelrot und klar.')],
 griff=('Abseihen','Abseihen ohne zu drücken',[('hk6_schlehe_seihen','Locker durchs Sieb gießen, nichts zerquetschen.')]),
 fragen=[('Wann sammelst du Schlehen?',('nach dem ersten Frost','hk6_schlehe_sammeln'),('wenn sie noch grün sind','Dann sind sie ungenießbar.','schlehe_bluete')),
  ('Was machst du mit den Früchten im Topf?',('ganz lassen und übergießen','hk6_schlehe_giessen'),('zerstampfen','Dann kommt der Stoff aus den Kernen heraus.','hk6_schlehe_seihen')),
  ('Wie oft wird übergossen?',('drei- bis viermal, je einen Tag','hk6_schlehe_seihen'),('einmal fünf Minuten','Dann bleibt der Saft dünn.','hk6_schlehe_giessen'))],
 merk=['Schlehen erst nach Frost oder Gefrierfach.','Kerne nicht zerdrücken.','Zum Gurgeln bei leichtem Halsweh, bei Fieber zum Arzt.'],
 merkfrage=('Warum gurgelte man mit Schlehensaft?','seine Gerbstoffe ziehen die Schleimhaut zusammen',('weil er nach nichts schmeckt','Er schmeckt kräftig herb.'),('weil er Fieber heilt','Das tut er nicht.')))

dampf('johannis','Schwarzer Johannisbeersaft',{},['schwarze Johannisbeeren','Wasser','nach Wunsch Zucker','saubere Flaschen'],'hk6_johannis_frucht',
 S('hk6_johannis_frucht','Rispen vom Strauch pflücken','Im Juli die reifen schwarzen Beeren mit ihren Rispen pflücken.','Die Beeren sind tiefschwarz und geben leicht nach.','Die Rispen dürfen mit hinein.'),
 S('hk6_johannis_vor','Beeren waschen','Kurz waschen, Blätter und faule Beeren herauslesen.','Nur gesunde Beeren liegen im Sieb.'),
 'Etwa 1,5 Stunden: waschen, 45 Minuten entsaften, abfüllen','fast schwarzer','Ein Glas heißer Johannisbeersaft, und der Hals dankt es.','Der Sommer ist in der Flasche.',
 ['Schwarze Johannisbeeren riechen streng und würzig, das ganze Laub duftet danach. Im Juli sind sie reif.',
  'Im Dampfentsafter geben sie viel dunklen Saft. Ein wenig Zucker macht ihn milder und haltbarer. Vom Herd weg heiß in die Flaschen. Vorsicht, die Flecken sind hartnäckig.',
  'Die Beeren haben sehr viel Vitamin C, auch wenn beim Erhitzen ein Teil verloren geht. Bei Heiserkeit und Halsweh trank man ihn warm verdünnt oder gurgelte damit. Das ist Hausmittel-Erfahrung, kein Ersatz für den Arzt.'],
 ['unreife Beeren','Salz','Essig'],
 [('Wann sind die Beeren reif?',('wenn sie tiefschwarz sind','hk6_johannis_frucht'),('wenn sie noch grün sind','Dann sind sie sauer und saftarm.','johannisbeere_rot')),
  ('Was liest du vor dem Entsaften heraus?',('Blätter und faule Beeren','hk6_johannis_vor'),('alle Kerne','Die bleiben im Sieb von selbst zurück.','hk6_dampf_herd')),
  ('Wie trinkst du ihn bei Halsweh?',('warm mit Wasser verdünnt','hk6_johannis_fertig'),('kochend heiß','Das verbrennt den Hals.','hk6_dampf_herd'))],
 ['Schwarze Johannisbeeren sind reich an Vitamin C.','Heiß abfüllen, dunkel lagern.','Warm verdünnt ein Hausmittel für den Hals.'],
 ('Was steckt reichlich in der schwarzen Johannisbeere?','Vitamin C',('Alkohol','Nein, keiner.'),('Fett','Kaum etwas.')))

dampf('heidelsaft','Heidelbeersaft',{'heidel':2},['Heidelbeeren','Wasser','nach Wunsch Zucker','saubere Flaschen'],'heidel',
 S('hk6_heidelsaft_sammeln','Heidelbeeren mit der Hand pflücken','Die reifen Beeren mit der Hand pflücken, ohne Kamm, damit die Sträuchlein heil bleiben.','Blau bereift, die Finger werden dunkel.','Nimm nur, was du verbrauchst.'),
 S('hk6_heidelsaft_vor','Heidelbeeren waschen','Gründlich waschen und Blättchen herauslesen.','Nur Beeren im Sieb.'),
 'Etwa 1,5 Stunden: verlesen, 40 Minuten entsaften, abfüllen','dunkelvioletter','Saft ist fein, aber bei Durchfall greif zu den getrockneten.','Blaue Zunge inklusive.',
 ['Im Juli ging es mit Körbchen in den Wald, und am Abend hatten alle blaue Münder. Ein Teil der Beeren wurde zu Saft.',
  'Waldbeeren wäschst du gründlich. Beim Dämpfen wird es weit über 60 Grad heiß, das macht auch Eier vom Fuchsbandwurm unschädlich, falls welche daran wären. Einfrieren allein tut das nicht.',
  'Gut zu wissen, damit du nicht durcheinanderkommst: Gegen leichten Durchfall und wunde Stellen im Mund sind die getrockneten Beeren anerkannt, für Erwachsene und Kinder ab zwölf. Frische Beeren und Saft wirken nicht so. Viel davon kann den Darm sogar lockern.'],
 ['unreife Beeren','Blätter','Salz'],
 [('Womit pflückst du?',('mit der Hand','hk6_heidelsaft_sammeln'),('die Sträucher ausreißen','Dann wächst dort nichts mehr.','heidel_bluete')),
  ('Was macht das Dämpfen nebenbei?',('die Hitze macht Bandwurmeier unschädlich','hk6_dampf_herd'),('nichts, Einfrieren reicht','Das Gefrierfach tötet sie nicht.','hk_q_kuehlschrank')),
  ('Was hilft anerkannt bei leichtem Durchfall?',('getrocknete Heidelbeeren','hk6_heidelsaft_trocken'),('viel frischer Saft','Der lockert den Darm eher.','hk6_heidelsaft_fertig'))],
 ['Waldbeeren waschen und erhitzen.','Saft ist zum Genießen, die getrockneten Beeren sind das alte Durchfallmittel.','Nur mit der Hand pflücken und genug stehen lassen.'],
 ('Welche Heidelbeeren helfen bei leichtem Durchfall?','getrocknete',('frische','Die lockern eher.'),('gezuckerte','Zucker hilft dabei nicht.')))

dampf('quitte','Quittensaft',{},['reife gelbe Quitten','Wasser','nach Wunsch Zucker','saubere Flaschen'],'quitte_zweig',
 S('hk6_quitte_vor','Flaum mit dem Tuch abreiben','Den grauen Flaum mit einem trockenen Tuch gründlich abreiben, er schmeckt bitter. Dann waschen.','Die Quitte ist glatt und glänzt.','Reib, bis nichts mehr staubt.'),
 S('hk6_quitte_schneiden','Quitte in Würfel schneiden','Blüte und Stiel entfernen und in grobe Stücke schneiden. Schale und Gehäuse dürfen mit, die Kerne nicht zerhacken.','Die Stücke sind etwa nussgroß.','Quitten sind hart. Nimm ein festes Messer und ein rutschfestes Brett.','Vom Körper weg schneiden.'),
 'Etwa 2 bis 2,5 Stunden: putzen, 60 bis 90 Minuten entsaften, abfüllen','goldgelber','Roh beißt du dir die Zähne aus. Gekocht duftet das ganze Haus.','Gold in der Flasche.',
 ['Die Quitte reift im Oktober und duftet so stark, dass sie früher in den Wäscheschrank gelegt wurde.',
  'Roh ist sie hart und herb. Im Dampfentsafter wird aus ihr ein goldener Saft. Die Kerne bleiben ganz, denn zerbissen oder zermahlen kann aus ihnen Blausäure werden. Die Stücke, die übrig bleiben, ergeben noch Mus oder Quittenbrot, so wird nichts weggeworfen.',
  'Quitten bringen Vitamin C, Gerbstoffe und Pektin mit, das ist der Stoff, der Gelee fest macht. In der alten Küche galt ihr Saft als mild für Magen und Hals. Bewiesen ist das nicht.'],
 ['ungeriebener Flaum','zerhackte Kerne','Salz'],
 [('Was machst du zuerst mit der Quitte?',('den Flaum abreiben','hk6_quitte_vor'),('roh hineinbeißen','Sie ist steinhart und herb.','quitte_zweig')),
  ('Was machst du mit den Kernen?',('ganz lassen','hk6_quitte_schneiden'),('im Mixer zermahlen','Dann kann Blausäure entstehen.','hk6_dampf_herd')),
  ('Was machst du mit den Stücken nach dem Entsaften?',('zu Mus oder Quittenbrot','quittenbrot'),('in die Flasche stecken','Dort gehört nur Saft hinein.','hk6_quitte_fertig'))],
 ['Flaum immer abreiben.','Kerne nicht zerkleinern.','Die Reste ergeben noch Quittenbrot.'],
 ('Warum reibt man den Flaum ab?','er schmeckt bitter',('er färbt blau','Nein.'),('er macht den Saft sauer','Sauer ist die Frucht selbst.')))

def press(k, n, wald, text, zutaten, schritt1, schritt2, oma, lob, falsch, fragen, merk, merkfrage, bild1, extra_s=None, dauer='Etwa 30 Minuten, dann gleich trinken oder einfrieren'):
    A(k=k, n=n, wald=wald, t=text, bilder=[bild1, f'hk6_{k}_pressen', f'hk6_{k}_fertig'], dauer=dauer,
      warum='Ein Presssaft ist frisch am besten. Die Zeit geht ins Waschen, Zerkleinern und kräftige Ausdrücken.', oma=oma, lob=lob,
      z=zutaten, geraete='Brett, Messer, Mörser, sauberes Leinentuch, Schale, kleine saubere Flasche', falsch=falsch,
      schritte=[schritt1, schritt2,
        S(f'hk6_{k}_stampfen','Zerkleinern im Mörser','Klein schneiden und im Mörser zu Brei stampfen, mit ein bis zwei Löffeln sauberem Wasser.','Der Brei ist saftig und grün.' if k!='kartoffel' else 'Der Brei ist fein und nass.','Geduld, erst der Brei gibt Saft.'),
        S(f'hk6_{k}_pressen','durch das Tuch drücken','Den Brei in das Leinentuch schlagen und über der Schale kräftig ausdrehen.','Im Tuch bleibt nur trockenes Mark.','Dreh, bis nichts mehr tropft.'),
        S(f'hk6_{k}_fertig','kleine Flasche mit Etikett','In die kleine Flasche füllen, Name und Datum darauf, sofort trinken oder in den Kühlschrank.','Eine kleine Flasche genügt.','Frisch ist er am besten.')],
      griff=('Auspressen','Durch das Tuch pressen',[(f'hk6_{k}_stampfen','Zu Brei stampfen.'),(f'hk6_{k}_pressen','Im Tuch über der Schale ausdrehen.')]),
      fragen=fragen, merk=merk, merkfrage=merkfrage)

press('nesselsaft','Brennnesselsaft',{'nessel':2},
 ['Im Frühling, wenn alle noch wintermüde waren, holte die Oma die ersten Nesselspitzen. Das war die Frühjahrskur.',
  'Mit Handschuhen die jungen Spitzen ernten, waschen, schneiden, stampfen und durch ein Tuch drücken. Beim Stampfen brechen die Brennhaare, der Saft brennt nicht mehr. Er hält sich schlecht: im Kühlschrank bis zum nächsten Tag, sonst in kleinen Portionen einfrieren.',
  'Brennnesselsaft wird aus langer Erfahrung zum Durchspülen der Harnwege bei leichten Beschwerden und bei leichten Gelenkschmerzen genommen, von Erwachsenen dreimal am Tag zwei Teelöffel voll (10 Milliliter), verdünnt. Trink dazu reichlich Wasser. Nicht bei schwacher Niere oder schwachem Herzen, wenn du wenig trinken sollst. Bei Fieber, Blut im Urin oder Brennen gehst du zum Arzt.'],
 ['junge Brennnesselspitzen','Wasser'],
 S('hk6_nesselsaft_ernten','junge Spitzen mit Handschuh ernten','Nur die oberen jungen Blätter, weit weg von Straßen und Hundewegen.','Die Blätter sind hellgrün, noch ohne Blüten.','Lass Nesseln für die Raupen stehen.'),
 S('hk6_nesselsaft_waschen','Blätter waschen','Mit Handschuhen waschen und abtropfen lassen.','Kein Sand mehr in der Schüssel.'),
 'Frühjahrsputz für den Körper, hat meine Mutter gesagt.','Grüner geht es nicht.',['alte Blätter mit Samen','Zucker','Salz'],
 [('Wann erntest du?',('im Frühling die jungen Spitzen','hk6_nesselsaft_ernten'),('im Herbst die harten Stängel','Die sind zäh und ohne Saft.','nesselfasern')),
  ('Wie hebst du ihn auf?',('kurz kühl oder eingefroren','hk_q_kuehlschrank'),('monatelang im Regal','Frischer Saft verdirbt dort schnell.','hk_q_sonne')),
  ('Wer soll ihn nicht trinken?',('wer wegen Herz oder Niere wenig trinken soll','hk_q_arzt'),('wer Gärtner ist','Gärtner dürfen.','hk6_nesselsaft_ernten'))],
 ['Junge Spitzen mit Handschuhen ernten.','Frisch verbrauchen oder einfrieren.','Nicht bei schwachem Herz oder schwacher Niere.'],
 ('Wozu nimmt man Brennnesselsaft seit alter Zeit?','zum Durchspülen der Harnwege',('gegen Knochenbrüche','Die heilt er nicht.'),('zum Einschlafen','Dafür ist er nicht bekannt.')), 'nessel_spitzen')

press('loewensaft','Löwenzahnsaft',{'loewenzahn':2},
 ['Löwenzahn wächst fast überall, und gerade darum unterschätzt man ihn. Im Frühling ist er am zartesten.',
  'Blätter und ein paar Wurzeln waschen, schneiden, stampfen und auspressen. Sammle auf sauberen Wiesen, nicht am Straßenrand. Der Saft ist bitter. Er wird frisch getrunken oder eingefroren.',
  'Die Bitterstoffe regen den Magen und den Gallenfluss an. Darum nahm man vor dem Essen einen Löffel, bei wenig Appetit und träger Verdauung, auch um mehr Wasser zu lassen. Wer Gallensteine hat, fragt vorher den Arzt. Bei verschlossenen Gallenwegen oder Darmverschluss ist er verboten, und wer Korbblütler nicht verträgt, lässt ihn weg.'],
 ['junger Löwenzahn mit Wurzel','Wasser'],
 S('hk6_loewensaft_stechen','Löwenzahn mit dem Messer stechen','Mit einem Messer die Pflanze samt einem Stück Wurzel stechen.','Junge Blätter, noch keine Blüte.','Nimm von jeder Wiese nur ein paar.'),
 S('hk6_loewensaft_waschen','Blätter und Wurzeln waschen','Die Erde gründlich abbürsten und alles waschen.','Die Wurzel ist sauber und hell.'),
 'Bitter im Mund, gut im Bauch.','Du hast Bitteres nicht gescheut.',['Blumen vom Straßenrand','Zucker','Salz'],
 [('Wo sammelst du?',('auf einer sauberen Wiese','hk6_loewensaft_stechen'),('an der Straße','Dort liegt Schmutz auf den Blättern.','hk_q_loewenzahnstrasse')),
  ('Wann nimmst du den Saft?',('vor dem Essen','hk6_loewensaft_fertig'),('vor dem Schlafen ins Auge','Saft gehört nie ins Auge.','hk_q_arzt')),
  ('Du hast Gallensteine. Was tust du?',('erst den Arzt fragen','hk_q_arzt'),('doppelt so viel trinken','Die Galle zieht sich zusammen, das kann wehtun.','hk6_loewensaft_fertig'))],
 ['Die Bitterstoffe regen Magen und Galle an.','Bei Gallensteinen erst zum Arzt.','Sauber sammeln, frisch trinken.'],
 ('Was macht der bittere Geschmack?','er regt die Verdauung an',('er macht müde','Nein.'),('er stillt Durst','Dafür ist Wasser da.')), 'loewenzahn_rosette')

press('wegsaft','Spitzwegerich-Presssaft',{'spitzwegerich':3},
 ['Spitzwegerich kennt jedes Kind vom Wegrand. Seine Blätter sind lang und schmal und haben fünf kräftige Adern, die alle von unten nach oben laufen.',
  'Die Blätter von einer sauberen Wiese pflücken, waschen, schneiden, stampfen und auspressen. Der Saft wird schnell braun und verdirbt, darum frisch verbrauchen oder sofort einfrieren. Sirup kochen wir in einer späteren Stufe.',
  'Die Pflanze wird aus langer Erfahrung bei Reizhusten und gereiztem Hals genommen. Erwachsene und Kinder ab zwölf nehmen dreimal am Tag etwa zwei Teelöffel vor dem Essen, Kinder von vier bis elf zweimal einen. Für Kinder unter vier ist er nichts. Hält der Husten länger als eine Woche, kommt Fieber oder Luftnot dazu, gehst du zum Arzt.'],
 ['junge Spitzwegerichblätter','Wasser'],
 S('hk6_wegsaft_pflueken','schmale Blätter pflücken','Nur Blätter mit den parallelen Adern, sauber und ohne braune Flecken.','Beim Zerreißen ziehen sich die Adern wie Fäden.','Kennst du die Pflanze nicht sicher, lass sie stehen.'),
 S('hk6_wegsaft_waschen','Blätter waschen','Kurz waschen und gut abtropfen lassen.','Kein Staub mehr an den Blättern.'),
 'Der Wegerich wächst, wo man ihn braucht: am Weg.','Ein Husten weniger zu fürchten.',['breite fremde Blätter','Zucker','Salz'],
 [('Woran erkennst du Spitzwegerich?',('lange schmale Blätter mit parallelen Adern','spitzwegerich'),('runde Blätter mit Netz-Adern','Das ist eine andere Pflanze.','breitwegerich')),
  ('Der Saft wird braun und riecht komisch. Was jetzt?',('wegschütten und neu pressen','hk6_wegsaft_pressen'),('trotzdem trinken','Frischsaft verdirbt schnell.','hk_q_arzt')),
  ('Für wen ist er nicht gedacht?',('für Kinder unter vier Jahren','hk_q_kind'),('für Großeltern','Die dürfen.','hk6_wegsaft_fertig'))],
 ['Parallele Adern: das ist der Wegerich.','Frisch verbrauchen oder einfrieren.','Nicht für Kinder unter vier, bei langem Husten zum Arzt.'],
 ('Wogegen nahm man Spitzwegerichsaft?','gegen Reizhusten und gereizten Hals',('gegen Zahnlücken','Nein.'),('gegen Sonnenbrand im Mund','Nein.')), 'spitzwegerich')

A(k='birke', n='Birkensaft', bilder=['hk6_birke_baum','hk6_birke_bohren','hk6_birke_fertig'], wald={},
 t=['Ende Februar bis Anfang April, bevor die Blätter austreiben, steigt das Wasser in der Birke. Man nennt ihn auch Birkenwasser: klar, leicht süßlich, erfrischend. Daraus machte man die Frühjahrstrünke.',
  'Zapfen darfst du nur eine eigene Birke oder eine mit Erlaubnis des Besitzers, nie im Park oder Schutzgebiet. Das Loch ist eine Wunde. Darum nur ein kräftiger Baum mit mindestens zwanzig Zentimetern Stamm, ein kleines Loch, wenig nehmen, verschließen und den Baum danach zwei Jahre in Ruhe lassen. Wer das nicht will, kauft den Saft fertig.',
  'Er enthält etwas Zucker und Mineralstoffe wie Kalium. Dass er entgiftet oder heilt, ist nicht belegt. Wer gegen Birkenpollen allergisch ist oder eine kranke Niere hat, trinkt ihn nicht. Frisch hält er im Kühlschrank höchstens drei Tage, eingefroren einige Monate.'],
 dauer='Anbohren etwa 15 Minuten, dann ein paar Stunden tropfen lassen', warum='Der Saft steigt langsam. Wer ungeduldig ein zweites Loch bohrt, schadet dem Baum.',
 oma='Der Baum gibt dir von seinem Frühling. Nimm wenig und sag Danke.', lob='Du hast genommen und den Baum versorgt.',
 z=['eine eigene kräftige Birke','saubere Flasche','Baumwachs'], geraete='Handbohrer 8 mm, kleines Röhrchen, Flasche, Baumwachs', falsch=['fremder Baum ohne Erlaubnis','junge dünne Birke','Axt'],
 schritte=[
  S('hk6_birke_baum','kräftige Birke aussuchen','Eine gesunde Birke mit dickem Stamm wählen, an einem milden Tag vor dem Blattaustrieb.','Die Knospen sind noch geschlossen.','Ein dünner Baum verträgt das nicht.'),
  S('hk6_birke_bohren','mit dem Handbohrer anbohren','Etwa einen halben Meter über dem Boden leicht schräg nach oben bohren, rund fünf Zentimeter tief.','Bald tropft klares Wasser.','Ein Loch, nicht mehr.'),
  S('hk6_birke_tropfen','Röhrchen und Flasche am Stamm','Ein sauberes Röhrchen einsetzen und die Flasche darunter befestigen. Nach ein paar Stunden abnehmen.','Der Saft ist klar wie Wasser.','Nimm nur, was du in drei Tagen trinkst.'),
  S('hk6_birke_wachs','Loch mit Baumwachs schließen','Röhrchen heraus und das Loch mit Baumwachs verschließen.','Nichts läuft mehr heraus.','Kein Moos, kein Nagel.'),
  S('hk6_birke_fertig','Flasche mit Etikett','Durch ein sauberes Tuch in die Flasche füllen, Name und Datum darauf, in den Kühlschrank.','Klar und kühl.')],
 griff=('Anzapfen','Schonend anzapfen',[('hk6_birke_bohren','Ein kleines Loch, schräg nach oben.'),('hk6_birke_wachs','Danach verschließen.')]),
 fragen=[('Welche Birke nimmst du?',('die eigene, kräftige','hk6_birke_baum'),('die junge im Stadtpark','Fremd und zu dünn.','b_birke')),
  ('Was tust du, wenn du genug hast?',('das Loch mit Baumwachs schließen','hk6_birke_wachs'),('einfach weiterlaufen lassen','Der Baum verliert dann viel Saft.','hk6_birke_tropfen')),
  ('Wer soll Birkensaft nicht trinken?',('wer gegen Birkenpollen allergisch ist','birke_kaetzchen'),('wer Durst hat','Durst ist kein Hindernis.','hk6_birke_fertig'))],
 merk=['Nur eigene Birke oder mit Erlaubnis.','Ein Loch, wenig nehmen, verschließen, zwei Jahre Ruhe.','Frisch höchstens drei Tage im Kühlschrank.'],
 merkfrage=('Wann fließt der Birkensaft?','im Vorfrühling, bevor die Blätter kommen',('im Hochsommer','Dann steigt kaum Saft.'),('mitten im Winter bei Frost','Dann steht alles still.')))

A(k='krautsaft', n='Sauerkrautsaft', bilder=['hk6_krautsaft_hobeln','hk6_krautsaft_stampfen','hk6_krautsaft_fertig'], wald={},
 t=['Sauerkraut war der Vorrat gegen den Winter. Und was im Topf an Saft stand, hat keiner weggeschüttet.',
  'Weißkohl fein hobeln, mit etwa fünfzehn Gramm Salz je Kilo kräftig stampfen, bis Saft austritt, fest in einen Steinguttopf drücken und beschweren. Alles muss unter dem Saft liegen. Eine gute Woche warm, dann kühl. Nach vier bis sechs Wochen ist es sauer. Dann gießt oder presst du den Saft ab. Nicht erhitzen, sonst sterben die Milchsäurebakterien.',
  'Die Milchsäure macht haltbar, der Saft bringt Vitamin C mit. Er bringt den Darm in Schwung, man trank morgens ein kleines Glas bei Verstopfung. Fang klein an, zu viel gibt Durchfall. Er ist salzig: bei hohem Blutdruck nur wenig.'],
 dauer='Vier bis sechs Wochen, die Arbeit selbst etwa eine Stunde', warum='Die Milchsäurebakterien brauchen Wochen, bis das Kraut sauer und haltbar ist.',
 oma='Ein Gläschen am Morgen, und der Bauch meldet sich.', lob='Lebendiger Saft aus dem eigenen Topf.',
 z=['Weißkohl','Salz'], geraete='Krauthobel, Krautstampfer, Steinguttopf, Gewichtssteine, saubere Flasche', falsch=['Essig','Zucker','kochendes Wasser'],
 schritte=[
  S('hk6_krautsaft_hobeln','Kohl fein hobeln','Die äußeren Blätter entfernen und den Kohl fein hobeln.','Feine, lange Streifen.','Hände weg von der Klinge, das letzte Stück bleibt übrig.','Krauthobel schneiden tief.'),
  S('hk6_krautsaft_stampfen','Kraut mit Salz stampfen','Salz darüber und stampfen, bis der Saft steht.','Das Kraut glänzt und quietscht.','Ohne Saft kein Kraut.'),
  S('hk6_krautsaft_topf','Kraut unter Saft beschweren','In den Topf drücken, ein Blatt und Steine darauf, bis alles bedeckt ist. Deckel locker darauf.','Es blubbert nach ein paar Tagen.','Was oben herausschaut, schimmelt.'),
  S('hk6_krautsaft_fertig','Flasche mit Etikett','Nach einigen Wochen den Saft in eine Flasche gießen, Etikett darauf, kühl stellen und bald trinken.','Er riecht frisch sauer und ist trüb.','Trüb ist richtig.')],
 griff=('Stampfen','Kraut einstampfen',[('hk6_krautsaft_stampfen','Stampfen, bis der Saft steht.'),('hk6_krautsaft_topf','Alles unter den Saft drücken.')]),
 fragen=[('Was muss im Topf sein?',('alles unter dem Saft','hk6_krautsaft_topf'),('obenauf ganz trocken','Dann schimmelt es.','hk6_krautsaft_hobeln')),
  ('Erhitzt du den Saft?',('nein, roh lassen','hk6_krautsaft_fertig'),('ja, aufkochen','Dann sind die Bakterien tot.','hk6_dampf_herd')),
  ('Wie viel zum Anfang?',('ein kleines Glas','hk6_krautsaft_fertig'),('eine ganze Kanne','Davon bekommst du Durchfall.','sauerkraut_topf'))],
 merk=['Salz und Stampfen holen den Saft, alles bleibt darunter.','Nicht erhitzen, klein anfangen.','Er ist salzig: bei hohem Blutdruck nur wenig.'],
 merkfrage=('Was macht das Kraut sauer und haltbar?','Milchsäurebakterien',('Essig aus der Flasche','Den braucht es nicht.'),('die Sonne','Im Dunkeln geht es besser.')))

press('kartoffel','Kartoffelsaft',{},
 ['Kartoffelsaft ist ein altes Hausmittel für den sauren Magen. Man presste ihn frisch, morgens vor dem Essen.',
  'Nimm nur feste, frische Kartoffeln ohne grüne Stellen und ohne Keime. Dick schälen, Augen ausschneiden, reiben oder stampfen und durch das Tuch drücken. Grünes, Keime und Schale enthalten Solanin, einen giftigen Stoff. Schmeckt der Saft bitter oder kratzt er, spuck ihn aus und schütte ihn weg. Kleinen Kindern gibt man ihn nicht.',
  'Ein kleines Glas davon trank man bei Sodbrennen. Das ist Erfahrung, sicher bewiesen ist es nicht. Er wird sofort getrunken, denn er wird rasch braun. Kommt das Brennen öfter oder über Wochen, gehst du zum Arzt.'],
 ['frische Kartoffeln ohne grüne Stellen','Wasser'],
 S('hk6_kartoffel_schaelen','Kartoffel dick schälen','Dick schälen und alle Augen ausschneiden. Grüne oder keimende Knollen kommen weg.','Die Kartoffel ist überall hell.','Vom Grünen nichts hineinnehmen.'),
 S('hk6_kartoffel_reiben','Kartoffel reiben','Auf der Reibe fein reiben.','Ein nasser, feiner Brei.','Pass auf die Finger auf.'),
 'Die Knolle kann mehr als nur satt machen, wenn man sauber arbeitet.','Sauber geschält ist halb gewonnen.',['grüne Kartoffeln','Keime','Schalen'],
 [('Die Kartoffel hat grüne Stellen. Was tust du?',('nicht für Saft nehmen','hk6_kartoffel_schaelen'),('mitreiben','Darin steckt Solanin.','kartoffel_ernte')),
  ('Der Saft schmeckt bitter. Was jetzt?',('wegschütten','hk6_kartoffel_weg'),('trotzdem trinken','Bitter ist das Warnzeichen.','hk6_kartoffel_fertig')),
  ('Wann trinkst du ihn?',('gleich nach dem Pressen','hk6_kartoffel_fertig'),('nächste Woche','Er wird braun und verdirbt.','hk_q_sonne'))],
 ['Nur frische Kartoffeln ohne Grün und Keime, dick geschält.','Bitter heißt wegschütten.','Kleinen Kindern nicht geben, bei dauerndem Sodbrennen zum Arzt.'],
 ('Welcher giftige Stoff sitzt in grünen Stellen und Keimen?','Solanin',('Vitamin C','Das ist kein Gift.'),('Stärke','Die ist harmlos.')), 'kartoffel_ernte')
