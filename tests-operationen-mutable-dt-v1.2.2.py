# Besprch. UeB 4
# 

# ----------------------------------------------------------------------------
# ---- 
# ---------------------------------------------------------------------------- 

import copy  # fuer Aufgabe 21 (deepcopy), s. u.


# ---- Hilfsfunktion fuer Aufgabenueberschrift
# ---- (nicht Teil der Uebung; dient lediglich der Uebersicht)
def aufgabe(text=''):
    global aufgaben_nr
    aufgaben_nr += 1
    print('\n'+5*'='+' Aufgabe '+str(aufgaben_nr), end='')
    if text:
        print(' ('+str(text)+')', end='')
    print(' '+5*'=')
    

aufgaben_nr = 0
# ---- Aufgabe 1 -----
# Erstellen Sie zwei Listen mit der Bezeichnung 'gerade' bzw. 'ungerade',
# in der alle geraden bzw. ungeraden Zahlen im Intervall [1;20] enthalten sind.
aufgabe()

gerade = list(range(2, 21, 2))
ungerade = list(range(1, 21, 2))

print("gerade  ", gerade)
print("ungerade", ungerade)


# ---- Aufgabe 2 -----
# Erstellen Sie eine neue Liste 'alle', die alle Elemente von 'gerade' und
# 'ungerade' enthaelt und sortieren Sie die Liste nach aufsteigenden Werten.
aufgabe()
#!!!
alle = gerade + ungerade
print("alle:", alle)
alle.sort()
print("alle sortiert:", alle)

# alternativ mit Funktion sorted()
alle = sorted(gerade + ungerade)
print("alle sortiert (alternativ):", alle)


# ---- Aufgabe 3 -----
# Weisen Sie den Variablen a, b, c die ersten drei Werte von gerade zu
# (a erhaelt Wert von gerade[0] etc.). (Tuple Unpacking)
aufgabe()

a, b, c = gerade[:3]

print("a:", a, ", b:", b, ", c:", c)


# ---- Aufgabe 4 -----
# Erstellen Sie eine Liste 'gerade_mal_zehn', deren Elemente jeweils den
# 10-fachen Wert der Elemente von 'gerade' haben (z[0] = 10 *g[0]).
aufgabe()

gerade_mal_zehn = [x*10 for x in gerade]

print("gerade * 10:", gerade_mal_zehn)


# ---- Aufgabe 5 -----
# Ersetzten Sie jedes zweite Element von 'gerade' durch jede zweite Zahl von
# 'gerade_mal_zehn' (jeweils angefangen bei Position 2 bzw. Index 1).
aufgabe()

#!!!
gerade[1::2] = gerade_mal_zehn[1::2]

print("gerade nach Ersetzung", gerade)

# ---- Aufabe 6 -----
# Sortieren Sie die Liste gerade_mal_zehn in absteigender Reihenfolge.
aufgabe()

gerade_mal_zehn.sort(reverse=True)

# alternativ
# gerade_mal_zehn.sort()
# gerade_mal_zehn.reverse()

print(gerade_mal_zehn)


# ---- Augabe 7 -----
# Erstellen Sie eine neue Liste zahlen mit den ganzen Zahlen im Intervall
# [-4;3]. Sortieren Sie die Liste anschliessend aufsteigend nach dem Betrag
# der Elemente (Ergebnis: [0,-1,1,-2,2,-3,3,-4]).
# (Python bietet die Funktion abs() zur Berechnung des Betrags einer Zahl.)
aufgabe()

zahlen = list(range(-4, 4))
print("zahlen:", zahlen)

zahlen.sort(key=abs)

print("zahlen nach Betrag sortiert", zahlen)

# ---- Aufgabe 8 -----
# Erstellen Sie eine Liste einkaufsliste mit den Elementen
# "Aepfel", "Birnen", "Orangen", "Bananen"
aufgabe()

einkaufsliste = ["Aepfel", "Birnen", "Orangen", "Bananen"]

print("Initialiserung:", einkaufsliste)

# ---- Aufabe 9 -----
# Fuegen Sie an die erste Position (Index 0) sowie zwischen den bereits
# bestehenden Elementen jeweils ein neues Element mit dem Wert
# "Schokolade" ein (am Anfang sowie zwischen jedem der urspruenglichen
# Elemente von einkaufsliste soll "Schokolade" erscheinen).
aufgabe()

for i in range(len(einkaufsliste)):
    einkaufsliste.insert(i*2, "Schokolade")
    # einkaufsliste[i*2:i*2] = "Schokolade",    # alternativ (Komma beachten!)

print("Schokolade eingefuegt:", einkaufsliste)
"""
# Alternative (vom Ende der Liste her anfangen)
for i in range(len(einkaufsliste)-1, -1, -1):
  einkaufsliste.insert(i, "Schokolade")
"""
# Alternative (Erstellung einer neuen Liste)
"""
liste_neu = []
for element in einkaufsliste:
    liste_neu += ["Schokolade", element]

einkaufsliste = liste_neu

# Alternative mit Liste Comprehension
einkaufsliste = [kombi for ware in einkaufsliste for kombi in ('Schokolade', ware)]

"""

# ---- Aufgabe 10 -----
# Ersetzten Sie das erste Element von einkaufsliste durch den Wert "Erdnuesse". 
aufgabe()

einkaufsliste[0] = "Erdnuesse"

print("Erdnuesse am Anfang:", einkaufsliste)


# ---- Aufgabe 11 -----
# Loeschen Sie, angefangen bei Position 1 (Index 0), das jeweils
# zweite Element von einkaufsliste.
aufgabe()

del einkaufsliste[::2]

print("jedes 2. geloescht:", einkaufsliste)


# ---- Aufgabe 12 -----
# Erstellen Sie eine neue Liste einkaufsliste2 als Kopie von einkaufsliste.
aufgabe()
#!!!
einkaufsliste2 = einkaufsliste[:]
#einkaufsliste2 = einkaufsliste.copy()  # Alternative

print("einkaufsliste2:", einkaufsliste2)


# ---- Aufgabe 13 -----
# Drehen Sie die Reihenfolge der Elemente von einkaufsliste um.
aufgabe()

einkaufsliste.reverse()

print("reverse:", einkaufsliste)


# ---- Aufgabe 14 -----
# Geben Sie die Eintraege der einkaufsliste der Reihe nach aus (angefangen von
# Pos. 1 bis zum letzten Element) und entfernen Sie dabei das jeweils
# ausgegebene Element aus der Liste.
kopie = einkaufsliste.copy()
aufgabe()

while einkaufsliste:
    print(einkaufsliste.pop(0), "entfernt; Rest:", einkaufsliste)
#!!!
# effizientere Alternative
# (einmal die Reihenfolge umdrehen; dann von hinten die Elemente entnehmen)
einkaufsliste = kopie

einkaufsliste.reverse()
while einkaufsliste:
    print(einkaufsliste.pop(), "entfernt; Rest:", einkaufsliste)


# ---- Aufgabe 15 -----
# Haengen Sie den Wert "Studentenfutter" an die Liste einkaufsliste2 an.
aufgabe()
#!!!
einkaufsliste2.append("Studentenfutter")
einkaufsliste2 += "Studentenfutter",
einkaufsliste2 += ["Studentenfutter"]

print("einkaufsliste2:", einkaufsliste2)

# ---- Aufgabe 16 -----
# Entfernen Sie das erste in einkaufsliste auftretende "Birnen" aus der Liste.
aufgabe()

einkaufsliste2.remove("Birnen")

# sichere Variante (falls 'birnen' nicht in einkaufliste enthalten ist)
try:
    einkaufsliste2.remove("Birnen")
except ValueError:
    pass

# Alternative
if "Birnen" in einkaufsliste2:
    einkaufsliste2.remove("Birnen")


print(einkaufsliste2)
# ---- Aufgabe 17 -----
# Gegeben seien die folgenden Namen:
# Hr. Erwin Lindemann, Hr. Walter Hoppestedt, Fr. Lieselotte Hoppenstedt,
# Hr. Heinrich Loose, Mrs. Gwyneth Molesworth
# Erstellen Sie drei Liste: eine liste 'vornamen' mit den Vornamen, eine Liste
# 'nachnamen' mit den Nachnamen und eine Liste 'anrede' mit den Anreden.

aufgabe()

anreden = ["Hr.", "Hr.", "Fr.", "Hr.", "Mrs."]
vornamen = ["Erwin", "Walter", "Lieselotte", "Heinrich", "Gwyneth"]
nachnamen = ["Lindemann", "Hoppenstedt", "Hoppenstedt", "Loose", "Molesworth"]

print("Initialiserung:", anreden, vornamen, nachnamen, sep='\n')

# ---- Aufabe 18 -----
# Erstellen Sie auf der Grundlage der Liste anreden eine neue Liste
# anreden_neu, in der, abhaengig vom Inhalt von anreden entweder 'Herr'
# oder 'Frau' steht (aus 'Fr.' und 'Mrs' wird 'Frau').
# Ergebnis: anreden_neu = ["Herr", "Herr", "Frau", "Herr", "Frau"]
aufgabe()
 #!!!
anreden_neu = ['Herr' if ar == 'Hr.' else 'Frau' for ar in anreden]

print("anreden_neu:", anreden_neu)

# ---- Aufgabe 19 -----
# Auf der Grundlage der Listen anreden_neu, vornamen, nachnamen, soll
# automatisch eine neue Liste personen der folgenden Form erstellt werden:
# [(<anrede1>, <vorname1>, <nachname1>), (<anrede2>, <vorname2>, nachname2>), ...]
# [('Herr', 'Erwin', 'Lindemann'), (...), ...]
# Bei der Erstellung der Liste kann die Funktion zip nuetzlich sein.
# Die Funktionsweise wird in der Dokumentation von Python (sowie im
# Skript) erklaert.
aufgabe()

personen = list(zip(anreden_neu, vornamen, nachnamen))

print(personen)

# ---- Aufgabe 20 -----
# Geben Sie die Eintraege in personen in der folgenden Form auf dem
# Bildschirm aus: <nr> : <vorname> <nachname>
# Bsp.:
# 1 : Herr Erwin Lindemann
# 2 : Herr Walter Hoppenstedt
# 3 : ...
# Hinweis: Zur Nummerierung kann die Funktion enumerate nuetzlich sein.
# Die Funktionsweise wird in der Dokumentation von Python (sowie im
# Skript) erklaert.
aufgabe()

#!!!

# Alternative
for nr, person in enumerate(personen, 1):
    an, vn, nn = person
    print(nr, ":", an, vn, nn)

# Alternative
print()
for nr, (ar, vn, nn) in enumerate(personen, 1):
    print(nr, ":", ar, vn, nn)

# Alternative 2
print()
for nr, person in enumerate(personen, 1):
    print(nr, ":", *person)


# ---- Aufgabe 21 -----
# Gegeben sei folgende Liste: liste  = [0,1,[20,21,22],[30,31,32],(40,41,42)]
# sowie eine Kopie der Liste, die erzeugt wurde ueber kopie  = liste.copy()
# Welche Listen-Inhalte bzw. Resultate erwarten Sie beim Aufruf der folgenden
# Anweisungen?
aufgabe()

liste = [0, 1, [20, 21, 22], [30, 31, 32], (40, 41, 42)]
kopie = liste.copy()  # Alternative: kopie = liste[:]

print("liste:", liste)
print("kopie:", kopie)


# ---- Inhalte von liste und kopie nach den folgenden Operationen
def ausfuehren(anweisung):
    """Hilfsfunktion zur Anzeige und Ausfuehrung einer anweisung."""
    print("Anweisung:", anweisung)
    try:
        exec(anweisung)   
    except TypeError as fehler:
        print("--> Fehler:", fehler)
        return
    print("--> Resultat")
    print("--> liste:", liste)
    print("--> kopie:", kopie) 

ausfuehren("liste[0] = 'null'")
ausfuehren("kopie[1] = 'EINS'")
ausfuehren("kopie[2] = 'ZWEI'")
ausfuehren("kopie[3][0] = 'DREI-NULL'")
ausfuehren("kopie[4][0] = 'VIER-NULL'")


# ---- Loesung: Nutzung einer tiefen Kopie
aufgaben_nr -= 1
aufgabe('Alternative mit deepcopy()')

# import copy (s.o.)
liste = [0, 1, [20, 21], [30, 31], (40, 41)]
kopie = copy.deepcopy(liste)

ausfuehren("liste[0] = 'null'")
ausfuehren("kopie[1] = 'EINS'")
ausfuehren("kopie[2] = 'ZWEI'")
ausfuehren("kopie[3][0] = 'DREI-NULL'")
ausfuehren("kopie[4][0] = 'VIER-NULL'")

# ----------------------------------------------------------------------------
# ---------------------------------------------------------------------------- 
