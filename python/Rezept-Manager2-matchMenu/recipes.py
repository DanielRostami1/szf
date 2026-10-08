# Dictionary für den Rezept-Manager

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


# ===========================================================================
# Mit A alle Rezepte anzeigen
def show_all_recipes():
    # Äußere Schleife: jedes Rezept einzeln durchlaufen
    for name, rezept in all_recipes.items():
        print(f"\n--- {name.upper()} ---")  # Rezeptname als Überschrift
        print("Zutaten:")
        for zutat in rezept['zutaten']:
            print(zutat)
        print(f"Zubereitung: {rezept['zubereitung']}")


# ===========================================================================
#              Vorhandene rezepte einlsen
def get_user_recpies():
    # lower() = alles klein, strip() = Leerzeichen am Rand entfernen
    user_input = input("Gib deine Zutaten ein (mit Komma getrennt): ").lower().strip()
    list_user_input = user_input.split(",")
    avaliable_recipes = []  # leere Liste für die vorhandenen Zutaten

    for zutat in list_user_input:
        avaliable_recipes.append(zutat.strip())

    return avaliable_recipes


# ===========================================================================
# B         find rezpte
def find_recipes(available_recipes):
    found = False  # merkt sich, ob mindestens ein Rezept passt
    for name, rezept in all_recipes.items():
        kann_kochen = True  # wir nehmen an, dass alles passt, bis wir es prüfen
        # Innere Schleife: NUR prüfen, nichts ausgeben
        for zutat in rezept['zutaten']:
            if zutat not in available_recipes:
                kann_kochen = False
                break  # weiter prüfen ist nicht nötig
        if kann_kochen:
            found = True
            print(f"\n--- {name.upper()} ---")
            print(f"Zutaten: {', '.join(rezept['zutaten'])}")
            print(f"Das kannst du kochen: {rezept['zubereitung']}")
    # Einrückung wie das äußere "for" -> nur einmal am Ende
    if not found:
        print("\nLeider passen deine Zutaten zu keinem Rezept.")

    return available_recipes
#================================================================================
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
#====================================================================================
# find rezept version 3
def find_recipes3(available_recipes):
    passende = dict(filter(
        lambda item: all(z in available_recipes for z in item[1]['zutaten']),
        all_recipes.items()
    ))
    for name, rezept in passende.items():
         print_recipe(name,rezept)

    if not passende:
        print("\nLeider passen deine Zutaten zu keinem Rezept.")
#==================================================================================
#Gemeinsame Hilfsfunktion

def print_recipe(name, rezept):
    print(f"\n--- {name.upper()} ---")
    print(f"Zutaten: {', '.join(rezept['zutaten'])}")
    print(f"Das kannst du kochen: {rezept['zubereitung']}")



















