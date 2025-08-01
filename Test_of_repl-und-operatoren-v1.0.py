# ---------------------------------------------------------------------------- 
# ---- Skriptsprachenorientierte Programmiertechnik
# ---- Tests von Übungen
# ---------------------------------------------------------------------------- 

# ----------------------------------------------------------------------------
# ----- AUFGABE 4 / Sequenz
# ----------------------------------------------------------------------------
a = input("Ihre Eingabe: ")
laenge = len(a)
print("Anzahl Zeichen:", laenge)

# prinzipiell auch in einer Zeile moeglich:
print("Anzahl Zeichen:", len(input("Ihre Eingabe: ")))


# ---------------------------------------------------------------------------
# ---- AUFGABE 5 / if -----
# ---------------------------------------------------------------------------
if laenge < 3:
    print("es wurden weniger als drei Zeichen eingegeben")


# ---------------------------------------------------------------------------
# ---- AUFGABE 6 / if else -----
# ---------------------------------------------------------------------------
if laenge < 3:
    print("es wurden weniger als drei Zeichen eingegeben")
else:
    print("es wurden drei oder mehr Zeichen eingegeben")

# ---------------------------------------------------------------------------
# ---- AUFGABE 7 / if elif else -----
# ---------------------------------------------------------------------------
if laenge < 3:
    print("es wurden weniger als drei Zeichen eingegeben")
elif laenge <= 10:
    print("es wurden zwischen drei und zehn Zeichen eingegeben")
else:
    print("es mehr als zehn Zeichen eingegeben")


# ---------------------------------------------------------------------------
# ---- AUFGABE 8 / Conditional Expression -----
# ---------------------------------------------------------------------------
umfang = 'lang' if laenge > 10 else 'kurz'
print("umfang:", umfang)



# ---------------------------------------------------------------------------
# ---- AUFGABE 9 / while -----
# ---------------------------------------------------------------------------

while True:
    jahr = int(input("Bitte Geburtsjahr eingeben: "))
    if jahr in range(1582, 2015+1):  # oder: if not (1582 <= jahr <= 2015)
        break
    print("Eingabe muss in [1582;2015] liegen")
    
# ----- Alternative 1
while True:
    jahr = int(input("Bitte Geburtsjahr eingeben: "))
    if jahr not in range(1582, 2015+1):  # oder: if not (1582 <= jahr <= 2015)
        print("Eingabe muss in [1582;2015] liegen")
        continue
    break
    
    
# ---- Alternative 2

print("Bitte Geburtsjahr eingeben")
eingabe_notwendig = True
while eingabe_notwendig:
    jahr = int(input("Jahr: "))
    if 1582 <= jahr <= 2015:  # alternativ: if jahr in range(1582,2016)
        eingabe_notwendig = False
    else:
        print("Eingabe muss in [1582;2015] liegen")

# ---- Alternative 3

zeitraum = range(1582, 2015+1)
print("Bitte Geburtsjahr eingeben")
jahr = -1

while jahr not in zeitraum:
    jahr = int(input("Jahr: "))
    if jahr not in zeitraum:
        print("Eingabe muss in [1582;2015] liegen")

        
# ---------------------------------------------------------------------------
# ---- AUFGABE 10 / while break -----
# ---------------------------------------------------------------------------
eingabe_notwendig = True
print("Bitte Geburtsjahr eingeben")

while eingabe_notwendig:
    jahr = int(input("Jahr (oder 0 fuer Abbruch): "))
    if 0 == jahr:
        print("Programm durch Nutzer abgebrochen")
        break
    elif 1582 <= jahr <= 2015:
        eingabe_notwendig = False
    else:
        print("Eingabe muss in [1582;2015] liegen")


# ---------------------------------------------------------------------------
# ---- AUFGABE 11 / while break continue -----
# ---------------------------------------------------------------------------
eingabe_notwendig = True
print("Bitte Geburtsjahr eingeben")

while eingabe_notwendig:
    jahr = int(input("Jahr (0: Abbruch, 1: erneute Eingabe): "))
    if jahr == 0:
        print("Programm durch Nutzer abgebrochen")
        break
    elif jahr == 1:
        print("Erneute Eingabe gewuenscht")
        continue
    elif 1582 <= jahr <= 2015:
        eingabe_notwendig = False
    else:
        print("Eingabe muss in [1582;2015] liegen")


# ---------------------------------------------------------------------------
# ---- AUFGABE 12 / while break continue else -----
# ---------------------------------------------------------------------------
eingabe_notwendig = True
print("Bitte Geburtsjahr eingeben")

while eingabe_notwendig:
    jahr = int(input("Jahr (0: Abbruch, 1: erneute Eingabe): "))
    if jahr == 0:
        print("Programm durch Nutzer abgebrochen")
        break
    elif jahr == 1:
        print("Erneute Eingabe gewuenscht")
        continue
    elif 1582 <= jahr <= 2015:  # alternativ: elif jahr in range(1582,2016):
        eingabe_notwendig = False
    else:
        print("Eingabe muss in [1582;2015] liegen")
else:
    # Pruefung auf Schaltjahr (allgemeingueltige Bedingung wie angegeben)
    if jahr % 4 == 0 and jahr % 100 != 0 or jahr % 400 == 0:
        print("Das eingegebene Jahr (", jahr, ") war ein Schaltjahr", sep='')
    else:
        print("Das eingegebene Jahr (", jahr, ") war kein Schaltjahr", sep='')

    # --- Alternative ---
    ist_schaltjahr = jahr % 4 == 0 and jahr % 100 != 0 or jahr % 400 == 0

    # Ausgabe des Ergebnisses
    if ist_schaltjahr:
        print("Das eingegebene Jahr (", jahr, ") war ein Schaltjahr", sep='')
    else:
        print("Das eingegebene Jahr (", jahr, ") war kein Schaltjahr", sep='')


    # --- Ende Alternative ---
    

# ---------------------------------------------------------------------------
# ---- AUFGABE 13 / for -----
# ---------------------------------------------------------------------------
for zahl in range(1, 11):
    print(zahl)

for zahl in range(-10, 11):
    print(zahl)
    
for zahl in range(10, -1, -1):
    print(zahl)

for zahl in range(1, 22, 2):
    print(zahl)


# ---------------------------------------------------------------------------
# ---- AUFGABE 14 / for mit Liste
# ---------------------------------------------------------------------------
i = [2, 3, 5, 7, 11, 13]
for wert in i:
    print(wert, wert*wert)


# ---------------------------------------------------------------------------
# ---- AUFGABE 15 / for else
# ---------------------------------------------------------------------------
zahlenreihe = []
print("Bitte drei positive ganze Zahlen eingeben")
for eingaben in range(3):  # while len(eingabe) < 3:  # Alternative
#while len(zahlenreihe) < 3:
    print(eingaben+1, ". Zahl: ", sep='', end='')
    eingabe = int(input())
    if eingabe < 1:
        print("Fehler: nicht-positive Zahl eingegeben; Abbruch")
        break
    zahlenreihe.append(eingabe)
else:
    print(zahlenreihe)
    for zahl in zahlenreihe:
        print("Quadratwurzel von ", zahl, " ist ", zahl**(1/2), sep='')
#

# ---------------------------------------------------------------------------
# ---- AUFGABE 16 / for pass
# ---------------------------------------------------------------------------
for i in range(10):
    pass


# ---------------------------------------------------------------------------
# ---- AUFGABE 17 / Zusatzaufgabe / automatische Loesung Ratespiel
# ---------------------------------------------------------------------------
# Ratespiel: Version mit automatischem Raten der Zufallszahl
# ----- Import benoetigter Module
import random

# ----- Initialisierung -----
# Bereich, in dem die gesuchte Zahl liegen kann
bereich_min = 1    # Initialisierung
bereich_max = 100  # Initialisierung
# Zufallszahl
geheimzahl = random.randint(bereich_min, bereich_max)
# Eingabewert und Versuchszaehler
zahl = bereich_max + 1  # garantiert Eintritt in while-Schleife
versuche = 0

# ----------------------------------------------------------------------------

# falls gewuenscht kann der Nutzer auch selber eine zu erratende Zahl eingeben
# geheimzahl = 0
# while geheimzahl not in range(bereich_min, bereich_max+1):
#     geheimzahl = int(input("Geheimzahl [1;100]: "))

# print("Gesuchte Geheimzahl:", geheimzahl)

# ----- Schleifenkopf und Schleifenkoerper -----
while zahl != geheimzahl:

    versuche += 1
    
    print("Suchbereich: [", bereich_min, ";", bereich_max, "]", sep='')
    zahl = (bereich_min + bereich_max) >> 1  # bzw. // 2
    print(versuche, ". Versuch: ", zahl, sep='')

    if geheimzahl > zahl:
        print("Zahl zu klein.")
        bereich_min = zahl + 1
    elif geheimzahl < zahl:
        print("Zahl zu gross.")        
        bereich_max = zahl - 1


# ----- Zahl wurde geraten
print("Die Geheimzahl wurde beim ", versuche, ". Versuch gefunden.", sep='')

# ----------------------------------------------------------------------------
