#!/usr/bin/env python3
"""Pokerspielsimulator: zieht zufaellige Haende und zaehlt die Kombinationen."""

import random
from collections import Counter


def erstelle_deck(farben: list[str], anzahl_werte: int) -> list[tuple[int, str]]:
    """Eine Karte ist ein Tupel (wert, farbe). Werte: 0 = "2" ... 12 = "Ass"."""
    return [(wert, farbe) for farbe in farben for wert in range(anzahl_werte)]


def ziehe_hand(deck: list[tuple[int, str]], anzahl: int) -> list[tuple[int, str]]:
    """Zieht ohne Zuruecklegen, also keine Karte doppelt. Das Deck bleibt gleich."""
    return random.sample(deck, anzahl)


def haeufigkeiten(hand: list[tuple[int, str]]) -> list[int]:
    """Wie oft kommt jeder Wert vor? Beispiel Full House: [3, 2]."""
    return sorted(Counter(wert for wert, _ in hand).values(), reverse=True)


def ist_paar(hand: list[tuple[int, str]]) -> bool:
    return haeufigkeiten(hand) == [2, 1, 1, 1]


def ist_zwei_paare(hand: list[tuple[int, str]]) -> bool:
    return haeufigkeiten(hand) == [2, 2, 1]


def ist_drilling(hand: list[tuple[int, str]]) -> bool:
    return haeufigkeiten(hand) == [3, 1, 1]


def ist_full_house(hand: list[tuple[int, str]]) -> bool:
    return haeufigkeiten(hand) == [3, 2]


def ist_poker(hand: list[tuple[int, str]]) -> bool:
    return haeufigkeiten(hand)[0] == 4


def ist_flush(hand: list[tuple[int, str]]) -> bool:
    return len({farbe for _, farbe in hand}) == 1


def ist_strasse(hand: list[tuple[int, str]], ass: int) -> bool:
    """Aufeinanderfolgende Werte. Das Ass darf auch unten stehen (A-2-3-4-5)."""
    werte = sorted(wert for wert, _ in hand)
    if len(set(werte)) != len(hand):
        return False
    normal = werte[-1] - werte[0] == len(hand) - 1
    ass_unten = werte[-1] == ass and werte[:-1] == list(range(len(hand) - 1))
    return normal or ass_unten


def bewerte_hand(hand: list[tuple[int, str]], ass: int, namen: list[str]) -> str:
    """Liefert den Namen der hoechsten Kombination.

    `namen` kommt aus main() und ist von der schlechtesten (Index 0) bis zur
    besten Kombination (Index 9) sortiert.
    """
    strasse = ist_strasse(hand, ass)
    flush = ist_flush(hand)
    if strasse and flush:
        # Royal Flush: Strasse endet beim Ass, aber nicht A-2-3-4-5
        hoechste = max(wert for wert, _ in hand)
        kleinste = min(wert for wert, _ in hand)
        stufe = 9 if hoechste == ass and kleinste != 0 else 8
    elif ist_poker(hand):
        stufe = 7
    elif ist_full_house(hand):
        stufe = 6
    elif flush:
        stufe = 5
    elif strasse:
        stufe = 4
    elif ist_drilling(hand):
        stufe = 3
    elif ist_zwei_paare(hand):
        stufe = 2
    elif ist_paar(hand):
        stufe = 1
    else:
        stufe = 0
    return namen[stufe]


def simuliere(spiele: int, deck: list[tuple[int, str]], hand_groesse: int,
              ass: int, namen: list[str]) -> dict[str, int]:
    """Spielt `spiele` Haende und zaehlt, wie oft jede Kombination vorkommt."""
    zaehler = {name: 0 for name in namen}
    for _ in range(spiele):
        hand = ziehe_hand(deck, hand_groesse)
        zaehler[bewerte_hand(hand, ass, namen)] += 1
    return zaehler


def main() -> None:
    # Alle Fixwerte stehen nur in main()
    farben = ["Herz", "Karo", "Pik", "Kreuz"]
    anzahl_werte = 13
    ass = anzahl_werte - 1
    hand_groesse = 5
    toleranz = 0.5  # erlaubte Abweichung in Prozentpunkten
    namen = ["Hoechste Karte", "Paar", "Zwei Paare", "Drilling", "Strasse",
             "Flush", "Full House", "Poker", "Straight Flush", "Royal Flush"]
    # Richtige Anteile in Prozent (Anzahl der Haende / 2.598.960 * 100)
    richtig = [50.1177, 42.2569, 4.7539, 2.1128, 0.3925,
               0.1965, 0.1441, 0.0240, 0.0014, 0.0002]

    try:
        spiele = int(input("Wie viele Spiele? "))
        if spiele <= 0:
            raise ValueError("Die Anzahl muss groesser als 0 sein.")
    except ValueError as fehler:
        print(f"Ungueltige Eingabe: {fehler}")
        return

    deck = erstelle_deck(farben, anzahl_werte)
    zaehler = simuliere(spiele, deck, hand_groesse, ass, namen)

    print(f"\n{'Kombination':<16}{'Anzahl':>8}{'gemessen':>10}{'richtig':>10}")
    for name, soll in zip(namen, richtig):
        ist = zaehler[name] / spiele * 100
        # Ternaerer Operator mit Tupel: (Wert_wenn_False, Wert_wenn_True)[Bedingung]
        bewertung = ("passt", "weicht ab")[abs(ist - soll) > toleranz]
        print(f"{name:<16}{zaehler[name]:>8}{ist:>9.2f}%{soll:>9.2f}%  {bewertung}")


if __name__ == "__main__":
    main()
