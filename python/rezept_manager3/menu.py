from recipes import show_all_recipes
from recipes import get_user_recipes
from recipes import find_recipes
from recipes import add_recipes
from recipes import remove_recipe
from jason import save_recipe
from jason import load_recipes
from recipes import edit_recipe

def menu():
    while True:
        auswahl = input("\n 1) Alle rezepte anzeigen\n"
                        " 2 ) Rezepte nach vorhandenen zutaten finden\n"
                        " 3 ) Rezepte Bearbeten\n" 
                        " 4 ) Rezepte einfuegen\n"
                        " 5 ) Vorhandene Rezepte loeschen\n"
                        " 6 ) Rezepte speichern\n"
                        " 7 ) Rezepte Laden\n"
                        " q ) Programm Beendet!\n"
                        " dein Auswahl?").lower().strip()
        match auswahl:
            case "1":
                show_all_recipes()
            case "2":
                print("Rezepte suchen...")  # Platzhalter
                available_recipes = get_user_recipes()#erst Zutaten abfragen
                find_recipes(available_recipes) # dann Ergebniss übergeben
            case "3":# Edit Rezepte
                edit_recipe()
            case "4": #rezept einfuegen
                add_recipes()
            case "5":# rezept suchen und loeschen
                 remove_recipe()
            case "6":#rezepte speichern
                 save_recipe()
            case "7":#laden
                 load_recipes()
            case "q":
                 print("programm wird beendent!")
                 break
            case _:#else
                print("Falschen Eingabe!!!")

