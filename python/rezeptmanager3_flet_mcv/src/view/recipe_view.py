
import flet as ft  # Flet importieren
from controller.recipe_controller import get_all_recipes  # Rezepte abrufen


# Rezepte im Arbeitsbereich anzeigen
def display_recipes( content_area, recipes, page):
    content_area.controls.clear()  # Alte Ausgabe entfernen

    for recipe in recipes:  # Alle Rezepte durchlaufen
        content_area.controls.append(ft.Text(f"ID: {recipe['id']}"))
        content_area.controls.append(ft.Text(f"Name: {recipe['name']}"))
        content_area.controls.append(
            ft.Text(f"Zutaten: {', '.join(recipe['ingredients'])}")
        )
        content_area.controls.append(
            ft.Text(f"Zubereitung: {recipe['instructions']}")
        )
        content_area.controls.append(ft.Divider())  # Trennlinie anzeigen

    page.update()  # Oberfläche aktualisieren


# Alle Rezepte anzeigen
def show_recipes_click(e,  content_area, page):
    recipes = get_all_recipes()  # Alle Rezepte abrufen
    display_recipes( content_area, recipes, page)  # Rezepte darstellen
