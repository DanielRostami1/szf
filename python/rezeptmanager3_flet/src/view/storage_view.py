
import flet as ft  # Flet importieren
from controller.recipe_controller import (
    save_all_recipes,
    load_all_recipes,
    get_all_recipes,
)
from view.recipe_view import display_recipes  # Rezeptanzeige importieren


# Rezepte speichern
def save_recipe_click(e, meldung, page):
    success, message = save_all_recipes()  # Rezepte speichern
    meldung.value = message  # Rückmeldung anzeigen
    page.update()  # Oberfläche aktualisieren


# Rezepte laden
def load_recipe_click(e, arbeitsbereich, meldung, page):
    success, message = load_all_recipes()  # Rezepte laden
    meldung.value = message  # Rückmeldung anzeigen

    if success:  # Nur bei Erfolg die Ausgabe aktualisieren
        display_recipes(arbeitsbereich, get_all_recipes(), page)

    page.update()  # Oberfläche aktualisieren
