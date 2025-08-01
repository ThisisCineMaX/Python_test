# Uebungsblatt 4z -- Zusatzuebungen zum Umgang mit List Comprehensions
# v1.2 -- 2016-11

# 1. Erstellen Sie eine Liste zufallszahlen, die zehn Zufallszahlen im Bereich
# von 1 bis 1000 enthaelt.
# Bsp. (mit 10 Zahlen): [608, 500, 585, 914, 539, 298, 721, 29, 776, 437]

import random

zufallszahlen = [random.randint(1,1000) for _ in range(10)]
print(zufallszahlen)

# 2. Erzeugen Sie eine Liste teilbar7, die alle Zahlen aus zufallszahlen enthaelt,
# die durch Sieben teilbar sind.
# Bsp.: Teilbar durch sieben: [539, 721]

teilbar7 = [zahl for zahl in zufallszahlen if zahl % 7 == 0]

print("Teilbar durch sieben:", teilbar7)

# 3. Erzeugen Sie eine Liste, in der neben der durch Sieben teilbaren Zahl deren
# Position (Indexwert) vermerkt ist. Die Position und die Zahl sollen jeweils
# in einem Tupel-Paar gespeichert werden.
# Hinweis: Im Rahmen der Loesung koennen Sie die Funktion enumerate einsetzen.
# Bsp.: [(4, 539), (6, 721)]

teilbar7 = [(pos,zahl) for pos,zahl in enumerate(zufallszahlen) if zahl % 7 == 0]
print(teilbar7)

teilbar7 = [kombi for kombi in enumerate(zufallszahlen) if kombi[1] % 7 == 0]
print(teilbar7)

# 4. Erzeugen Sie eine Liste mit_ziffer_0, die alle Zahlen aus zufallszahlen
# enthaelt, die mindestens einmal die Ziffer 0 enthalten.
# Bsp.: Zahlen mit Ziffer Null: [608, 500]

mit_ziffer_0 = [zahl for zahl in zufallszahlen if '0' in str(zahl)]
print("Zahlen mit Ziffer Null:", mit_ziffer_0)

# 5. Geben Sie die Anzahl der Zahlen aus, die mindestens einmal die Ziffer 0
# enthalten.
# Bsp.: Anzahl Zahlen mit Ziffer Null: 2

print("Anzahl Zahlen mit Ziffer Null:", len(mit_ziffer_0))

# 6. Ermitteln Sie, wie oft die Ziffer Null insgesamt in den Zufallszahlen
# auftritt.
# Bsp.: Anzahl Nullen gesamt: 3

anzahl_nullen = sum([str(zahl).count('0') for zahl in zufallszahlen])

anzahl_nullen = str(zufallszahlen).count('0')
print("Anzahl Nullen gesamt:", anzahl_nullen)

# etwas schoenere Variante durch Verwendung eines Generator-Objektes:
# statt wie bei der Liste Comprehension [] zu verwenden, wird () verwendet
# Vorteil: es wird nicht erst eine komplette Liste erstellt, die anschliessend
# (nach der Summierung) wieder verworfen wird, sondern die Werte werden
# nacheinander erzeugt und einzeln der Funktion sum uebergeben
anzahl_nullen = sum((str(zahl).count('0') for zahl in zufallszahlen))
print("Anzahl Nullen gesamt:", anzahl_nullen)
