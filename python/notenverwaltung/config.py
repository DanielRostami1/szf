""" zentrale Einstellung und gemeinsame Typdefinitionen"""
NOTE_MIN = 1.0
NOTE_MAX = 5.0

#Struktur: { "Anna": [("Mathe", 1.7), ("Deutsch", 2.0)],...}
Noten = dict[str, list[tuple[str, float]]]