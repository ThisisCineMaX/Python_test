# ---------------------------------------------------------------------------- 
# ---- Angewandte Programmierung
# ---- Test von Sachen
# ----
# ---------------------------------------------------------------------------- 

aufgabennummer = 0

def aufgabe(text=''):
    global aufgabennummer
    aufgabennummer += 1
    print("\n----- Aufgabe", aufgabennummer, text, "-----")

# ----------------------------------------------------------------------------
# ----- AUFGABE 1 / Sequenz
# ----------------------------------------------------------------------------
aufgabe()

a = input("Ihre Eingabe: ")
laenge = len(a)
print("Anzahl Zeichen:", laenge)

# prinzipiell auch in einer Zeile moeglich:
print("Anzahl Zeichen:", len(input("Ihre Eingabe: ")))


# ---------------------------------------------------------------------------
# ---- AUFGABE 2 / if -----
# ---------------------------------------------------------------------------
aufgabe()

if laenge < 3:
    print("es wurden weniger als drei Zeichen eingegeben")


# ---------------------------------------------------------------------------
# ---- AUFGABE 3 / if else -----
# ---------------------------------------------------------------------------
aufgabe()

if laenge < 3:
    print("es wurden weniger als drei Zeichen eingegeben")
else: 
    print("es wurden drei oder mehr Zeichen eingegeben")

# ---------------------------------------------------------------------------
# ---- AUFGABE 4 / if elif else -----
# ---------------------------------------------------------------------------
aufgabe()

if laenge < 3:
    print("es wurden weniger als drei Zeichen eingegeben")
elif laenge <= 10:
    print("es wurden zwischen drei und zehn Zeichen eingegeben")
else:
    print("es mehr als zehn Zeichen eingegeben")


# ---------------------------------------------------------------------------
# ---- AUFGABE 5 / Conditional Expression -----
# ---------------------------------------------------------------------------
aufgabe()

umfang = 'lang' if laenge > 10 else 'kurz'
print("umfang:", umfang)



# ---------------------------------------------------------------------------
# ---- AUFGABE 6 / while -----
# ---------------------------------------------------------------------------
aufgabe()

while True:
    jahr = int(input("Bitte Geburtsjahr eingeben: "))
    if jahr >= 1582 and jahr <= 2015:
        break
    print("Eingabe muss in [1582;2015] liegen")


# Alternative mit einfacherer Bedingungspruefung
while True:
    jahr = int(input("Bitte Geburtsjahr eingeben: "))
    if 1582 <= jahr <= 2015:
        break
    print("Eingabe muss in [1582;2015] liegen")
    
    
# ---------------------------------------------------------------------------
# ---- AUFGABE 7 / while break -----
# ---------------------------------------------------------------------------
aufgabe()


while True:
    jahr = int(input("Bitte Geburtsjahr eingeben: "))
    if jahr == 0:
        print("Abbruch durch Benutzer")
        break
    elif 1582 <= jahr <= 2015:
        break
    print("Eingabe muss in [1582;2015] liegen")


# ---------------------------------------------------------------------------
# ---- AUFGABE 8 / while break continue -----
# ---------------------------------------------------------------------------
aufgabe()

print("Bitte Geburtsjahr eingeben")

while True:
    jahr = int(input("Jahr (0: Abbruch, 1: erneute Eingabe): "))
    if jahr == 0:
        print("Programm durch Nutzer abgebrochen")
        break
    elif jahr == 1:
        print("Erneute Eingabe gewuenscht")
        continue
    elif 1582 <= jahr <= 2015:
        break
    print("Eingabe muss in [1582;2015] liegen")



    

# ---------------------------------------------------------------------------
# ---- AUFGABE 9 / for -----
# ---------------------------------------------------------------------------
aufgabe()

for zahl in range(1, 11):
    print(zahl)

for zahl in range(-10, 11):
    print(zahl)
    
for zahl in range(10, -1, -1):
    print(zahl)

for zahl in range(1, 22, 2):
    print(zahl)


# ---------------------------------------------------------------------------
# ---- AUFGABE 10 / for mit Liste
# ---------------------------------------------------------------------------
aufgabe()

i = [2, 3, 5, 7, 11, 13]
for wert in i:
    print(wert, wert*wert)


# ---------------------------------------------------------------------------
# ---- AUFGABE 11 / for else
# ---------------------------------------------------------------------------
aufgabe()

zahlenreihe = []
print("Bitte drei positive ganze Zahlen eingeben")
for eingaben in range(1,4):
    print(eingaben, ". Zahl: ", sep='', end='')
    eingabe = int(input())
    if eingabe < 1:
        print("Fehler: nicht-positive Zahl eingegeben; Abbruch")
        break
    zahlenreihe.append(eingabe)    
else:
    print(zahlenreihe)
    for zahl in zahlenreihe:
        print("Quadratwurzel von ", zahl, " ist ", zahl**(1/2), sep='')


# ---------------------------------------------------------------------------
# ---- AUFGABE 12 / for pass
# ---------------------------------------------------------------------------
aufgabe()

for i in range(10):
    pass

# ---------------------------------------------------------------------------
# ---- AUFGABE 13 / while break continue else -----
# ---------------------------------------------------------------------------
aufgabe()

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
    
    
# ---------------------------------------------------------------------------
# ---- AUFGABE 13 / Zusatzaufgabe / automatische Loesung Ratespiel
# ---------------------------------------------------------------------------
aufgabe()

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
