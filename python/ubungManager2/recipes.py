#------Dictaionary bei recipes.py

all_recipes = {
    "Pizza": {
        "zutaten": ["mehl", "tomaten", "kaese"],
        "zubereitung": "Teig herstellen und Pizza backen."
    },
    "Salat": {
        "zutaten": ["salat", "tomaten", "gurke"],
        "zubereitung": "Zutaten schneiden und mischen."
    },
    "Pasta": {
        "zutaten": ["nudeln", "tomatensauce", "kaese"],
        "zubereitung": "Nudeln kochen und mit Sauce vermischen."
    }
}


##################################################################
#   Mit A alle Rezepte anzeigen

def show_all_recipes():
    for name,rezept in all_recipes.items():
        print(f"\n----{name.upper()}---")
        print("Zutaten:")
        for zutat in rezept['zutaten']:
            print(zutat)
        print(f"Zubereitung:{rezept['zubereitung']}")

###################################################################
# Vorhandene Zutaten einlesen und wert zuruckgeben

def get_user_recipes():
       # lower() = alles klein, strip() = Leerzeichen am Rand entfernen
       user_input = input("Bitte gib dein Vorhandene Zutaten ein(getrennt mit komma!").lower().strip()
       list_user_input = user_input.split(",")# mit split(",) machen Wir Eingabe getrennt mit komma und in eine liste
       available_recipes = [] # Eine leere liste brauchen wir für vorhandene liste einfügen
       for zutat in list_user_input:
           available_recipes.append(zutat.strip())# mit append fügen wir ein die zutat in list_user_input

       return available_recipes

##############################################################################
# find Rezpte Mit B in menu
def find_recipes(available_recipes):
    found = False # merkt sich, ob mindestens ein Rezept passt
    for name,rezept in all_recipes.items():
        passt_rezept = True # Annahme am anfang rezept passt , bis wir es prufen
        for zutat in rezept['zutaten']:# # Innere Schleife: NUR prüfen, nichts ausgeben
            if zutat not in available_recipes:
                passt_rezept = False
                break # wenn die zutat nicht in rezept ist dann abbrechen brauchen wir keine weitere prufen
        if passt_rezept: # Wenn rezept passt und zutat in rezept ist dann
            found = True # gefunden
            print(name.upper())
            print(f"Zutaten:\n{rezept['zutaten']}")
            print(f"Zubereitung:\n{rezept['zubereitung']}")
    if not found:
            print("Leider Rezept nicht gefunden")
    return available_recipes
###############################################################################################################
# find rezpte in anderen variante und einfachste
def find_recipes2(available_recipes):
    found = False #am anfang ist nicht gefunden
    for name,rezept in all_recipes.items():
        #mit all wird überpruft ob alle zutaten true sind und ab for ist eine komprehensiv
        if  all(zutat in available_recipes for zutat in rezept['zutaten']):
            print(f"\n--- {name.upper()} ---")
            print(f"Zutaten: {', '.join(rezept['zutaten'])}")
            print(f"Das kannst du kochen: {rezept['zubereitung']}")
            found = True
    if not found:# wenn nicht gefunden dann false:
        print("\nLeider passen deine Zutaten zu keinem Rezept.")

################################################################################################################
# find rezept version 3 noch kurzer mit dick,filter,lambda,usw
def find_recipes3(available_recipes):

       found = dict(filter(lambda e:
                all(zutat in available_recipes for zutat in e[1]['zutaten'])
                    ,all_recipes.items()
       ))
       for name,rezept in found.items():
           print_recipes(name,rezept)

       if not found:
           print(f"\n===Leider passen deine Zutaten zu keine Rezept.")

###########################################################################################
# gemeinsame Hilffuntion
def print_recipes(name,rezept):
    print(f"\n--- {name.upper()} ---")
    print(f"Zutaten: {', '.join(rezept['zutaten'])}")
    print(f"Das kannst du kochen: {rezept['zubereitung']}")



