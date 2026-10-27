
import flet as ft  # Flet importieren
from controller.recipe_controller import create_recipe, get_all_recipes
from view.recipe_view import display_recipes  # Rezeptanzeige importieren


# Formular zum Hinzufügen anzeigen
def show_add_form(arbeitsbereich, meldung, page):
    arbeitsbereich.controls.clear()  # Alte Ausgabe entfernen

    name_feld = ft.TextField(label="Rezeptname")  # Namensfeld erstellen
    zutaten_feld = ft.TextField(
        label="Zutaten (mit Komma trennen)"
    )  # Zutatenfeld erstellen
    zubereitung_feld = ft.TextField(
        label="Zubereitung", multiline=True
    )  # Zubereitungsfeld erstellen

    # Neues Rezept hinzufügen
    def add_recipe_click(e):
        name = name_feld.value or ""  # Rezeptnamen lesen
        ingredients = zutaten_feld.value or ""  # Zutaten lesen
        instructions = zubereitung_feld.value or ""  # Zubereitung lesen

        success, message = create_recipe(name, ingredients, instructions)
        meldung.value = message  # Rückmeldung anzeigen

        if success:  # Nur bei Erfolg aktualisieren
            display_recipes(arbeitsbereich, get_all_recipes(), page)

        page.update()  # Oberfläche aktualisieren

    arbeitsbereich.controls.append(
        ft.Text("Neues Rezept hinzufügen", size=20)
    )
    arbeitsbereich.controls.append(name_feld)
    arbeitsbereich.controls.append(zutaten_feld)
    arbeitsbereich.controls.append(zubereitung_feld)
    arbeitsbereich.controls.append(
        ft.Button("Rezept hinzufügen", on_click=add_recipe_click)
    )
    page.update()  # Oberfläche aktualisieren
