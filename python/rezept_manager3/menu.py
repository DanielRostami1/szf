from recipes import show_all_recipes
from recipes import get_user_recipes
from recipes import find_recipes
from recipes import add_recipes
from recipes import remove_recipe
from jason import save_recipe
from jason import load_recipes
from recipes import edit_recipe

def main():
    while True:
        auswahl = input("\n1) Alle rezepte anzeigen\n"
                        "2) Rezepte nach vorhandenen zutaten finden\n"
                        "3) Programm Beendet!\n"
                        "4) Rezepte einfuegen\n"
                        "5) Vorhandene Rezepte loeschen\n"
                        "6) Rezepte speichern\n"
                        "7) Rezepte Laden\n"
                        "8) Rezepte Bearbeten\n" 
                        " dein Auswahl?").lower().strip()
        match auswahl:
            case "1":
                show_all_recipes()
            case "2":
                print("Rezepte suchen...")  # Platzhalter
                available_recipes = get_user_recipes()#erst Zutaten abfragen
                find_recipes(available_recipes) # dann Ergebniss übergeben
            case "3":
                print("programm wird beendent!")
                break
            case "4": #rezept einfuegen
                add_recipes()
            case "5":# rezept suchen und loeschen
                 remove_recipe()
            case "6":#rezepte speichern
                 save_recipe()
            case "7":#laden
                 load_recipes()
            case "8": # Edit Rezepte
                 edit_recipe()
            case _:#else
                print("Falschen Eingabe!!!")

