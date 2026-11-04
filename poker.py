#!/usr/bin/env python3
"""Pokerspielsimulator: zieht 5 Karten, erkennt die Kombination
und zaehlt bei 100000 Spielen, wie oft welche Kombination vorkommt."""

import random

FARBEN = ["Herz", "Karo", "Pik", "Kreuz"]
SYMBOLE = ["2", "3", "4", "5", "6", "7", "8", "9", "10",
           "Bube", "Dame", "Koenig", "Ass"]

# Karte = Zahl von 0 bis 51
# Farbe = karte // 13, Symbol = karte % 13


def farbe(karte: int) -> int:
    return karte // 13


def symbol(karte: int) -> int:
    return karte % 13


def karte_als_text(karte: int) -> str:
    return FARBEN[farbe(karte)] + " " + SYMBOLE[symbol(karte)]


def ziehe_karten(anzahl: int = 5) -> list:
    """Wie bei der Lottoziehung: gezogene Karte wird ans Ende
    getauscht, damit sie nicht nochmal gezogen werden kann."""
    deck = list(range(52))
    hand = []
    for i in range(anzahl):
        letzte = 51 - i
        index = random.randint(0, letzte)
        hand.append(deck[index])
        deck[index], deck[letzte] = deck[letzte], deck[index]
    return hand


def anzahl_gleiche(hand: list) -> list:
    """Liefert z.B. [3, 2] bei Full House oder [2, 1, 1, 1] bei Paar."""
    symbole = [symbol(k) for k in hand]
    zaehler = {s: symbole.count(s) for s in set(symbole)}
    return sorted(zaehler.values(), reverse=True)


def ist_paar(hand: list) -> bool:
    return anzahl_gleiche(hand) == [2, 1, 1, 1]


def ist_zwei_paare(hand: list) -> bool:
    return anzahl_gleiche(hand) == [2, 2, 1]


def ist_drilling(hand: list) -> bool:
    return anzahl_gleiche(hand) == [3, 1, 1]


def ist_full_house(hand: list) -> bool:
    return anzahl_gleiche(hand) == [3, 2]


def ist_poker(hand: list) -> bool:
    return anzahl_gleiche(hand) == [4, 1]


def ist_flush(hand: list) -> bool:
    return len({farbe(k) for k in hand}) == 1


def ist_strasse(hand: list) -> bool:
    symbole = sorted([symbol(k) for k in hand])
    if len(set(symbole)) != 5:
        return False
    if symbole == [0, 1, 2, 3, 12]:    # Ass-2-3-4-5
        return True
    return symbole[4] - symbole[0] == 4


def ist_royal_flush(hand: list) -> bool:
    symbole = sorted([symbol(k) for k in hand])
    return ist_flush(hand) and symbole == [8, 9, 10, 11, 12]


def kombination(hand: list) -> str:
    """Prueft von der besten zur schlechtesten Kombination."""
    if ist_royal_flush(hand):
        return "Royal Flush"
    elif ist_strasse(hand) and ist_flush(hand):
        return "Straight Flush"
    elif ist_poker(hand):
        return "Poker"
    elif ist_full_house(hand):
        return "Full House"
    elif ist_flush(hand):
        return "Flush"
    elif ist_strasse(hand):
        return "Strasse"
    elif ist_drilling(hand):
        return "Drilling"
    elif ist_zwei_paare(hand):
        return "Zwei Paare"
    elif ist_paar(hand):
        return "Paar"
    else:
        return "Hoechste Karte"


# richtige Anteile in Prozent (Quelle: Wikipedia "Poker probability")
RICHTIG = {
    "Royal Flush": 0.000154,
    "Straight Flush": 0.00139,
    "Poker": 0.0240,
    "Full House": 0.1441,
    "Flush": 0.1965,
    "Strasse": 0.3925,
    "Drilling": 2.1128,
    "Zwei Paare": 4.7539,
    "Paar": 42.2569,
    "Hoechste Karte": 50.1177,
}


def simuliere(spiele: int) -> dict:
    statistik = {name: 0 for name in RICHTIG}
    for i in range(spiele):
        statistik[kombination(ziehe_karten())] += 1
    return statistik


def main():
    hand = ziehe_karten()
    print("Beispielhand:", [karte_als_text(k) for k in hand])
    print("Kombination:", kombination(hand))
    print()

    spiele = 100000
    statistik = simuliere(spiele)
    print(f"{'Kombination':<16}{'Anzahl':>8}{'Simuliert %':>14}"
          f"{'Richtig %':>12}")
    for name, anzahl in statistik.items():
        prozent = anzahl / spiele * 100
        print(f"{name:<16}{anzahl:>8}{prozent:>14.4f}"
              f"{RICHTIG[name]:>12.4f}")


if __name__ == "__main__":
    main()
