
import flet as ft  # Flet importieren
from controller.recipe_controller import delete_recipe, get_all_recipes
from view.recipe_view import display_recipes  # Rezeptanzeige importieren


# Formular zum Löschen anzeigen
def show_delete_form(arbeitsbereich, meldung, page):
    arbeitsbereich.controls.clear()  # Alte Ausgabe entfernen

    loeschen_feld = ft.TextField(
        label="Rezeptname zum Löschen"
    )  # Rezeptnamen abfragen

    # Rezept löschen
    def delete_recipe_click(e):
        recipe_name = loeschen_feld.value or ""  # Namen lesen
        message = delete_recipe(recipe_name)  # Löschfunktion aufrufen
        meldung.value = message  # Rückmeldung anzeigen

        if message == "Rezept wurde erfolgreich gelöscht.":
            display_recipes(arbeitsbereich, get_all_recipes(), page)

        page.update()  # Oberfläche aktualisieren

    arbeitsbereich.controls.append(
        ft.Text("Rezept löschen", size=20)
    )
    arbeitsbereich.controls.append(loeschen_feld)
    arbeitsbereich.controls.append(
        ft.Button("Rezept löschen", on_click=delete_recipe_click)
    )
    page.update()  # Oberfläche aktualisieren
