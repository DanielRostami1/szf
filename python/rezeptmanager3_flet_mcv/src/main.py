from model.recipe_storage import load_recipes
from model.recipes import all_recipes
from view.menu import menu


def main():
     load_recipes()  # Rezepte laden
     menu()

if __name__ == "__main__":
    main()