
from auswertung import statistik, uebersicht
from config import Noten
from notenverwaltung import note_hinzufuegen
from validierung import eingabe_menue

MENUE = [
    "Note hinzufügen",
    "Übersicht anzeigen",
    "Statistik anzeigen",
    "Beenden",
]


def main() -> None:
    daten: Noten = {}  # Die Daten leben nur, solange das Programm läuft

    while True:
        print("\n=== Notenverwaltung ===")
        for nr, text in enumerate(MENUE, start=1):
            print(f"{nr}) {text}")

        auswahl = eingabe_menue(len(MENUE))

        if auswahl == 1:
            note_hinzufuegen(daten)
        elif auswahl == 2:
            uebersicht(daten)
        elif auswahl == 3:
            statistik(daten)
        elif auswahl == 4:
            print("Auf Wiedersehen!")
            break


if __name__ == "__main__":
    main()