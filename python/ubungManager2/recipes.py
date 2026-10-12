#------Dictaionary bei recipes.py

all_recipes = {
    "Pizza": {
        "ingredients": ["mehl", "tomaten", "kaese"],
        "instructions": "Teig herstellen und Pizza backen."
    },
    "Salat": {
        "ingredients": ["salat", "tomaten", "gurke"],
        "instructions": "Zutaten schneiden und mischen."
    },
    "Pasta": {
        "ingredients":["nudeln", "tomatensauce", "kaese"],
        "instructions": "Nudeln kochen und mit Sauce vermischen."
    }
}


##################################################################
#   Mit A alle Rezepte anzeigen

def show_all_recipes():
    for name,recipe in all_recipes.items():
        print(f"\n----{name.upper()}---")
        print("Zutaten:")
        for ingredient in recipe['ingredients']:
            print(ingredient)
        print(f"Zubereitung:{recipe['instructions']}")

###################################################################
# Vorhandene Zutaten einlesen und wert zuruckgeben

def get_user_recipes():
       # lower() = alles klein, strip() = Leerzeichen am Rand entfernen
       user_input = input("Bitte gib dein Vorhandene Zutaten ein(getrennt mit komma!").lower().strip()
       list_user_input = user_input.split(",")# mit split(",) machen Wir Eingabe getrennt mit komma und in eine liste
       available_recipes = [] # Eine leere liste brauchen wir für vorhandene liste einfügen
       for ingredient in list_user_input:
           available_recipes.append(ingredient.strip())# mit append fügen wir ein die zutat in list_user_input

       return available_recipes

##############################################################################
# find Rezpte Mit B in menu
def find_recipes(available_recipes):
    found = False # merkt sich, ob mindestens ein Rezept passt
    for name,recipe in all_recipes.items():
        is_recipe_ok = True # Annahme am anfang rezept passt , bis wir es prufen
        for ingredient in recipe['ingredients']:# # Innere Schleife: NUR prüfen, nichts ausgeben
            if ingredient not in available_recipes:
                is_recipe_ok = False
                break # wenn die zutat nicht in rezept ist dann abbrechen brauchen wir keine weitere prufen
        if  is_recipe_ok: # Wenn rezept passt und zutat in rezept ist dann
            found = True # gefunden
            print(name.upper())
            print(f"Zutaten:\n{recipe['ingredients']}")
            print(f"Zubereitung:\n{recipe['instructions']}")
    if not found:
            print("Leider Rezept nicht gefunden")
    return available_recipes