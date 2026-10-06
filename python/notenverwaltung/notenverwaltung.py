"""Eingabe neue Noten ( mit Validierung)."""

from config import NOTE_MAX, NOTE_MIN, Noten
from validierung import eingabe_text, eingabe_zahl

def note_hinzufuegen(daten: Noten) -> None:
    """.title() ist eine String-Methode in Python. Sie macht aus einem
     Text eine Form, bei der jedes Wort mit einem Großbuchstaben beginnt."""
    name = eingabe_text("Name des Schülers: ").title()
    fach = eingabe_text("Fach: ").title()
    note = eingabe_zahl(f"Note {NOTE_MIN} - {NOTE_MAX} ", NOTE_MIN, NOTE_MAX)

    #setdefault legt bei einem neuen Namen automatisch ein leere liste an
    daten.setdefault(name, []).append((fach, note))
    print(f" Note {note} in {fach} für {name }hinzugefügt.")



