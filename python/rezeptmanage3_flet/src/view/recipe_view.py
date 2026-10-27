
import flet as ft  # Flet importieren
from controller.recipe_controller import get_all_recipes  # Rezepte abrufen


# Rezepte im Arbeitsbereich anzeigen
def display_recipes(arbeitsbereich, recipes, page):
    arbeitsbereich.controls.clear()  # Alte Ausgabe entfernen

    for recipe in recipes:  # Alle Rezepte durchlaufen
        arbeitsbereich.controls.append(ft.Text(f"ID: {recipe['id']}"))
        arbeitsbereich.controls.append(ft.Text(f"Name: {recipe['name']}"))
        arbeitsbereich.controls.append(
            ft.Text(f"Zutaten: {', '.join(recipe['ingredients'])}")
        )
        arbeitsbereich.controls.append(
            ft.Text(f"Zubereitung: {recipe['instructions']}")
        )
        arbeitsbereich.controls.append(ft.Divider())  # Trennlinie anzeigen

    page.update()  # Oberfläche aktualisieren


# Alle Rezepte anzeigen
def show_recipes_click(e, arbeitsbereich, page):
    recipes = get_all_recipes()  # Alle Rezepte abrufen
    display_recipes(arbeitsbereich, recipes, page)  # Rezepte darstellen
