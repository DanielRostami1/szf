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






