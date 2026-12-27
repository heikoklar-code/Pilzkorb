# -*- coding: utf-8 -*-
"""Heilkunde: Pilze und Bäume. Quellen: ../werkstatt/heilkunde/LIESMICH_Zusatz_B.md"""
def r(k, n, bilder, wald, dazu, schritte, falsch, oma, text):
    return {'k': k, 'n': n, 'img': bilder[-1], 'bilder': bilder, 'w': wald, 'z': dazu, 's': schritte, 'f': falsch, 'o': oma, 't': text}

STUFE = [
 r('birkenporling', 'Birkenporlingsud', ['birkenporling', 'hk_bporling_koecheln', 'hk_bporling_sud'], {},
   ['getrocknete Stücke vom Birkenporling', 'Wasser', 'ein Topf mit Deckel'],
   ['Nur junge, feste Pilze von der Birke nehmen', 'Abbürsten, in kleine Stücke schneiden und trocknen', 'Mit kaltem Wasser aufsetzen und eine halbe Stunde leise köcheln', 'Zugedeckt noch eine Viertelstunde ziehen lassen', 'Abseihen und warm trinken'],
   ['alte, weiche oder modrige Pilze', 'Pilze von einem anderen Baum', 'nur heißes Wasser darübergießen'],
   'Bitter ist er. Verzieh ruhig das Gesicht, das haben alle getan.',
   ['An der weißen Birke sitzt er wie ein kleines Kissen, oben hellbraun, unten weiß. Das ist der Birkenporling. Vor mehr als fünftausend Jahren trug der Mann aus dem Eis, den wir Ötzi nennen, zwei Stücke davon bei sich. Wozu, weiß keiner genau, viele Forscher denken an ein Heilmittel. In der Volksheilkunde kochte man ihn für Magen und Darm aus, und Streifen davon legte man als Verband auf kleine Wunden.',
    'Nimm nur junge, feste Pilze, die unten noch weiß sind. Alte, weiche oder löchrige bleiben am Baum, ein paar Insekten wohnen darin. Er wird abgebürstet, klein geschnitten und luftig getrocknet. Für den Sud kommen zwei bis drei Gramm, das sind ein paar kleine Würfel, auf gut eine große Tasse kaltes Wasser. Dann darf er eine halbe Stunde leise kochen.',
    'Untersucht ist der Pilz bisher nur im Labor und an Tieren, beim Menschen noch nicht. Trink ihn höchstens ein bis zwei Tassen am Tag und nach zwei bis drei Wochen mach Pause. Schwangere, Stillende und Kinder lassen ihn weg. Wer Mittel nimmt, die das Blut verdünnen oder die Abwehr dämpfen, fragt vorher den Arzt. Magenschmerzen, die bleiben, gehören ebenfalls zum Arzt.']),

 r('judasohr', 'Judasohr-Gurgelmilch', ['judas', 'hk_judas_koecheln', 'hk_judas_gurgeln'], {},
   ['frische oder getrocknete Judasohren', 'Milch', 'ein kleiner Topf'],
   ['Judasohren sicher erkennen und putzen', 'Getrocknete vorher in Wasser quellen lassen', 'Klein schneiden und in Milch geben', 'Mindestens fünfzehn Minuten leise köcheln und dabei rühren', 'Abseihen, lauwarm gurgeln und ausspucken'],
   ['rohe Judasohren', 'kochend heiße Milch gurgeln', 'etwas in die Augen geben'],
   'Ein Ohr für den Hals. Der Wald hat schon Witz.',
   ['Am alten Holunder wachsen kleine braune Ohren, weich wie Gummi. Die Leute nannten sie Holunderschwamm oder Judasohr. In alten englischen und deutschen Büchern steht, dass man sie in Wasser, Essig oder Milch ausgezogen und bei Halsweh genommen hat. In China nutzt man die Ohren seit mehr als tausend Jahren, als Speise und als Heilmittel.',
    'Nicht jeder war begeistert. Hildegard von Bingen schrieb vor fast neunhundert Jahren, der Holunderschwamm tauge weder zum Essen noch als Arznei. So verschieden kann man denken. Wir nehmen die alte Gurgelmilch: eine Handvoll frische oder ein paar getrocknete, eingeweichte Ohren auf eine Tasse Milch, gut klein geschnitten, und dann mindestens eine Viertelstunde leise kochen.',
    'Nur gurgeln, nichts davon in die Augen, auch wenn man das früher getan hat. Kleine Kinder, die noch nicht sicher gurgeln können, lassen das aus. Wer keine Milch verträgt, nimmt Wasser. Beim Essen größerer Mengen gilt: Wer Blutverdünner nimmt, spricht vorher mit dem Arzt. Halsweh mit Fieber, Schluckbeschwerden oder Beschwerden länger als drei Tage zeigst du dem Arzt.']),

 r('laerchenharz', 'Lärchenharzsalbe', ['b_laerche', 'hk_laerche_harz', 'hk_laerche_abfuellen'], {},
   ['Lärchenharz, das der Baum selbst abgegeben hat', 'Pflanzenöl', 'Bienenwachs', 'ein alter Topf'],
   ['Heruntergetropftes Harz auflesen', 'Mit Öl im Wasserbad schmelzen', 'Noch warm durch ein Tuch gießen', 'Bienenwachs dazugeben und die Tropfprobe machen', 'In saubere Tiegel füllen'],
   ['den Baum anbohren oder anritzen', 'auf offener Flamme kochen', 'auf große Hautflächen schmieren'],
   'Das duftet wie ein Sommertag im Bergwald.',
   ['Wenn die Lärche verletzt wird, schickt sie ihr Harz und klebt die Wunde zu. Die Bergbauern haben sich das abgeschaut. Sie strichen Lärchenharz auf Furunkel, Splitterstellen und wunde Haut, und die Schäfer sogar auf die entzündeten Klauen ihrer Schafe. Früher bohrte man dafür dicke alte Lärchen an. Das lassen wir sein und nehmen nur, was von selbst herausgetropft ist.',
    'Ein Teil Harz und zwei bis drei Teile Pflanzenöl schmelzen langsam im Wasserbad. Das ist ein kleiner Topf, der in einem größeren mit etwas Wasser steht. So wird nichts zu heiß. Dann seihst du alles durch ein Tuch, gibst geraspeltes Bienenwachs dazu und lässt einen Tropfen auf einem kalten Teller fest werden. Ist er zu weich, kommt noch Wachs dazu.',
    'Harz ist kräftig, und manche Haut mag es gar nicht. Darum probierst du erst einen Tupfer innen am Arm und wartest einen Tag. Wer gegen Harz, Kolophonium oder Perubalsam allergisch ist, lässt es ganz. Nur auf kleine Stellen, nicht bei kleinen Kindern. Tiefe, heiße oder eitrige Stellen mit Fieber sieht sich der Arzt an.']),

 r('schwarzerle', 'Erlenrinden-Gurgelsud', ['b_schwarzerle', 'hk_eichenrinde_kochen', 'hk_odermennig_gurgeln'], {},
   ['getrocknete Rinde von Erlenzweigen', 'Wasser', 'ein Topf mit Deckel'],
   ['Rinde nur von abgeschnittenen Zweigen schälen', 'Klein schneiden und im Schatten trocknen', 'Einen Teelöffel Rinde in eine Tasse kaltes Wasser geben', 'Aufkochen und zehn Minuten leise köcheln', 'Abseihen, lauwarm gurgeln und ausspucken'],
   ['Rinde vom stehenden Stamm schälen', 'den Sud trinken', 'den Zweig im Frühling aus der Hecke schneiden'],
   'Er zieht den Mund zusammen. Daran merkst du die Gerbstoffe.',
   ['Am Bach steht die Schwarzerle mit den Füßen im Wasser. Hildegard von Bingen hielt nichts von ihr. Die Kräuterbücher ein paar Jahrhunderte später sahen das anders: Sie ließen mit der Rinde bei Geschwüren im Mund und Rachen und bei wundem Zahnfleisch spülen und legten die Blätter auf Schwellungen. Auch heute nennt man den Sud aus der Rinde zum Gurgeln bei Halsentzündung und Zahnfleischbluten.',
    'In der Rinde stecken viele Gerbstoffe, die machen die Schleimhaut fest und zusammengezogen. Schäle sie nur von Zweigen, die ohnehin abgeschnitten werden, am besten zwei oder drei Jahre alt. Draußen darf man Gehölze nur von Oktober bis Februar schneiden. Die Rinde trocknet im Schatten und kommt dann in einen Stoffbeutel. Frag immer zuerst, wem der Baum gehört.',
    'Der Sud wird nur gegurgelt und wieder ausgespuckt. Wirkt ein Halsweh nach drei Tagen nicht besser, kommt Fieber dazu oder tut das Schlucken stark weh, gehst du zum Arzt. Die Erle blüht sehr früh, und wer gegen ihren Blütenstaub oder gegen Birkenpollen allergisch ist, probiert vorsichtig.']),

 r('faulbaum', 'Faulbaumrinden-Tee', ['faulbaum', 'hk_faulbaum_lagern', 'hk_faulbaum_tee'], {},
   ['mindestens ein Jahr gelagerte Faulbaumrinde', 'kochendes Wasser', 'ein Teesieb'],
   ['Rinde nur von abgeschnittenen Zweigen schälen', 'Trocknen und mit dem Erntejahr beschriften', 'Mindestens ein ganzes Jahr liegen lassen', 'Eine kleine Menge mit kochendem Wasser übergießen', 'Ziehen lassen, abseihen und abends trinken'],
   ['frische Rinde', 'Beeren oder Blätter vom Strauch', 'jeden Abend eine Tasse'],
   'Der braucht ein Jahr Ruhe. Vorher ist er ein Grobian.',
   ['Der Faulbaum ist ein unscheinbarer Strauch am feuchten Waldrand, und er ist giftig: Beeren, Blätter und frische Rinde bringen Erbrechen und schlimmen Durchfall. Trotzdem haben ihn die Menschen über Jahrhunderte geschätzt. Liegt die trockene Rinde ein Jahr lang, verwandeln sich ihre scharfen Stoffe. Dann ist sie ein Mittel gegen Verstopfung, das auch die europäische Arzneibehörde anerkennt.',
    'Du schälst nur Zweige, die ohnehin geschnitten werden, im Winterhalbjahr. Die Rinde trocknet, kommt in einen Stoffbeutel und bekommt einen Zettel mit der Jahreszahl. Erst im Jahr darauf darfst du an den Beutel. Vom Selbstgesammelten weiß niemand, wie stark es ist. Darum fängst du mit einem Viertel Teelöffel auf eine Tasse an. Die Rinde aus der Apotheke ist genau eingestellt und die sicherere Wahl.',
    'Er wirkt erst nach Stunden, darum trinkt man ihn abends, und meistens reicht ein einziges Mal. Nie länger als eine Woche. Kinder unter zwölf, Schwangere und Stillende trinken ihn nicht. Auch nicht bei Bauchweh, dessen Ursache du nicht kennst, bei Darmkrankheiten oder wenn du Herzmittel, Wassertabletten oder Kortison nimmst. Bleibt die Verstopfung, fragst du den Arzt.']),
]

LERNEN = {
 'birkenporling': {
  'merk': ['Den Birkenporling findest du nur an Birken.', 'Für den Sud nimmt man junge, feste Pilze mit weißer Unterseite und kocht sie eine halbe Stunde.', 'Beim Menschen ist er noch nicht untersucht, darum in Maßen.'],
  'fragen': [['Welche Pilze nimmst du?', 'junge, feste mit weißer Unterseite', 'alte, weiche', 'egal welche'],
             ['Wie bereitest du den Sud?', 'eine halbe Stunde leise köcheln', 'nur kurz heißes Wasser darüber gießen', 'roh essen'],
             ['Wer lässt ihn weg?', 'Schwangere und Kinder', 'alle Erwachsenen', 'gar niemand, er ist für alle gut']]},
 'judasohr': {
  'merk': ['Judasohren wachsen vor allem am Holunder.', 'Sie werden immer mindestens eine Viertelstunde gekocht.', 'Die Gurgelmilch wird ausgespuckt, und nichts kommt in die Augen.'],
  'fragen': [['Wo findest du Judasohren am häufigsten?', 'am Holunder', 'an der Fichte', 'auf der Wiese'],
             ['Wie lange köcheln sie mindestens?', 'fünfzehn Minuten', 'nur eine ganz kurze Minute', 'gar nicht'],
             ['Was machst du mit der Gurgelmilch?', 'gurgeln und ausspucken', 'in die Augen träufeln', 'ungekocht trinken']]},
 'laerchenharz': {
  'merk': ['Gesammelt wird nur Harz, das der Baum selbst abgegeben hat.', 'Harz schmilzt nur im Wasserbad.', 'Vor dem ersten Mal gibt es die Probe am Arm.'],
  'fragen': [['Woher nimmst du das Harz?', 'was schon herausgetropft ist', 'aus einem tief gebohrten Loch im Stamm', 'vom angeritzten Stamm'],
             ['Wie schmilzt du es?', 'im Wasserbad', 'auf offener Flamme', 'im Backofen bei voller Hitze'],
             ['Was tust du vor dem ersten Gebrauch?', 'einen Tupfer am Arm probieren', 'gleich alles eincremen', 'kosten']]},
 'schwarzerle': {
  'merk': ['Erlenrinde steckt voller Gerbstoffe.', 'Der Sud wird zehn Minuten gekocht und nur gegurgelt.', 'Rinde nimmt man nie vom stehenden Stamm.'],
  'fragen': [['Wofür nahm man den Sud aus Erlenrinde?', 'zum Gurgeln bei wundem Hals und Zahnfleisch', 'als süßes Getränk', 'zum Einschlafen'],
             ['Woher kommt die Rinde?', 'von ohnehin abgeschnittenen Zweigen', 'rundherum vom Stamm', 'von irgendeinem Baum im Garten nebenan'],
             ['Was machst du mit dem Sud?', 'ausspucken', 'trinken', 'in die Augen geben']]},
 'faulbaum': {
  'merk': ['Frische Faulbaumrinde ist giftig.', 'Erst nach mindestens einem Jahr darf man sie verwenden.', 'Ein Abführmittel nimmt man selten und nie länger als eine Woche.'],
  'fragen': [['Wie lange liegt die Rinde?', 'mindestens ein Jahr', 'eine Nacht', 'gar nicht'],
             ['Was darfst du nie verwenden?', 'die Beeren', 'ein Teesieb', 'kochendes Wasser'],
             ['Wer trinkt den Tee nicht?', 'Kinder unter zwölf und Schwangere', 'gesunde Erwachsene mit Verstopfung', 'niemand']]},
}
