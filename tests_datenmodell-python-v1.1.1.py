# ----- Uebung  2 -----

aufgabennummer = 0


def aufgabe(text=''):
    global aufgabennummer
    aufgabennummer += 1
    print("\n----- Aufgabe", aufgabennummer, text, "-----")


# ----- Aufgabe 1 -----
aufgabe()

i = 28
f = 28.0
print("i=", i, "; f=", f, sep='')
print("id von i:", id(i))
print("id von f:", id(f))
print("Typ von i:", type(i))
print("Typ von f:", type(f))
# Dynamische Typisierung

# ----- Aufgabe 2 -----
aufgabe()

i = 28.0
print("id von i:", id(i))
print("Typ von i:", type(i))
# ID hat sich geaendert
# Typ hat sich geaendert => dynamische Typisierung


# ----- Aufgabe 3 -----
aufgabe()

s = "Hallo"
s2 = s
print("s  = ", s, " (ID: ", id(s), ")", sep='')
print("s2 = ", s2, " (ID: ", id(s2), ")", sep='')
s += " Welt!"
print("s  = ", s, " (ID: ", id(s), ")", sep='')
print("s2 = ", s2, " (ID: ", id(s2), ")", sep='')
# ID und Inhalt von s hat sich geaendert; s2 bleibt davon unberuehrt
# => Datentyp ist immutable (Wert der Instanz ist nicht veraenderbar)

#  ----- Aufgabe 4 -----
aufgabe()

m = ['a', 'b', 'd', 'e', 'f']
print("m = ", m, " (ID: ", id(m), ")", sep='')
m[0] = 'A'
print("m = ", m, " (ID: ", id(m), ")", sep='')
# Wert von m hat sich geaendert, waehrend die ID gleich geblieben ist
# => Datentyp ist mutable (Wert der Instanz ist veraenderbar)


# ----- Aufgabe 5 -----
aufgabe()

m2 = m
print("m2 = ", m2, " (ID: ", id(m2), ")", sep='')
m += ['g']
print("m = ", m, " (ID: ", id(m), ")", sep='')
print("m2 = ", m2, " (ID: ", id(m2), ")", sep='')
# der Inhalt von m UND m2 hat sich geaendert; die ID ist unveraendert
# Seiteneffekt!


# ----- Aufgabe 6 -----
aufgabe()

t = (1, 2, [31, 32], 4)
t2 = t
print("t  = ", t,  " (ID: ", id(t),  ")", sep='')
print("t2 = ", t2, " (ID: ", id(t2), ")", sep='')

try:
    t[0] = 'X'
except TypeError:
    print("t[0] = 'X' <-- geht nicht")
    
# Aenderung eines direkten Wertes innerhalb des Tupels nicht moeglich.
# (immutable Datentyp; Wert der Instanz nicht aenderbar)

t[2][0] = 'X'
# Anderung eines Wertes innerhalb einer Liste im Tupel moeglich.
# (mutable Datentyp: Wert der Instanz aenderbar)
print("t  = ", t,  " (ID: ", id(t),  ")", sep='')
print("t2 = ", t2, " (ID: ", id(t2), ")", sep='')
# Die IDs bleiben bei der Aenderung gleich (die ID des Elementes
# aendert sich hingegen; Test ueber Ausgabe von id(t[2][0]) vor und nach
# der Aenderung moeglich

# ----- Aufgabe 7 -----
aufgabe()

t += 5,
print("t  = ", t,  " (ID: ", id(t),  ")", sep='')
print("t2 = ", t2, " (ID: ", id(t2), ")", sep='')
# t hat sich geaendert, waehrend t2 unveraendert ist: kein Seiteneffekt!
# ID von t hat sich geaendert; ID von t2 ist unveraendert
# (Versuch das Tuple zu erweitern fuehrt zur Erzeugung eines neuen Tupels
# mit kopiertem Inhalt und angehaengter Erweiterung)

# ----- Augabe 8 -----
aufgabe()

del t

try:
    print(t)
except NameError:
    print("print(t) <-- geht nicht")

# t ist nicht mehr vorhanden; Zugriff erzeugt Fehler
print(t2)
del t2
# Das Objekt (die Instanz), auf das t2 referenziert hat, wird freigegeben.
# Der Garbage Collector kann den Speicherplatz nun wieder freigeben.


# ----- Aufgabe 9 -----

x = 5
y = '5'
try:
    z = x + y
except TypeError as e:
    print("Fehler: {0}".format(str(e)))
    
# Es wird ein Fehler erzeugt (Operation wird nicht unterstuetzt).
# Python nimmt keine automatische Typumwandlung vor: starkte Typisierung!
