# Rezept mangager
from recipes import show_all_recipes
from recipes import get_user_recpies
from recipes import find_recipes3

def main():
    while True:
          auswahl = input("\nA alle Rezepte anzeigen.\n"
                          "B)Rezepte nach vorhandenen Zutaten finden"
                          "\nC)Programm beenden!\n "
                          "Weahlen Sie ihr Auswahl -> ? ").lower().strip()
          match auswahl:
             case "a":
                 show_all_recipes()
             case "b":
                 available_recipes = get_user_recpies()  # erst Zutaten abfragen
                 find_recipes3(available_recipes)  # dann Ergebnis übergeben
             case "c":
                 print("\n Programm beenden!")
                 print("\n aufwiedersehen!")
                 break
             case _: # plathahlter : trifft zu, wenn kein anderer Fall passt , wie else
                print("\nAuswahl nicht akzepitiert!")

if __name__ == '__main__':
    main()
