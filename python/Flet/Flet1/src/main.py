import flet as ft
#from flet.controls.border_radius import horizontal

def main(page: ft.Page):
    counter = ft.Text("0", size=50, data=0)
    #Text schreiben
    #text = ft.Text(value="Hello world!",color="red")
    #page.controls.append(text)
    #page.update()

    #button erstellen
    # def button_click():
    #     page.add(ft.Text("Button wurde geklickt!"))
    # #page.add(ft.ElevatedButton("klick mich",on_click=button_click))
    # page.add(ft.Button(content="klick mich", on_click=button_click))

    #input erstllen
    # input_field = ft.TextField(label= "Ihr Name")
    #
    # def submit(e):
    #     page.add(ft.Text(f"Hallo: {input_field.value}"))
    # page.add(input_field,ft.Button("Absenden",on_click=submit))
    # def increment_click(e: ft.Event[ft.FloatingActionButton]):
    #     counter.data += 1
    #     counter.value = str(counter.data)

    ##################
    # checkboxen:
    # Checkbox erstellen

    # def checkbox_changed(e):
    #     output_text.value = (
    #         f"Du liest jetzt mehr Bücher: {todo_check.value}."
    #     )
    #     page.update()
    #
    #
    # output_text = ft.Text("")
    # todo_check = ft.Checkbox(
    #     label="ToDo: Mehr Bücher lesen!",
    #     value=False,on_change=checkbox_changed
    # )
    # page.add(todo_check, output_text)

    #########################################################################
    #Dropdowns:
    # def button_clicked(e):
    #      output_text.value = f"Dropdown value is:{color_dropdown.value}"
    #      page.update()
    # output_text = ft.Text()
    #
    # submit_btn = ft.Button("Submit",on_click=button_clicked)
    # color_dropdown = ft.Dropdown(
    #     width=100,
    #     options=[
    #             ft.dropdown.Option("Red"),
    #             ft.dropdown.Option("green"),
    #             ft.dropdown.Option("blue"),
    #     ],
    #  )
    # page.add(color_dropdown,submit_btn,output_text)

    ##################################################################
    #layouts:
    # page.title = "ListView Beispiel"
    #
    # #scrollbare Liste erstellen
    # list_view = ft.ListView(
    #     spacing=10,
    #     padding=10,
    #     expand=True # nimmt die verfuegbare Hoehe ein,wichtig fuer Scrollen
    # )
    #
    # #Elemente hinzufuegen
    # for i in range(20):
    #     list_view.controls.append(
    #         ft.Container(
    #             content=ft.Text(f"Eintrag{i + 1}"),
    #             padding=10,
    #             border=ft.Border.all(1,ft.Colors.BLUE),
    #         )
    #     )
    # # Liste der Seite hinzufuegen
    # page.add(list_view)
    ############################################################################
    # Columuns:
    # page.add(
    #     ft.Column(
    #         [
    #             ft.Text("Oben"),
    #             ft.Text("Mitte"),
    #             ft.Text("Unten"),
    #         ],
    #         alignment=ft.MainAxisAlignment.CENTER,#vertikale Ausrichtung
    #         horizontal_alignment = ft.CrossAxisAlignment.CENTER,#Horizonatale
    #         spacing = 10 # abstand zwischen Elementen
    #     )
    # )
    ###############################################################################################
    #Row
    # page.add(
    #     ft.Row(
    #         [
    #             ft.Text("Links"),
    #             ft.Text("Mitte"),
    #             ft.Text("Rechtes"),
    #
    #         ],
    #         alignment= ft.MainAxisAlignment.SPACE_BETWEEN,# Elemente gleichmaessig verteilen
    #         vertical_alignment= ft.CrossAxisAlignment.CENTER,# vertikal zentriert
    #         spacing = 20 # zusaetzlische Abstand
    #     )
    #
    # )
    ####################################################################################
    # Container:
    # page.add(
    #     ft.Container(
    #         content = ft.Text("In einem Container"),
    #         padding = 20,
    #         margin = 20,
    #         bgcolor= ft.Colors.AMBER,
    #         alignment = ft.Alignment.CENTER
    #     )
    # )
    # kleine test asu alles zusammen
    page.add(
        ft.Container(
            padding=10,
            border=ft.Border.all(2, ft.Colors.BLACK),
            content=ft.Column(
                [
                    ft.Text("Header",size=20),
                    ft.Row(
                        [
                            ft.Container(
                                content= ft.Column([ft.Text("Linke 1"), ft.Text("Linke 2")],spacing=5),
                                padding= 10,
                                border= ft.Border.all(2, ft.Colors.BLUE),
                                width= 100
                            ),
                            ft.Container(
                                content= ft.Column([ft.Text("Rechts 1"),ft.Text("Rechts 2")], spacing=5),
                                padding=10,
                                border= ft.Border.all(2, ft.Colors.ORANGE),
                                expand=True
                            )
                        ],
                         spacing=10
                    ),
                    ft.Text("Footer", size=12)
                ],
                spacing=10
            )
        )
    )

    ##############################################################
    # Wird aufgerufen, wenn der Plus-Button geklickt wird
    def increment_click(e):
        counter.data += 1
        counter.value = str(counter.data)
        page.update()

    page.floating_action_button = ft.FloatingActionButton(
        icon=ft.Icons.ADD, key="increment", on_click=increment_click
    )


    page.add(
        ft.SafeArea(
            expand=True,
            content=ft.Container(
                content=counter,
                alignment=ft.Alignment.CENTER,
            ),
        )
    )


if __name__ == "__main__":
    ft.run(main)
