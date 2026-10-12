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



