
# Rezeptdaten und Funktionen aus dem Model importieren
from model.recipes import all_recipes, get_and_find_recipe, add_recipes, remove_recipe,edit_recipe
from model.recipe_storage import save_recipe  , load_recipes # Speicherfunktion importieren

# Controller-Funktion: Alle Rezepte abrufen
def get_all_recipes():
    # Eine Liste für die Rezeptdaten erstellen
    recipes = []

    # Alle Rezepte aus dem Dictionary durchlaufen
    for recipe_id, recipe in all_recipes.items():
        # Rezeptdaten für die Oberfläche zusammenstellen
        recipes.append({
            "id": recipe_id,
            "name": recipe["name"],
            "ingredients": recipe["ingredients"],
            "instructions": recipe["instructions"]
        })

    # Die fertige Rezeptliste zurückgeben
    return recipes


# Controller-Funktion: Rezepte anhand von Zutaten suchen
def search_recipes(ingredient_input):
    # Suchfunktion im Model aufrufen
    return get_and_find_recipe(ingredient_input)


# Controller-Funktion: Ein neues Rezept hinzufügen
def create_recipe(name, ingredients, instructions):
    # Neues Rezept im Model anlegen
    success, message = add_recipes(name, ingredients, instructions)

    # Ergebnis und Meldung an die View zurückgeben
    return success, message

# Controller-Funktion: Ein Rezept löschen
def delete_recipe(recipe_name):
    # Löschfunktion aus dem Model aufrufen
    message = remove_recipe(recipe_name)

    # Ergebnis an die View zurückgeben
    return message


# Ein Rezept über den Controller bearbeiten
def update_recipe(edit_name, name, ingredients, instructions):
    # Bearbeitung an das Model weitergeben
    success, message = edit_recipe(edit_name, name, ingredients, instructions)
    # Erfolg und Rückmeldung an die View zurückgeben
    return success, message

# Rezepte über das Model speichern
def save_all_recipes():
    return save_recipe()  # Ergebnis vom Model

# Rezepte über den Controller laden
def load_all_recipes():
    return load_recipes()  # Ergebnis vom Model zurückgeben