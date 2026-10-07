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




