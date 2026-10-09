from recipes import show_all_recipes
from recipes import get_user_recipes
from recipes import find_recipes


def main():
    while True:
        auswahl = input("\n1) Alle rezepte anzeigen\n"
                        "2) Rezepte nach vorhandenen zutaten finden\n"
                        "3) Programm Beendet!\n dein Auswahl?").lower().strip()
        match auswahl:
            case "1":
             #if  auswahl == "1":
                show_all_recipes()
             #elif auswahl == "2":
            case "2":
                print("Rezepte suchen...")  # Platzhalter
                available_recipes = get_user_recipes()#erst Zutaten abfragen
                find_recipes(available_recipes) # dann Ergebniss übergeben
             #elif auswahl == "3":
            case "3":
                print("programm wird beendent!")
                break
             #else:
            case _:#else
                print("Falschen Eingabe!!!")

if __name__ == "__main__":
    main()
