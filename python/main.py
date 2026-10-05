# =========================================================
# Rezepte-Manager II
# Autor: (dein Name)
# Beschreibung: Ein einfacher Rezepte-Manager mit Menü,
#               Zutaten-Eingabe und Rezeptfilter.
# =========================================================

# ---------------------------------------------------------
# Datenstruktur: Alle Rezepte als verschachteltes Dictionary
# ---------------------------------------------------------
all_recipes = {
    "pizza": {
        "ingredients": ["mehl", "tomaten", "kaese"],
        "instructions": "Teig herstellen und Pizza backen."
    },
    "salat": {
        "ingredients": ["salat", "tomaten", "gurke"],
        "instructions": "Zutaten schneiden und mischen."
    },
    "pasta": {
        "ingredients": ["nudeln", "tomatensauce", "kaese"],
        "instructions": "Nudeln kochen und mit Sauce vermischen."
    }
}


# ---------------------------------------------------------
# Funktion 1: Menü anzeigen und Benutzerauswahl zurückgeben
# ---------------------------------------------------------
def show_menu():
    """
    Zeigt das Menü an und fragt den Benutzer nach seiner Auswahl.
    Gibt die Auswahl als kleinen String zurück (z. B. 'a', 'b', 'c').
    """
    # Menü-Text mit print() ausgeben
    print("\n========= REZEPTE-MANAGER =========")
    print("A) Alle Rezepte anzeigen")
    print("B) Rezepte nach vorhandenen Zutaten finden")
    print("C) Programm beenden")
    print("===================================")

    # Eingabe des Benutzers einlesen und in Kleinbuchstaben umwandeln
    user_choice = input("Bitte wähle eine Option (A/B/C): ").strip().lower()

    # Auswahl zurückgeben
    return user_choice


# ---------------------------------------------------------
# Funktion 2: Alle Rezepte schön formatiert anzeigen
# ---------------------------------------------------------
def show_all_recipes(recipes):
    """
    Zeigt alle Rezepte aus dem übergebenen Dictionary an.
    Parameter: recipes → Dictionary mit allen Rezepten
    Rückgabe: keine (nur print-Ausgaben)
    """
    # Äußere Schleife: jedes Rezept einzeln durchlaufen
    for recipe_name, recipe_data in recipes.items():
        # Rezeptname als Überschrift ausgeben
        print(f"\n--- {recipe_name.upper()} ---")

        # Zutaten-Überschrift
        print("Zutaten:")

        # Innere Schleife: jede Zutat des aktuellen Rezepts ausgeben
        for ingredient in recipe_data["ingredients"]:
            print(f"  - {ingredient}")

        # Zubereitung ausgeben
        print(f"Zubereitung: {recipe_data['instructions']}")


# ---------------------------------------------------------
# Funktion 3: Vorhandene Zutaten einlesen und bereinigen
# ---------------------------------------------------------
def get_available_ingredients():
    """
    Fragt den Benutzer nach seinen vorhandenen Zutaten.
    Zerlegt die Eingabe in eine Liste und bereinigt jeden Eintrag
    mit strip() (Leerzeichen weg) und lower() (klein schreiben).
    Rückgabe: Liste der bereinigten Zutaten.
    """
    # Eingabe des Benutzers einlesen
    user_input = input(
        "Bitte gib deine vorhandenen Zutaten ein (mit Komma getrennt): "
    )

    # Eingabe am Komma trennen → ergibt eine Liste von Strings
    raw_ingredients = user_input.split(",")

    # Leere Liste für die bereinigten Zutaten anlegen
    available_ingredients = []

    # Jede rohe Zutat einzeln bereinigen und an die Liste anhängen
    for ingredient in raw_ingredients:
        cleaned = ingredient.strip().lower()
        # Leere Einträge (z. B. durch "Mehl,,Salz") überspringen
        if cleaned != "":
            available_ingredients.append(cleaned)

    # Bereinigte Liste zurückgeben
    return available_ingredients


# ---------------------------------------------------------
# Funktion 4: Rezepte finden, für die alle Zutaten vorhanden sind
# ---------------------------------------------------------
def find_matching_recipes(recipes, available_ingredients):
    """
    Vergleicht die vorhandenen Zutaten mit den Zutaten jedes Rezepts.
    Ein Rezept passt, wenn ALLE Zutaten des Rezepts in den
    vorhandenen Zutaten enthalten sind.

    Parameter:
        recipes               → Dictionary mit allen Rezepten
        available_ingredients → Liste der vorhandenen Zutaten

    Rückgabe: Liste mit den Namen der passenden Rezepte.
    """
    # Leere Liste für passende Rezeptnamen anlegen
    matching_recipes = []

    # Jedes Rezept im Dictionary durchlaufen
    for recipe_name, recipe_data in recipes.items():
        # Annahme: Rezept passt, bis das Gegenteil bewiesen ist
        recipe_matches = True

        # Jede benötigte Zutat des Rezepts prüfen
        for ingredient in recipe_data["ingredients"]:
            # Wenn eine Zutat NICHT vorhanden ist → Rezept passt nicht
            if ingredient not in available_ingredients:
                recipe_matches = False
                break  # Wir können die Prüfung abbrechen

        # Wenn alle Zutaten vorhanden waren → Rezept merken
        if recipe_matches:
            matching_recipes.append(recipe_name)

    # Liste der passenden Rezepte zurückgeben
    return matching_recipes


# ---------------------------------------------------------
# Hauptprogramm: Ablaufsteuerung
# ---------------------------------------------------------
def main():
    """
    Startet den Rezepte-Manager und steuert den Ablauf.
    """
    print("Herzlich Willkommen beim besten Rezepte-Manager der Welt!")

    # Endlosschleife: Menü immer wieder anzeigen
    while True:
        # Menü anzeigen und Auswahl holen
        choice = show_menu()

        # --- Option A: Alle Rezepte anzeigen ---
        if choice == "a":
            show_all_recipes(all_recipes)

        # --- Option B: Passende Rezepte finden ---
        elif choice == "b":
            # Zutaten vom Benutzer einlesen
            available_ingredients = get_available_ingredients()

            # Passende Rezepte suchen
            matching_recipes = find_matching_recipes(
                all_recipes, available_ingredients
            )

            # Ergebnis ausgeben
            if matching_recipes:
                print("\n>>> Diese Rezepte kannst du kochen:")
                for recipe_name in matching_recipes:
                    print(f"  - {recipe_name}")
            else:
                print("\n>>> Leider passt kein Rezept zu deinen Zutaten.")

        # --- Option C: Programm beenden ---
        elif choice == "c":
            print("Programm beendet. Auf Wiedersehen!")
            break  # while-Schleife verlassen

        # --- Ungültige Eingabe ---
        else:
            print("Ungültige Eingabe. Bitte A, B oder C wählen.")


# ---------------------------------------------------------
# Programm starten (nur wenn direkt ausgeführt)
# ---------------------------------------------------------
if __name__ == "__main__":
    main()
