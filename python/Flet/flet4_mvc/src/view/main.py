
import flet as ft
from controller.recipe_controller import (
    get_all_recipes,
    search_recipes,
    create_recipe,
    delete_recipe,
    update_recipe,
    save_all_recipes,
    load_all_recipes
)

def main(page: ft.Page):
    page.title = "RezeptManager3"  # Fenstertitel festlegen
    arbeitsbereich = ft.Column( scroll=ft.ScrollMode.AUTO,  expand=True  )# Bereich für Rezepte erstellen # Verfügbaren Platz nutzen
    meldung = ft.Text()  # Bereich für Erfolg und Fehler erstellen

    zutaten_feld = ft.TextField(label="Vorhandene Zutaten (mit Komma trennen)")  # Suchfeld erstellen

    name_feld = ft.TextField(label="Rezeptname")  # Feld für neuen Rezeptnamen
    neue_zutaten_feld = ft.TextField(label="Zutaten (mit Komma trennen)")  # Feld für neue Zutaten
    zubereitung_feld = ft.TextField(label="Zubereitung", multiline=True)  # Feld für Zubereitung
    # Eingabefeld für den Rezeptnamen zum Löschen
    loeschen_feld = ft.TextField(label="Rezeptname zum Löschen")
    # eingabefeld fuer vorhandene Rezept
    bearbeiten_feld = ft.TextField(label="Bisheriger Rezeptname")
    #eingabefeld fuer nuen Rezeptnamen,zutaten und zubereitung
    neuer_name_feld = ft.TextField(label="Neuer Rezeptname")
    bearbeiten_zutaten_feld = ft.TextField(label="Neue Zutaten (mit komma trenen)")
    bearbeiten_zubereitung_feld = ft.TextField(label="Neue Zubereitung",multiline=True)


    def show_recipes(e):
        arbeitsbereich.controls.clear()  # Alte Ausgabe entfernen
        display_recipes(get_all_recipes())  # Alle Rezepte anzeigen

    def search_recipe_click(e):
        arbeitsbereich.controls.clear()  # Alte Ausgabe entfernen
        ingredients = zutaten_feld.value or ""  # Suchbegriffe lesen
        zutaten_feld.value = ""  # Suchfeld leeren
        recipes = search_recipes(ingredients)  # Rezepte suchen

        if recipes:
            display_recipes(recipes)  # Treffer anzeigen
        else:
            arbeitsbereich.controls.append(ft.Text("Keine passenden Rezepte gefunden."))  # Keine Treffer anzeigen
            page.update()  # Oberfläche aktualisieren

    def add_recipe_click(e):
        name = name_feld.value or ""  # Rezeptnamen lesen
        ingredients = neue_zutaten_feld.value or ""  # Zutaten lesen
        instructions = zubereitung_feld.value or ""  # Zubereitung lesen

        success, message = create_recipe(name, ingredients, instructions)  # Rezept hinzufügen
        meldung.value = message  # Ergebnis anzeigen

        if success:
            name_feld.value = ""  # Namensfeld leeren
            neue_zutaten_feld.value = ""  # Zutatenfeld leeren
            zubereitung_feld.value = ""  # Zubereitungsfeld leeren
            arbeitsbereich.controls.clear()  # Alte Rezeptliste entfernen
            display_recipes(get_all_recipes())  # Aktualisierte Rezeptliste anzeigen

        page.update()  # Oberfläche aktualisieren

    # Funktion für den Löschbutton
    def delete_recipe_click(e):
        # Rezeptnamen aus dem Textfeld lesen
        recipe_name = loeschen_feld.value or ""

        # Löschfunktion über den Controller aufrufen
        message = delete_recipe(recipe_name)

        # Rückmeldung anzeigen
        meldung.value = message

        # Bei Erfolg die aktuelle Rezeptliste neu laden
        if message == "Rezept wurde erfolgreich gelöscht.":
            loeschen_feld.value = ""
            arbeitsbereich.controls.clear()
            display_recipes(get_all_recipes())

        # Oberfläche aktualisieren
        page.update()

    # Funktion für den Bearbeitungsbutton
    def edit_recipe_click(e):
        # Alten Rezeptnamen aus dem Eingabefeld lesen
        edit_name = bearbeiten_feld.value or ""
        # Neuen Rezeptnamen lesen
        name = neuer_name_feld.value or ""
        # Neue Zutaten lesen
        ingredients = bearbeiten_zutaten_feld.value or ""
        # Neue Zubereitung lesen
        instructions = bearbeiten_zubereitung_feld.value or ""
        # Bearbeitungsfunktion über den Controller aufrufen
        success, message = update_recipe( edit_name,  name,  ingredients,  instructions)
        # Erfolg oder Fehlermeldung anzeigen
        meldung.value = message
        # Nach erfolgreicher Bearbeitung Eingabefelder leeren
        if success:
            bearbeiten_feld.value = ""
            neuer_name_feld.value = ""
            bearbeiten_zutaten_feld.value = ""
            bearbeiten_zubereitung_feld.value = ""
            # Alte Ausgabe entfernen
            arbeitsbereich.controls.clear()
            # Aktualisierte Rezepte anzeigen
            display_recipes(get_all_recipes())
        # Oberfläche aktualisieren
        page.update()

    # Rezepte speichern, wenn der Button angeklickt wird
    def save_recipe_click(e):
        success, message = save_all_recipes()  # Speicherfunktion aufrufen
        meldung.value = message  # Rückmeldung anzeigen
        page.update()  # Oberfläche aktualisieren

    # Rezepte laden, wenn der Button angeklickt wird
    def load_recipe_click(e):
        success, message = load_all_recipes()  # Rezepte laden
        meldung.value = message  # Rückmeldung anzeigen

        if success:  # Nur bei erfolgreichem Laden aktualisieren
            arbeitsbereich.controls.clear()  # Alte Ausgabe entfernen
            display_recipes(get_all_recipes())  # Geladene Rezepte anzeigen

        page.update()  # Oberfläche aktualisieren


    def display_recipes(recipes):
        for recipe in recipes:  # Jedes Rezept durchlaufen
            arbeitsbereich.controls.append(ft.Text(f"ID: {recipe['id']}"))  # ID anzeigen
            arbeitsbereich.controls.append(ft.Text(f"Name: {recipe['name']}"))  # Namen anzeigen
            arbeitsbereich.controls.append(ft.Text(f"Zutaten: {', '.join(recipe['ingredients'])}"))  # Zutaten anzeigen
            arbeitsbereich.controls.append(ft.Text(f"Zubereitung: {recipe['instructions']}"))  # Zubereitung anzeigen
            arbeitsbereich.controls.append(ft.Divider())  # Trennlinie hinzufügen

        page.update()  # Oberfläche aktualisieren

    # Suchansicht im Arbeitsbereich anzeigen
    def show_search_form(e):
        arbeitsbereich.controls.clear()
        arbeitsbereich.controls.append(
            ft.Text("Rezepte suchen", size=20)  # Überschrift anzeigen
        )
        arbeitsbereich.controls.append(zutaten_feld)
        arbeitsbereich.controls.append(
            ft.Button("Rezepte suchen", on_click=search_recipe_click)
        )
        page.update()

    # Ansicht zum Hinzufügen anzeigen
    def show_add_form(e):
        arbeitsbereich.controls.clear()  # Alten Inhalt entfernen
        arbeitsbereich.controls.append(
            ft.Text("Neues Rezept hinzufügen", size=20)  # Überschrift anzeigen
        )
        arbeitsbereich.controls.append(name_feld)  # Rezeptname anzeigen
        arbeitsbereich.controls.append(neue_zutaten_feld)  # Zutaten anzeigen
        arbeitsbereich.controls.append(zubereitung_feld)  # Zubereitung anzeigen
        arbeitsbereich.controls.append(
            ft.Button("Rezept hinzufügen", on_click=add_recipe_click)  # Aktion starten
        )
        page.update()  # Oberfläche aktualisieren

    # Ansicht zum Bearbeiten anzeigen
    def show_edit_form(e):
        arbeitsbereich.controls.clear()
        arbeitsbereich.controls.append(
            ft.Text("Rezept bearbeiten", size=20)  # Überschrift anzeigen
        )
        arbeitsbereich.controls.append(bearbeiten_feld)
        arbeitsbereich.controls.append(neuer_name_feld)
        arbeitsbereich.controls.append(bearbeiten_zutaten_feld)
        arbeitsbereich.controls.append(bearbeiten_zubereitung_feld)
        arbeitsbereich.controls.append(
            ft.Button("Rezept bearbeiten", on_click=edit_recipe_click)
        )
        page.update()

    # Ansicht zum Löschen anzeigen
    def show_delete_form(e):
        arbeitsbereich.controls.clear()
        arbeitsbereich.controls.append(
            ft.Text("Rezept löschen", size=20)  # Überschrift anzeigen
        )
        arbeitsbereich.controls.append(loeschen_feld)
        arbeitsbereich.controls.append(
            ft.Button("Rezept löschen", on_click=delete_recipe_click)
        )
        page.update()

    # Hauptmenü und Arbeitsbereich anzeigen
    page.add(
        ft.Column(
            controls=[
                ft.Text("Mein Rezeptmanager", size=24),
                meldung,
                # Menübuttons
                ft.Button("Alle Rezepte anzeigen", on_click=show_recipes),
                ft.Button("Rezepte suchen", on_click=show_search_form),
                ft.Button("Rezept hinzufügen", on_click=show_add_form),
                ft.Button("Rezept bearbeiten", on_click=show_edit_form),
                ft.Button("Rezept löschen", on_click=show_delete_form),
                ft.Button("Rezepte speichern", on_click=save_recipe_click),
                ft.Button("Rezepte laden", on_click=load_recipe_click),

                # Gemeinsamer Bereich für Eingaben und Ergebnisse
                arbeitsbereich
            ],
            scroll=ft.ScrollMode.AUTO,
            expand=True
        )
    )



























# Anwendung starten
ft.run(main)
