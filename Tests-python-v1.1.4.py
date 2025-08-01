# ----------------------------------------------------------------------------
# ---- 
# ---- Uebung #3 
# ----------------------------------------------------------------------------


text_1 = "Hallo Welt!"
text_2 = "FOM"
tupel = 1, 2, 3, 4, 5, 6, 7, 8, 9, 10
liste_1 = list(tupel)
liste_2 = [6, 7, 8, 9, 10, 11, 12, 14, 14, 15]
zahl_1 = 6
zahl_2 = 12

aufgabennummer = 0


def aufgabe(t=''):
    global aufgabennummer
    aufgabennummer += 1
    print("\n----- Aufgabe", aufgabennummer, t, "-----")


# 1) Geben Sie aus, wie viele Elemente in text_1 und tupel enthalten sind.
aufgabe()

print("Elemente in text_1: ", len(text_1))
print("Elemente in folge_tupel: ", len(tupel))

# 2) Geben Sie jeweils das erste u. letzte Element von text_1, und tupel aus.
aufgabe()

print("das erste / letzte Element von")
print("- text_1: ", text_1[0], "/", text_1[-1])
print("- tupel: ", tupel[0], "/", tupel[-1])
# alternativ (zwei Elemente mit einem Zugriff)
print("- text_1: ", text_1[::len(text_1)-1])


# 3) Geben Sie die drei ersten und die drei letzten Elemente
# von text_1 und tupel aus.
aufgabe()

print("die ersten / letzten drei Element von")
print("- text_1: ", text_1[0:3], "/", text_1[-3:])
print("- tupel: ", tupel[:3], "/", tupel[-3:])

# 4) Geben Sie jedes zweite Element von liste_1 aus.
aufgabe()

print("jedes 2. Element von liste_1", liste_1[::2])
# bzw. (Startelement in Aufgabe nicht eindeutig definiert)
print("jedes 2. Element von liste_1", liste_1[1::2])


# 5) Geben Sie das groesste Element von text_1 u. das kleinste von liste_2 aus.
aufgabe()

print("groesstes Element in text_1: ", max(text_1))
print("kleinstes Element in liste_2: ", min(liste_2))

# 6) Fuegen Sie die Elemente aus liste_1 zweimal an die urspruenglich liste_1 an
# und geben Sie die liste ueber print(liste_1) aus.
aufgabe()

liste_1 *= 3
print(liste_1)

# 7) Generieren Sie eine neue Liste (gesamtliste) mit allen Elementen aus
# tupel, liste_1 und liste_2. Geben Sie die Gesamtliste sowie die Anzahl
# der Elemente der Gesamtliste aus.
# Tipp: erzeugen Sie zunaechst die Verbindung aus den beiden Listen liste_1 und
# liste_2 und fuegen Sie anschliessend die Elemente aus tupel hinzu
aufgabe()

gesamtliste = liste_1 + liste_2
gesamtliste += tupel

# Alternative
gesamtliste = liste_1 + liste_2 + list(tupel)

# weitere Alternative
gesamtliste = [*liste_1, *liste_2, *tupel]

print(gesamtliste)


# 8) Geben Sie an, ob zahl_1 in der Gesamtliste vorkommt oder nicht
aufgabe()

if zahl_1 in gesamtliste:
    print(zahl_1, "kommt in der Gesamtliste vor")
else:
    print(zahl_1, "kommt nicht in der Gesamtliste vor")

# Kurzfassung
print(zahl_1, "kommt vor" if zahl_1 in gesamtliste else "kommt nicht vor")


# 9) Geben Sie die Position des ersten Auftretens von zahl_1 in der
# Gesamtliste an.
# Die Position soll dabei der tatsaechlichen Position entsprechen (das erste
# Element der Liste hat die Position 1). Falls die zahl_1 nicht in der
# Gesamtliste vorkommt, soll eine entsprechende Meldung ausgegeben werden.
aufgabe()

# Loesung mit conditional expression
print(gesamtliste.index(zahl_1) + 1 if zahl_1 in gesamtliste
      else "Zahl tritt nicht auf")

# Alternative ueber if/else-Konstrukt
if zahl_1 in gesamtliste:
    print("erstes Auftreten von", zahl_1, "an Position",
          gesamtliste.index(zahl_1) + 1)
else:
    print("Die Zahl", zahl_1, "tritt nicht in der Gesamtliste auf.")


# 10) Geben Sie an, wie oft zahl_1 in der Gesamtliste vorkommt
aufgabe()

print("Die Zahl", zahl_1, "kommt", gesamtliste.count(zahl_1), " Mal vor")


# 11) Geben Sie den Index fuer jedes Element in Gesamtliste an, an der der Wert
# von zahl_1 steht.
aufgabe()


for index in range(len(gesamtliste)):
    if gesamtliste[index] == zahl_1:
        print(index)

# Alternative:
index = 0
for zahl in gesamtliste:
    if zahl == zahl_1:
        print("gefunden an Pos.", index)
    index += 1

# Alternative mit enumerate()
for index, zahl in enumerate(gesamtliste):
    if zahl == zahl_1:
        print("gefunden an Pos.", index)

# Alternative mit index-Methode, while und try/except (effizientere
# Bearbeitung; bei einer gesamtliste mit vielen Elementen zu bevorzugen)
print("---- Alternative mit while & Exception")

position_index = -1
try:
    while True:
        position_index = gesamtliste.index(zahl_1, position_index+1)
        print("gefunden an Pos.", position_index)
except ValueError:
    pass

print("---- Alternative mit for-Schleife")
anzahl = gesamtliste.count(zahl_1)
position_index = -1
for _ in range(anzahl):
    position_index = gesamtliste.index(zahl_1, position_index+1)
    print("gefunden an Pos.", position_index)


# 12) Erstellen Sie eine neue Variable (text) deren Inhalt sich aus dem ersten
# Wort von text_1, dem gesamten Inhalt von text_2 sowie einem abschliessenden
# „!“ zusammensetzt. Geben Sie die Variable ueber print(text) aus.
aufgabe()

text = text_1[:text_1.index(' ')+1] + text_2 + '!'
print(text)

# Alternative: besser mit Abfrage, ob ein Leerzeichen in text_1 enthalten ist
if ' ' in text_1:
    text = text_1[:text_1.index(' ')+1] + text_2 + '!'
else:
    text = text_1 + ' ' + text_2 + '!'
print(text)
