#json
import json
from model.recipes import all_recipes  # Rezeptdaten aus dem Model importieren
#############################################################################
# rezepte speichern
def save_recipe():
    # "w": datei schreiben und erstellen,wenn nicht vorhanden
    #ensure_ascii=False damit umlaute erhalten bleiben
    with open("recipe.json","w", encoding="utf-8") as file:#
        json.dump(all_recipes, file, ensure_ascii=False,indent=4) #nimmt die daten aus dem dictionary und speichert es in die json datei
        return True, "Rezepte wurden erfolgreich gespeichert."

########################################################################################
#laden jason datei in python um, und in dictionary einfugen
def load_recipes():
    #file_name = input("Name der Jason_datei: ").strip()
    try: # try versucht, die Datei recipes.json zu öffnen.
        with open("recipe.json","r",encoding="utf-8") as file:

            loaded = json.load(file)  # JSON-Daten in Python umwandeln
       #all_recipes.update(loaded)# geladen Rezepte in Dectionary einfugen
        all_recipes.clear()  # Bisherige Rezepte aus dem Dictionary entfernen
        # JSON-Schlüssel von Zeichenketten in Ganzzahlen umwandeln
        # ID als Ganzzahl speichern. int(recipe_id): recipe, for recipe_id, recipe in loaded.items()  # Alle geladenen Rezepte durchlaufen
        all_recipes.update({int(recipe_id): recipe for recipe_id, recipe in loaded.items()})
        return True, "Rezepte wurden gespeichert"
        # FileNotFoundError:gültige Fehlertyp in Python
    except (FileNotFoundError, json.JSONDecodeError):
        return False, "Datei nicht gefunden oder JSON fehlerhaft"
