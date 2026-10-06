"""Auswertungen und Ausgaben mit Listen, Dctionaries uns Sets,"""

from config import Noten
# noten: list[float] = noten soll eine Liste sein, deren Elemente float sind.
# -> float = Diese Funktion soll einen float zurückgeben
def durchschnitt(noten: list[float])-> float:

    return sum(noten) / len(noten)

def uebersicht(daten : Noten) -> None:#-> None =Die Funktion gibt keinen Wert zurück.
    if not daten:#Ist daten leer?
        print(" Noch keine Daten vorhanden.")
        return
    for name in sorted(daten):# alphabetisch sortiert
        eintraege = daten[name]
        noten = [note for _, note in eintraege]#List comprehension
        print(f"\n {name} (0{ durchschnitt(noten):.2f})")
        for fach, note in eintraege:
            print(f"- {fach:<12} {note:.1f}")

def statistik(daten:Noten)-> None:
    if not daten:
        print ("noch keine daten vorhanden.")
        return
    # alle noten soll eine listen sein und elemente von diese liste soll float haben
    alle_noten: list[float] = []
    faecher: set[str] = set()#set: jedes Fach nur einmal
    verteilung: dict[int, int] = {}

    for noten in daten.values():
        for fach, note in noten:
            alle_noten.append(note)
            faecher.add(fach)
            gerundet = round(note)
            verteilung[gerundet] = verteilung.get(gerundet, 0) + 1

    #Durchnitt pro schueler -> bester schueler (kleiner = besser)
    schnitte = {name: durchschnitt([n for _, n in e]) for name, e in daten.items()}
    bester = min(schnitte, key=schnitte.get)

    print(f"\nSchüler:             {len(daten)}")
    print(f"Anzahl Noten:          {len(alle_noten)}")
    print(f"Fächer:                {', '.join(sorted(faecher))}")
    print(f"Gesamtdurchschnitt:    {durchschnitt(alle_noten):.2f}")
    print(f"Beste Einzelnote:      {min(alle_noten)}")
    print(f"schlechteste Note:     {max(alle_noten)}")
    print(f"Bester Schüler:        {bester} (0{schnitte[bester]:.2f}")

    print("\nNotenverteilung:Ö")
    for note in sorted(verteilung):
        print(f"Note {note}: {'#' * verteilung[note] } ({verteilung[note]}")






