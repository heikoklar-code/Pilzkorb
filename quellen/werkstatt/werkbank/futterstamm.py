# Heiko, 26.12.: Der gezeichnete Stamm unter dem Futterhaus ist nicht echt. Stattdessen Foto-Stamm
# (img/motive/futterstamm.webp, aus moos_stamm und v_stumpf). Der Bienenstand verdeckte das Futterhaus
# und rückt nach rechts in den Hof. Im Hauptordner: python3 quellen/werkstatt/werkbank/futterstamm.py
s=open('index.html',encoding='utf-8').read()
a=s.index('<path d="M${x+w/2-4} ${y+w-8} h8'); b=s.index("`+b:b}).join('')",a)
s=s[:a]+'<image href="img/motive/futterstamm.webp" x="${x+w/2-24}" y="${y+w-10}" width="48" height="48"/>'+s[b:]
alt='x="196" y="200" width="74" height="74"/>`+schild(\'imker\',233,280,'
assert s.count(alt)==1,'Bienenstand-Stelle passt nicht'
s=s.replace(alt,'x="592" y="218" width="74" height="74"/>`+schild(\'imker\',629,298,')
open('index.html','w',encoding='utf-8').write(s)
