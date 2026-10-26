import flet as ft
from recipes import all_recipes
import json


def app(page: ft.Page):
    page.title = "RezepteManager3"
    # GANZE SEITE scrollbar machen (Menue + Felder + Ausgabe)
    page.scroll = ft.ScrollMode.AUTO

    page.add(ft.Text("Mein Rezeptmanager", size=30, weight=ft.FontWeight.BOLD))

    # Ausgabe OHNE height, nur expand
    ausgabe = ft.Column(scroll=ft.ScrollMode.AUTO, expand=True)

    # Felder Suche
    zutaten_feld = ft.TextField(label="Zutaten (getrennt mit ,)", visible=False)
    such_button = ft.Button("Suchen", visible=False)

    # Felder Einfuegen
    name_feld = ft.TextField(label="Rezeptname:", visible=False)
    add_ingredient_feld = ft.TextField(label="Zutaten (getrennt mit ,)", visible=False)
    add_instruction_feld = ft.TextField(label="Zubereitung", visible=False)
    save_button = ft.Button("Rezept speichern", visible=False)

    # Felder Loeschen
    delete_name_feld = ft.TextField(label="Welches Rezept moechten Sie loeschen?", visible=False)
    delete_button = ft.Button("Rezept loeschen", visible=False)

    # #####################################################################3
    # felder laden (button 7)
    load_file_feld = ft.TextField(label="Name der Json Datei:",visible=False)
    load_button = ft.Button("Datei laden",visible=False)
    ##################################################################################3
    #felder 3 bearbeiten button3
    edit_name_feld = ft.TextField(label="Welches Rezept moechten Sie bearbeiten?",visible=False)
    edit_suchen_button = ft.Button("Rezept suchen", visible=False)
    edit_new_name_feld = ft.TextField(label="Neuer Rezeptname:",visible=False)
    edit_ingredients_feld = ft.TextField(label="Neue Zutaten (getrent mit komma)",visible=False)
    edit_instructions_feld = ft.TextField(label="Neue Zubereitun:",visible=False)
    edit_button = ft.Button("Rezept aktualisieren",visible=False)


    # ---------- Hilfsfunktion: alle Felder ausblenden ----------
    def alle_felder_ausblenden():
        zutaten_feld.visible = False
        such_button.visible = False
        name_feld.visible = False
        add_ingredient_feld.visible = False
        add_instruction_feld.visible = False
        save_button.visible = False
        delete_name_feld.visible = False
        delete_button.visible = False
        load_file_feld.visible = False
        load_button.visible = False
        edit_suchen_button.visible = False
        edit_name_feld.visible=False
        edit_new_name_feld.visible=False
        edit_ingredients_feld.visible=False
        edit_instructions_feld.visible=False
        edit_button.visible = False

        # ---------- Button 1 ----------
    def show_all_recipes(e):
        alle_felder_ausblenden()
        ausgabe.controls.clear()
        for recipe_id, recipe in all_recipes.items():
            ausgabe.controls.append(ft.Text("_" * 150))
            ausgabe.controls.append(
                ft.Text(
                    f"{recipe_id:<4}:{recipe['name']:<20} | Zutaten: {recipe['ingredients']} | Zubereitung: {recipe['instructions']}"
                )
            )
        page.update()

    # ---------- Button 2 ----------
    def suche_starten(e):
        ausgabe.controls.clear()
        alle_felder_ausblenden()
        zutaten_feld.visible = True
        such_button.visible = True
        page.update()

    def suche_ausfuehren(e):
        ausgabe.controls.clear()
        ingredient_input = zutaten_feld.value.lower().strip()
        list_user_input = ingredient_input.split(",")
        available_recipes = []
        for ingredient in list_user_input:
            available_recipes.append(ingredient.strip())

        found = False
        for recipe_id, recipe in all_recipes.items():
            is_recipe_ok = True
            for ingredient in recipe["ingredients"]:
                if ingredient not in available_recipes:
                    is_recipe_ok = False
                    break
            if is_recipe_ok:
                found = True
                ausgabe.controls.append(ft.Text(f"ID: {recipe_id}"))
                ausgabe.controls.append(ft.Text(f"Rezept: {recipe['name']}"))
                ausgabe.controls.append(ft.Text(f"Zutaten: {recipe['ingredients']}"))
                ausgabe.controls.append(ft.Text(f"Zubereitung: {recipe['instructions']}"))
                ausgabe.controls.append(ft.Text("-" * 60))

        if not found:
            ausgabe.controls.append(ft.Text("Leider wurde kein passendes Rezept gefunden."))
        page.update()

    such_button.on_click = suche_ausfuehren

    # ---------- Button 4 ----------
    def add_recipe(e):
        ausgabe.controls.clear()
        alle_felder_ausblenden()
        name_feld.visible = True
        add_ingredient_feld.visible = True
        add_instruction_feld.visible = True
        save_button.visible = True
        page.update()

    # ---------- Validierung ----------
    def check_input(name, add_ingredient):
        if not name:
            ausgabe.controls.append(ft.Text("Der Rezeptname darf nicht leer sein!"))
            return False
        elif len(name) > 200:
            ausgabe.controls.append(ft.Text("Rezeptname darf max 200 zeichen sein!"))
            return False
        if not name.isalpha():
            ausgabe.controls.append(ft.Text("Rezeptname darf nur Buchstaben haben (auch keine Leerzeichen)"))
            return False
        for ingredient in add_ingredient:
            ingredient = ingredient.strip()
            if not ingredient:
                ausgabe.controls.append(ft.Text("eine Zutat darf nicht leer sein."))
                return False
            if len(ingredient) > 100:
                ausgabe.controls.append(ft.Text("eine Zutat darf max 100 zeichen haben!"))
                return False
            if not ingredient.isalpha():
                ausgabe.controls.append(ft.Text("Zutaten duerfen nur Buchstaben haben"))
                return False
        return True

    # ---------- Speichern ----------
    def save_recipe(e):
        ausgabe.controls.clear()
        name = name_feld.value.strip().lower()
        add_ingredient = add_ingredient_feld.value.strip().lower()
        add_instruction = add_instruction_feld.value.strip().lower()
        list_add_ingredient = [z.strip() for z in add_ingredient.split(",")]

        if not check_input(name, list_add_ingredient):
            ausgabe.controls.append(ft.Text("Es wird nicht gespeichert!"))
            page.update()
            return

        new_id = max(all_recipes.keys(), default=0) + 1
        all_recipes[new_id] = {
            "name": name,
            "ingredients": list_add_ingredient,
            "instructions": add_instruction
        }
        ausgabe.controls.append(ft.Text("Neues Rezept wurde erfolgreich gespeichert."))
        page.update()

    save_button.on_click = save_recipe

    # ---------- Button 5 ----------
    def remove_recipe_start(e):
        ausgabe.controls.clear()
        alle_felder_ausblenden()
        delete_name_feld.visible = True
        delete_button.visible = True
        page.update()

    def find_recipe_id(recipe_name):
        # KEIN ausgabe.controls.clear() hier!
        for recipe_id, recipe in all_recipes.items():
            if recipe['name'] == recipe_name:
                return recipe_id
        return None

    def remove_recipe(e):
        ausgabe.controls.clear()
        recipe_name = delete_name_feld.value.strip().lower()
        recipe_id = find_recipe_id(recipe_name)
        if recipe_id is None:
            ausgabe.controls.append(ft.Text("Rezept wurde nicht gefunden."))
        else:
            del all_recipes[recipe_id]
            ausgabe.controls.append(ft.Text("Rezept wurde erfolgreich geloescht."))
        page.update()

    delete_button.on_click = remove_recipe

    ######################################################################################
    # button 3: fleder sichtbar machen
    # ---------- Button 3, Schritt 1: nur Suchfeld zeigen ----------
    def edit_recipe_start(e):
        ausgabe.controls.clear()
        alle_felder_ausblenden()
        edit_name_feld.visible = True
        edit_suchen_button.visible = True
        page.update()

    # ---------- Button 3, Schritt 2: Rezept suchen ----------
    def edit_recipe_suchen(e):
        ausgabe.controls.clear()
        edit_name = edit_name_feld.value.strip().lower()

        for key, value in all_recipes.items():
            if value['name'] == edit_name:
                ausgabe.controls.append(ft.Text("Rezept gefunden. Bitte neue Daten eingeben."))
                # JETZT die 3 weiteren Felder sichtbar machen
                edit_new_name_feld.visible = True
                edit_ingredients_feld.visible = True
                edit_instructions_feld.visible = True
                edit_button.visible = True
                page.update()
                return  # gefunden -> fertig

        ausgabe.controls.append(ft.Text("Rezept wurde nicht gefunden."))
        page.update()

    # ---------- Button 3, Schritt 3: Rezept aktualisieren ----------
    def edit_recipe(e):
        ausgabe.controls.clear()
        edit_name = edit_name_feld.value.strip().lower()

        for key, value in all_recipes.items():
            if value['name'] == edit_name:
                name = edit_new_name_feld.value.strip().lower()
                ingredients = edit_ingredients_feld.value.strip().lower()
                instructions = edit_instructions_feld.value.strip().lower()
                list_ingredients = ingredients.split(",")

                # SICHERHEIT: Validierung VOR dem Speichern
                if not check_input(name, list_ingredients):
                    ausgabe.controls.append(ft.Text("Bearbeitung abgebrochen."))
                    page.update()
                    return

                all_recipes[key].update({
                    "name": name,
                    "ingredients": list_ingredients,
                    "instructions": instructions
                })
                ausgabe.controls.append(ft.Text("Rezept wurde erfolgreich aktualisiert."))
                page.update()
                return

        ausgabe.controls.append(ft.Text("Rezept wurde nicht gefunden."))
        page.update()

    # ---------- Buttons verbinden (main-Ebene) ----------
    edit_suchen_button.on_click = edit_recipe_suchen
    edit_button.on_click = edit_recipe
    ###############################################
    # Button 7 felder sichtbar machen
    def load_recipes_start(e):
        ausgabe.controls.clear()
        alle_felder_ausblenden()
        load_file_feld.visible = True
        load_button.visible = True
        page.update()

    ########### load_recipes
    def load_recipes(e):
        ausgabe.controls.clear()
        # input() wird durch das Flet-Textfeld ersetzt
        file_name = load_file_feld.value.strip()
        try:
            # Datei oeffnen und JSON laden
            with open(file_name, "r", encoding="utf-8") as file:
                loaded = json.load(file)  # JSON-Daten in Python umwandeln
            all_recipes.update(loaded)  # geladene Rezepte ins Dictionary einfuegen
            ausgabe.controls.append(ft.Text("Rezepte wurden geladen."))
        except FileNotFoundError:
            ausgabe.controls.append(ft.Text("Datei nicht gefunden"))
        page.update()

        # Laden-Button mit load_recipes verbinden

    load_button.on_click = load_recipes

    # ---------- Button 6: create_recipe (deine Logik, print() -> Text) ----------
    def create_recipe(e):
        ausgabe.controls.clear()
        alle_felder_ausblenden()
        # "w": Datei schreiben und erstellen, wenn nicht vorhanden
        # ensure_ascii=False, damit Umlaute erhalten bleiben
        with open("recipe.json", "w", encoding="utf-8") as file:
            json.dump(all_recipes, file, ensure_ascii=False, indent=4)
        ausgabe.controls.append(ft.Text("Rezepte wurden gespeichert."))
        page.update()

    # ---------- Menue ----------
    page.add(
        ft.Column(
            [
                ft.Button("1) Alle Rezepte anzeigen", on_click=show_all_recipes),
                ft.Button("2) Rezepte nach Zutaten finden", on_click=suche_starten),
                ft.Button("3) Rezept bearbeiten",on_click=edit_recipe_start ),
                ft.Button("4) Rezept einfuegen", on_click=add_recipe),
                ft.Button("5) Rezept loeschen", on_click=remove_recipe_start),
                ft.Button("6) Rezepte speichern", on_click=create_recipe),
                ft.Button("7) Rezepte laden",on_click=load_recipes_start),
            ]
        )
    )

    page.add(zutaten_feld)
    page.add(such_button)
    page.add(name_feld)
    page.add(add_ingredient_feld)
    page.add(add_instruction_feld)
    page.add(save_button)
    page.add(delete_name_feld)
    page.add(delete_button)
    page.add(load_file_feld)
    page.add(load_button)
    page.add(edit_name_feld)
    page.add(edit_suchen_button)
    page.add(edit_new_name_feld)
    page.add(edit_ingredients_feld)
    page.add(edit_instructions_feld)
    page.add(edit_button)
    page.add(ausgabe)



if __name__ == "__main__":
    ft.run(app)