
import flet as ft  # Flet importieren

# Funktionen aus den einzelnen View-Dateien importieren
from view.recipe_view import show_recipes_click
from view.search_view import show_search_form
from view.add_view import show_add_form
from view.edit_view import show_edit_form
from view.delete_view import show_delete_form
from view.storage_view import save_recipe_click, load_recipe_click


# Hauptmenü erstellen
def menu():
    # Hauptfunktion für das Flet-Fenster
    def main(page: ft.Page):
        page.title = "RezeptManager3"  # Fenstertitel festlegen

        # Gemeinsamen Bereich für Inhalte erstellen
        arbeitsbereich = ft.Column(
            scroll=ft.ScrollMode.AUTO,
            expand=True,
        )

        meldung = ft.Text()  # Rückmeldungen anzeigen

        # Menü und Arbeitsbereich aufbauen
        page.add(
            ft.Column(
                controls=[
                    ft.Text("Mein Rezeptmanager", size=24),
                    meldung,

                    # Button mit der Funktion zum Anzeigen verbinden
                    ft.Button(
                        "Alle Rezepte anzeigen",
                        on_click=lambda e: show_recipes_click(
                            e, arbeitsbereich, page
                        ),
                    ),

                    # Button mit der Suchansicht verbinden
                    ft.Button(
                        "Rezepte suchen",
                        on_click=lambda e: show_search_form(
                            arbeitsbereich, meldung, page
                        ),
                    ),

                    # Button mit der Hinzufügen-Ansicht verbinden
                    ft.Button(
                        "Rezept hinzufügen",
                        on_click=lambda e: show_add_form(
                            arbeitsbereich, meldung, page
                        ),
                    ),

                    # Button mit der Bearbeitungsansicht verbinden
                    ft.Button(
                        "Rezept bearbeiten",
                        on_click=lambda e: show_edit_form(
                            arbeitsbereich, meldung, page
                        ),
                    ),

                    # Button mit der Löschansicht verbinden
                    ft.Button(
                        "Rezept löschen",
                        on_click=lambda e: show_delete_form(
                            arbeitsbereich, meldung, page
                        ),
                    ),

                    # Button mit der Speicherfunktion verbinden
                    ft.Button(
                        "Rezepte speichern",
                        on_click=lambda e: save_recipe_click(
                            e, meldung, page
                        ),
                    ),

                    # Button mit der Ladefunktion verbinden
                    ft.Button(
                        "Rezepte laden",on_click=lambda e: load_recipe_click( e, arbeitsbereich, meldung, page),),

                    arbeitsbereich,  # Gemeinsamen Arbeitsbereich anzeigen
                ],
                scroll=ft.ScrollMode.AUTO,
                expand=True,
            )
        )

    ft.run(main)  # Flet-Anwendung starten
