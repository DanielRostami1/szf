#dictionary für eine respt-manager


all_recipes = {
    "pizza": {
        "zutaten": ["mehl", "tomaten", "kaese"],
        "zubereitung": "Teig herstellen und Pizza backen."
    },
    "salat": {
        "zutaten": ["salat", "tomaten", "gurke"],
        "zubereitung": "Zutaten schneiden und mischen."
    },
    "pasta": {
        "zutaten": ["nudeln", "tomatensauce", "kaese"],
        "zubereitung": "Nudeln kochen und mit Sauce vermischen."
    }
}

#===========================================================================
#     Mit A alle Rezpte anzeigen
def show_all_recipes():
    #Äussere schleife: fedes Rezept einzln durchlaufen
    for name, rezept in all_recipes.items():
        print(f"\n---{name.upper()}") # rezptname als überschrift ausgeben
        #Zutaten überschrif
        print("Zutaten:")
        for zutat in rezept['zutaten']:
            print(zutat)
        # zubereitung ausgeben
        print(f"Zubereitung {rezept['zubereitung']}")

#==================================================================================
def get_user_recpies():
    #lower() = grosse bustaben auf kein umwanden und strip() loescht leere zeichen
    user_input = input("Gib deine Zutaten ein (mit Komma getrennt): ").lower().strip()
    list_user_input = user_input.split(",")
    avaliable_recipes = [] # eine leere liste erstllen fuer vorhandenen rezepte

    #avaliable_recipes = list_user_input # fuegen wir ein in leere liste
    for zutat in list_user_input:
        avaliable_recipes.append(zutat.strip())

    return avaliable_recipes

#===================================================================================
def find_recipes(available_recipes):
    found = False  # merkt sich, ob mindestens ein Rezept passt

    for name, rezept in all_recipes.items():
        kann_kochen= True # wie nehmen an am anfang alles ok ist bis wir es prufen
        for zutat in rezept['zutaten']:

            if zutat not in available_recipes:
                kann_kochen = False
                break # brauchen wir nicht mehr prufen
            elif kann_kochen:
                found = True

                print(f"\n{rezept['zutaten']}")
                print(f"das kannst du kochen{rezept['zubereitung']}")
            else:
                print("leider passt deine zutaten nicht")

    return available_recipes




