
#------Dictaionary bei recipes.py

all_recipes = {
    1: {
        "name": "pizza",
        "ingredients": ["mehl", "tomaten", "kaese"],
        "instructions": "Teig herstellen und Pizza backen."
    },
   2: {
        "name": "salat",
        "ingredients": ["salat", "tomaten", "gurke"],
        "instructions": "Zutaten schneiden und mischen."
    },
    3: {
        "name": "pasta",
        "ingredients":["nudeln", "tomatensauce", "kaese"],
        "instructions": "Nudeln kochen und mit Sauce vermischen."
    },

}




##################################################################
#   Mit A alle Rezepte anzeigen

def show_all_recipes():# Funktion: zeigt alle Rezepte an
    for  name,recipe in all_recipes.items():# geht durch jedes Rezept
        print(f"\nrecipe {name}: {recipe['name']}")

        print("Zutaten:")
        for ingredient in recipe['ingredients']:# geht durch jede Zutat
            print(ingredient)
        print(f"Zubereitung:{recipe['instructions']}")

###################################################################
############################################################################################
# get recipe and find recipe

# Rezepte anhand vorhandener Zutaten suchen
def get_and_find_recipe(ingredient_input):
    # Eingegebene Zutaten in Kleinbuchstaben umwandeln
    ingredient_input = ingredient_input.lower().strip()

    # Zutaten anhand der Kommas in eine Liste umwandeln
    available_ingredients = ingredient_input.split(",")

    # Leerzeichen bei jeder Zutat entfernen
    available_ingredients = [
        ingredient.strip() for ingredient in available_ingredients
    ]

    # Eine leere Liste für passende Rezepte erstellen
    found_recipes = []

    # Alle vorhandenen Rezepte durchlaufen
    for recipe_id, recipe in all_recipes.items():

        # Prüfen, ob alle Rezeptzutaten vorhanden sind
        if all(
            ingredient in available_ingredients
            for ingredient in recipe["ingredients"]
        ):
            # Passendes Rezept zur Ergebnisliste hinzufügen
            found_recipes.append({
                "id": recipe_id,
                "name": recipe["name"],
                "ingredients": recipe["ingredients"],
                "instructions": recipe["instructions"]
            })

    # Alle passenden Rezepte zurückgeben
    return found_recipes

################################################################################################
# add recipes
# Neues Rezept hinzufügen
def add_recipes(name, ingredients, instructions):
    # Rezeptnamen in Kleinbuchstaben umwandeln
    name = name.strip().lower()

    # Zutaten in Kleinbuchstaben umwandeln und als Liste vorbereiten
    list_ingredients = [ingredient.strip().lower() for ingredient in ingredients.split(",")]

    # Prüfen, ob Rezeptname und Zutaten gültig sind
    error = check_input(name, list_ingredients)
    # Prüfen, ob eine Fehlermeldung zurückgegeben wurde
    if error:
        return False, error
    # Zubereitung von überflüssigen Leerzeichen befreien
    instructions = instructions.strip()
    # Prüfen, ob die Zubereitung eingegeben wurde
    if not instructions:
        return False, "Die Zubereitung darf nicht leer sein."
    # Neue ID automatisch berechnen
    new_id = max(all_recipes.keys(), default=0) + 1
    # Neues Rezept im Dictionary speichern
    all_recipes[new_id] = {
        "name": name,
        "ingredients": list_ingredients,
        "instructions": instructions
    }
    # Erfolg und Meldung zurückgeben
    return True, "Rezept wurde erfolgreich hinzugefügt."

################################################################################################
# finde rezept name
def find_recipe_id(recipe_name):# Funktion: gibt die ID zu einem Rezeptnamen zurück
    #Alle rezepte durchlaufen
    for recipe_id ,recipe in all_recipes.items():
        if recipe['name'] == recipe_name:
            return recipe_id # ID zurückgeben
     # Wenn kein Rezept gefunden wurde
    return None# None = nichts gefunden
################################################################################################
# gefundene rezepte loschen

# Ein Rezept anhand seines Namens löschen
def remove_recipe(recipe_name):
    # Rezeptnamen vereinheitlichen
    recipe_name = recipe_name.strip().lower()
    # Die ID des Rezepts suchen
    recipe_id = find_recipe_id(recipe_name)
    # Prüfen, ob das Rezept existiert
    if recipe_id is None:
        return "Rezept wurde nicht gefunden."
    # Rezept aus dem Dictionary entfernen
    del all_recipes[recipe_id]
    # Erfolgsmeldung zurückgeben
    return "Rezept wurde erfolgreich gelöscht."

###################################################################################################
# validierung Rezeptname pruefen

# Rezeptname und Zutaten validieren
def check_input(name, add_ingredient):
    # Prüfen, ob der Rezeptname leer ist
    if not name:
        return "Der Rezeptname darf nicht leer sein!"

    # Prüfen, ob der Rezeptname zu lang ist
    if len(name) > 200:
        return "Rezeptname darf maximal 200 Zeichen haben!"

    # Prüfen, ob der Name nur Buchstaben enthält
    if not name.isalpha():
        return "Der Rezeptname darf nur Buchstaben enthalten!"

    # Jede Zutat einzeln prüfen
    for ingredient in add_ingredient:
        # Leerzeichen am Anfang und Ende entfernen
        ingredient = ingredient.strip()

        # Prüfen, ob die Zutat leer ist
        if not ingredient:
            return "Eine Zutat darf nicht leer sein."

        # Prüfen, ob die Zutat zu lang ist
        if len(ingredient) > 100:
            return "Eine Zutat darf maximal 100 Zeichen haben!"

        # Prüfen, ob die Zutat nur Buchstaben enthält
        if not ingredient.isalpha():
            return "Zutaten dürfen nur Buchstaben enthalten!"

    # Keine Fehlermeldung bedeutet: Eingabe ist gültig
    return None

########################################################################################################
#(optional): Bearbeiten

# Ein vorhandenes Rezept bearbeiten
def edit_recipe(edit_name, name, ingredients, instructions):
    # Namen vereinheitlichen
    edit_name = edit_name.strip().lower()
    name = name.strip().lower()

    # Zutaten in eine Liste umwandeln
    list_ingredients = [
        ingredient.strip().lower()
        for ingredient in ingredients.split(",")
    ]

    # ID des vorhandenen Rezepts suchen
    recipe_id = find_recipe_id(edit_name)

    # Prüfen, ob das Rezept existiert
    if recipe_id is None:
        return False, "Rezept wurde nicht gefunden."

    # Neue Eingaben validieren
    error = check_input(name, list_ingredients)

    # Bei ungültigen Daten abbrechen
    if error:
        return False, error

    # Zubereitung bereinigen
    instructions = instructions.strip()

    # Prüfen, ob die Zubereitung vorhanden ist
    if not instructions:
        return False, "Die Zubereitung darf nicht leer sein."

    # Vorhandene Rezeptdaten aktualisieren
    all_recipes[recipe_id].update({
        "name": name,
        "ingredients": list_ingredients,
        "instructions": instructions
    })

    # Erfolg und Meldung zurückgeben
    return True, "Rezept wurde erfolgreich aktualisiert."










