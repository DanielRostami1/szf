# Rezepte Manager 3

import flet as ft  # Laedt Flet
from recipes import get_all_recipes, get_and_find_recipe  # Deine zwei Backend-Funktionen holen


def main(page: ft.Page):  # Flet ruft main auf, page = das Fenster
    page.title = "Rezept Manager"  # Titel in der Titelleiste

    content = ft.Column(scroll=ft.ScrollMode.AUTO, expand=True)  # Hauptbereich unter dem Menue
    search_field = ft.TextField(  # Eingabefeld fuer die Zutaten
        label="Deine vorhandenen Zutaten",  # Beschriftung im Feld
        hint_text="z.B. mehl, tomaten, kaese",  # Grauer Beispieltext
    )
    results = ft.Column()  # Eigener Bereich fuer die Suchergebnisse

    def fill_recipes(target, recipes):  # Hilfsfunktion: legt Rezepte als Texte in einen Bereich
        for recipe_id, recipe in recipes.items():  # Jedes Rezept durchgehen
            target.controls.append(  # Ein Element in den Bereich legen
                ft.Text(f"{recipe_id} {recipe['name']}", weight=ft.FontWeight.BOLD)  # ID und Name, fett
            )
            target.controls.append(
                ft.Text("Zutaten: " + ", ".join(recipe["ingredients"]))  # Zutatenliste als Text
            )
            target.controls.append(
                ft.Text("Zubereitung: " + recipe["instructions"])  # Zubereitung als Text
            )
            target.controls.append(ft.Divider())  # Trennlinie

    def show_all(e):  # Klick auf "Alle Rezepte anzeigen"
        content.controls.clear()  # Bereich leeren
        fill_recipes(content, get_all_recipes())  # Backend fragen, dann Rezepte einsetzen
        page.update()  # Fenster neu zeichnen

    def do_search(e):  # Klick auf "Rezepte finden"
        results.controls.clear()  # Alte Ergebnisse loeschen
        found_recipes = get_and_find_recipe(search_field.value)  # Text aus dem Feld an dein Backend geben
        if found_recipes:  # Ist das Dictionary nicht leer?
            fill_recipes(results, found_recipes)  # Dann Rezepte anzeigen
        else:  # Sonst: nichts gefunden
            results.controls.append(ft.Text("Leider wurde kein passendes Rezept gefunden."))  # Meldung
        page.update()  # Fenster neu zeichnen

    def open_search(e):  # Klick auf "Suchen"
        content.controls.clear()  # Hauptbereich leeren
        results.controls.clear()  # Alte Ergebnisse loeschen
        search_field.value = ""  # Eingabefeld leeren
        content.controls.append(search_field)  # Eingabefeld anzeigen
        content.controls.append(ft.Button("Rezepte finden", on_click=do_search))  # Such-Button anzeigen
        content.controls.append(results)  # Ergebnisbereich darunter anzeigen
        page.update()  # Fenster neu zeichnen

    menu = ft.Row(  # Menue: Buttons nebeneinander
        wrap=True,  # Umbruch, wenn das Fenster zu schmal ist
        controls=[
            ft.Button("Alle Rezepte anzeigen", on_click=show_all),  # Verbunden mit show_all
            ft.Button("Suchen", on_click=open_search),  # Verbunden mit open_search
            ft.Button("Bearbeiten",disabled=True),  # Noch nicht verbunden
            ft.Button("Hinzufuegen", disabled=True),
            ft.Button("Loeschen", disabled=True),
            ft.Button("Speichern", disabled=True),
            ft.Button("Laden", disabled=True),
        ],
    )

    page.add(  # Alles der Reihe nach ins Fenster legen
        ft.Text("Rezept Manager", size=30, weight=ft.FontWeight.BOLD),  # Ueberschrift
        menu,  # Buttons
        ft.Divider(),  # Trennlinie
        content,  # Hauptbereich
    )


ft.run(main)  # Startet die App