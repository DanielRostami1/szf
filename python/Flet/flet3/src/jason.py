#json
import json
from recipes import all_recipes
#############################################################################
# rezepte speichern
def save_recipe():
    # "w": datei schreiben und erstellen,wenn nicht vorhanden
    #ensure_ascii=False damit umlaute erhalten bleiben
    with open("recipe.json","w", encoding="utf-8") as file:#
        json.dump(all_recipes, file, ensure_ascii=False,indent=4) #nimmt die daten aus dem dictionary und speichert es in die json datei
        print("Rezepte wurden gespeichert.")


########################################################################################
#laden jason datei in python um, und in dictionary einfugen
def load_recipes():
    file_name = input("Name der Jason_datei: ").strip()
    try: # try versucht, die Datei recipes.json zu öffnen.
        with open(file_name,"r",encoding="utf-8") as file:

            loaded = json.load(file)  # JSON-Daten in Python umwandeln
        all_recipes.update(loaded)# geladen Rezepte in Dectionary einfugen
        print("Rezepte wurden gespeichert")
        # FileNotFoundError:gültige Fehlertyp in Python
    except FileNotFoundError:# fehler fangen wenn datei nicht existiert
        print("Datei nicht gefunden")
