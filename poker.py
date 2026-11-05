#!/usr/bin/env python3
"""Einfacher Pokerspielsimulator"""

import random

FARBEN = ["Herz", "Karo", "Pik", "Kreuz"]
WERTE = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]  # 11=Bube ... 14=Ass

# Deck: Liste aus 52 Karten, jede Karte ist ein Tupel (Wert, Farbe)
DECK = [(wert, farbe) for farbe in FARBEN for wert in WERTE]


def ziehe_karten() -> list:
    return random.sample(DECK, 5)    # 5 verschiedene Karten


def gleiche_werte(hand: list) -> list:
    """Wie oft kommt jeder Wert vor? z.B. Full House -> [2, 3]"""
    werte = [karte[0] for karte in hand]
    return sorted([werte.count(w) for w in set(werte)])


def ist_flush(hand: list) -> bool:
    farben = {karte[1] for karte in hand}
    return len(farben) == 1


def ist_strasse(hand: list) -> bool:
    werte = sorted([karte[0] for karte in hand])
    if werte == [2, 3, 4, 5, 14]:    # Ass als 1
        return True
    return len(set(werte)) == 5 and werte[4] - werte[0] == 4


def kombination(hand: list) -> str:
    anzahl = gleiche_werte(hand)
    flush = ist_flush(hand)
    strasse = ist_strasse(hand)

    if flush and strasse and min(k[0] for k in hand) == 10:
        return "Royal Flush"
    elif flush and strasse:
        return "Straight Flush"
    elif anzahl == [1, 4]:
        return "Poker"
    elif anzahl == [2, 3]:
        return "Full House"
    elif flush:
        return "Flush"
    elif strasse:
        return "Strasse"
    elif anzahl == [1, 1, 3]:
        return "Drilling"
    elif anzahl == [1, 2, 2]:
        return "Zwei Paare"
    elif anzahl == [1, 1, 1, 2]:
        return "Paar"
    else:
        return "Hoechste Karte"


# richtige Werte in Prozent (Wikipedia "Poker probability")
RICHTIG = {"Royal Flush": 0.000154, "Straight Flush": 0.00139,
           "Poker": 0.0240, "Full House": 0.1441, "Flush": 0.1965,
           "Strasse": 0.3925, "Drilling": 2.1128, "Zwei Paare": 4.7539,
           "Paar": 42.2569, "Hoechste Karte": 50.1177}

SPIELE = 100000

hand = ziehe_karten()
print("Beispielhand:", hand, "->", kombination(hand))

zaehler = {name: 0 for name in RICHTIG}
for i in range(SPIELE):
    zaehler[kombination(ziehe_karten())] += 1

for name in zaehler:
    prozent = zaehler[name] / SPIELE * 100
    print(f"{name:15} {zaehler[name]:6}  {prozent:8.4f} %"
          f"   (richtig: {RICHTIG[name]} %)")
