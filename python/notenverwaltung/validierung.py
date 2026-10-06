"""Datenvalidierung: Eingaben so lange abfragen, bis sie gültig sind."""


def eingabe_text(prompt: str) -> str:
    """Fragt so lange nach, bis ein nicht-leerer Text eingegeben wurde."""
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("  Fehler: Die Eingabe darf nicht leer sein.")


def eingabe_zahl(prompt: str, minimum: float, maximum: float) -> float:
    """Fragt so lange nach, bis eine Zahl im Bereich [minimum, maximum] vorliegt."""
    while True:
        text = input(prompt).strip().replace(",", ".")  # 2,5 -> 2.5
        try:
            wert = float(text)#aus dem Text eine Zahl zu machen.
        except ValueError:#Wenn innerhalb des try-Blocks ein ValueError passiert, dann führe diesen Code aus.
            print("  Fehler: Bitte eine Zahl eingeben.")
            continue

        if minimum <= wert <= maximum:
            return wert
        print(f"  Fehler: Der Wert muss zwischen {minimum} und {maximum} liegen.")


def eingabe_menue(anzahl_punkte: int) -> int:
    """Menüauswahl: ganze Zahl zwischen 1 und anzahl_punkte."""
    return int(eingabe_zahl("Auswahl: ", 1, anzahl_punkte))