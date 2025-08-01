'''
Created on 02.12.2023

@author: Maximilian Postler
'''
#!/usr/bin/env python3

ok = False

while not ok:
    jahr = int(input("Bitte Geburtsjahr angeben: "))
    if jahr == 0:
        print ("Abbruch ... :-)")
        break
    if 1582 <= jahr <= 2015:
        ok=True
    else:
        print ("Eingabe muss im Intervall [1582, 2015]) liegen!")