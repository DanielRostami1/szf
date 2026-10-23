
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
# get recipe and find recipe
def get_and_find_recipe(ingredient_input):  # Der Text kommt jetzt von Flet (Parameter statt input())
    ingredient_input = ingredient_input.lower().strip()  # Alles klein und ohne Leerzeichen am Rand
    list_user_input = ingredient_input.split(",")  # Text bei jedem Komma trennen und in eine Liste legen
    available_recipes = []  # Leere Liste fuer die bereinigten, vorhandenen Zutaten
    for ingredient in list_user_input:  # Jede eingegebene Zutat durchgehen
        available_recipes.append(ingredient.strip())  # Leerzeichen entfernen und Zutat in die Liste legen
    found_recipes = {}  # Leeres Dictionary: hier sammeln wir die passenden Rezepte (ersetzt found = False)
    for recipe_id, recipe in all_recipes.items():  # Jedes Rezept einzeln pruefen
        is_recipe_ok = True  # Annahme: Rezept passt, bis wir es geprueft haben
        for ingredient in recipe["ingredients"]:  # Jede Zutat des Rezepts durchgehen
            if ingredient not in available_recipes:  # Diese Zutat hat der User nicht?
                is_recipe_ok = False  # Dann passt das Rezept nicht
                break  # Weitere Zutaten muessen wir nicht mehr pruefen
        if is_recipe_ok:  # Hat das Rezept die Pruefung bestanden?
            found_recipes[recipe_id] = recipe  # Dann legen wir es mit seiner ID in found_recipes (statt print)
    return found_recipes  # Gibt die passenden Rezepte an Flet zurueck (leer, wenn nichts passt)
############################################################################################
# get recipe and find recipe
# def get_and_find_recipe():
#     ingredient_input = input("Bitte gib deine vorhandenen Zutaten ein (getrennt mit Komma): ").lower().strip()
#     list_user_input = ingredient_input.split(",")# mit split(",) machen Wir Eingabe getrennt mit komma und in eine liste
#     available_recipes = []# Eine leere liste brauchen wir für vorhandene liste einfügen
#     for ingredient in list_user_input:# jede eingegebene Zutat durchgehen
#         available_recipes.append(ingredient.strip())# mit append fügen wir ein die zutat in list_user_input
#     found = False # merkt sich, ob mindestens ein Rezept passt
#     for recipe_id, recipe in all_recipes.items():
#         is_recipe_ok = True# Annahme am anfang rezept passt , bis wir es prufen
#         for ingredient in recipe["ingredients"]: # Innere Schleife: NUR prüfen, nichts ausgeben
#             if ingredient not in available_recipes:
#                 is_recipe_ok = False# dann passt das Rezept nicht
#                 break # wenn die zutat nicht in rezept ist dann abbrechen brauchen wir keine weitere prufen
#         if is_recipe_ok:# Wenn rezept passt und zutat in rezept ist dann
#             found = True# gefunden
#             print(f"ID: {recipe_id}")
#             print(f"Rezept: {recipe['name']}")
#             print(f"Zutaten: {recipe['ingredients']}")
#             print(f"Zubereitung: {recipe['instructions']}")
#     if not found: # wenn kein Rezept gepasst hat
#         print("Leider wurde kein passendes Rezept gefunden.")
#     return available_recipes# gibt die Zutatenliste zurück(nicht zwingend)
################################################################################################
###########################################################################################
# add recipes

def add_recipes(): # Funktion: neues Rezept hinzufügen

    name = input("Wie heißt das neue Rezept? ").strip().lower()
    add_ingredient = input("Fügen Sie Zutaten ein (getrennt mit Komma): ").lower().strip()
    add_instruction = input("Wie werden die Zutaten zubereitet (in einem Satz)? ").strip().lower()
    list_add_ingredient = add_ingredient.split(",")

    #bevor speichern eingabe Valideren
    if not check_input(name,list_add_ingredient):# ungueltig?
        print("es wird nicht gespeichert , ungueltig!")
        return # abbrechen rezept wird nicht gespeichert

    new_id = max(all_recipes.keys(), default=0) + 1 # Neue ID automatisch berechnen
    # eingabe speichern
    all_recipes[new_id ] = { # Neues Rezept unter der automatisch berechneten ID speichern
        "name": name,
        "ingredients": list_add_ingredient,
        "instructions": add_instruction
    }
    print("Die neue Rezept wurde erfolgereich gespeichert ")
    print(all_recipes)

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
def remove_recipe():
    recipe_name = input("Welches Rezept möchten Sie löschen? ").strip().lower()
    # Den Namen an die Suchfunktion übergeben
    recipe_id = find_recipe_id(recipe_name)# ID  Rezept suchen :1.function aufrufen und eingegebene rezeptnamen uebergeben.2: speichert ruckgabewert von function in recipe_id
    # Prüfen, ob das Rezept gefunden wurde
    if recipe_id is None: # nichts gefunden
        print("Rezept wurde nicht gefunden.")
    else:
        del all_recipes[recipe_id]# Rezept aus dem Dictionary löschen
        print("Rezept wurde erfolgreich gelöscht.")
###################################################################################################
# validierung Rezeptname pruefen
def check_input(name,add_ingredient):#prüft Name und Zutaten, gibt True/False zurück
   if not name: # Name ist leer?
       print("Der Rezeptname darf nicht leer sein!")
       return False # return False : Die Eingabe ist ungültig.
   elif len(name) > 200:  # Name zu lang?
       print("Rezeptname darf max 200 zeichen sein!")
       return False
   if not name.isalpha(): # Name enthält etwas anderes als Buchstaben?
       print("Rezeptname darf nur Buchstaben haben auch nicht (leer zeichen)")
       return False
   #jede Zutat einzeln prufen
   for ingredient in add_ingredient:

       ingredient = ingredient.strip()
       if not ingredient:# Zutat leer?
           print("eine Zutat darf nicht leer sein.")
           return False
       if len(ingredient) > 100:
           print("eine Zutat darf max 100 zeichen haben!")
           return False
       if not ingredient.isalpha(): # Zutat enthält Nicht-Buchstaben?
           print("Zutaten duerfen nur Buchstaben haben")
           return False
   return True# Alle Prüfungen erfolgreich

########################################################################################################
#(optional): Bearbeiten
def edit_recipe():

    edit_name = input("Welche Rezepte moechten Sie Bearbeiten?").strip().lower()
    # rezepte suchen
    for key,value in all_recipes.items(): # schleife geht durch ganze dictionary keys und valuse
         if value['name'] == edit_name:# pruefen ob neue user rezeptname entspricht mit unsere rezeptname
             print("Rezept gefunden. Bitte neue Daten eingeben.")

             # neue daten abfragen
             name = input("Neuer Rezeptname: ").strip().lower()
             ingredients = input("Neue Zutzten(getrennt mit komma): ").strip().lower()
             instructions = input("Neue Zubereitung: ").strip().lower()

             #Zutaten in eine liste umwandeln
             list_ingredients = ingredients.split(",")

             # eingaben Validieren
             if not check_input(name,list_ingredients):# ungültig?
                 print("bearbeitung abgebrochen.")
                 return
             #Vorhandene Rezeptdaten aktualisieren
             all_recipes[key].update({ # update ersetzt die alten Werte durch neue
                 "name":name,
                 "ingredients": list_ingredients,
                 "instructions": instructions
             })

             print("Rezept wurde erfolgereich aktualisert.")
             return # fertig, Funktion beenden
    # Kein Rezept gefunden
    print("Rezept wurde nicht gefunden.")

#####################################################################################
# fuer flet
def get_all_recipes():
    return all_recipes








