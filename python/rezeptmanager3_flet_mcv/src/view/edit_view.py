
import flet as ft  # Flet importieren
from controller.recipe_controller import update_recipe, get_all_recipes
from view.recipe_view import display_recipes  # Rezeptanzeige importieren


# Formular zum Bearbeiten anzeigen
def show_edit_form( content_area, meldung, page):
    content_area.controls.clear()  # Alte Ausgabe entfernen

    bearbeiten_feld = ft.TextField(
        label="Bisheriger Rezeptname"
    )  # Alten Namen abfragen
    neuer_name_feld = ft.TextField(
        label="Neuer Rezeptname"
    )  # Neuen Namen abfragen
    zutaten_feld = ft.TextField(
        label="Neue Zutaten (mit Komma trennen)"
    )  # Neue Zutaten abfragen
    zubereitung_feld = ft.TextField(
        label="Neue Zubereitung", multiline=True
    )  # Neue Zubereitung abfragen

    # Rezept bearbeiten
    def edit_recipe_click(e):
        edit_name = bearbeiten_feld.value or ""  # Alten Namen lesen
        name = neuer_name_feld.value or ""  # Neuen Namen lesen
        ingredients = zutaten_feld.value or ""  # Zutaten lesen
        instructions = zubereitung_feld.value or ""  # Zubereitung lesen

        success, message = update_recipe(
            edit_name, name, ingredients, instructions
        )
        meldung.value = message  # Rückmeldung anzeigen

        if success:  # Nur bei Erfolg aktualisieren
            display_recipes( content_area, get_all_recipes(), page)

        page.update()  # Oberfläche aktualisieren

    content_area.controls.append(
        ft.Text("Rezept bearbeiten", size=20)
    )
    content_area.controls.append(bearbeiten_feld)
    content_area.controls.append(neuer_name_feld)
    content_area.controls.append(zutaten_feld)
    content_area.controls.append(zubereitung_feld)
    content_area.controls.append(
        ft.Button("Rezept bearbeiten", on_click=edit_recipe_click)
    )
    page.update()  # Oberfläche aktualisieren
