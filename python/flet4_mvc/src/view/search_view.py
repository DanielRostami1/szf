
import flet as ft  # Flet importieren
from controller.recipe_controller import search_recipes  # Suchfunktion importieren
from view.recipe_view import display_recipes  # Gemeinsame Anzeige importieren


# Suchansicht anzeigen
def show_search_form(arbeitsbereich, meldung, page):
    arbeitsbereich.controls.clear()  # Alte Ausgabe entfernen
    zutaten_feld = ft.TextField(
        label="Vorhandene Zutaten (mit Komma trennen)"
    )  # Suchfeld erstellen

    # Suchbutton erstellen
    def search_recipe_click(e):
        ingredients = zutaten_feld.value or ""  # Eingabe lesen
        recipes = search_recipes(ingredients)  # Rezepte suchen

        if recipes:  # Prüfen, ob Treffer vorhanden sind
            display_recipes(arbeitsbereich, recipes, page)  # Treffer anzeigen
        else:
            arbeitsbereich.controls.clear()  # Alte Ausgabe entfernen
            arbeitsbereich.controls.append(
                ft.Text("Keine passenden Rezepte gefunden.")
            )
            page.update()  # Oberfläche aktualisieren

    arbeitsbereich.controls.append(ft.Text("Rezepte suchen", size=20))
    arbeitsbereich.controls.append(zutaten_feld)
    arbeitsbereich.controls.append(
        ft.Button("Rezepte suchen", on_click=search_recipe_click)
    )
    page.update()  # Oberfläche aktualisieren
