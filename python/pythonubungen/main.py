def main():
   # for i in range(1,11):
   #  print()
   #  for j in range(1,11):
   #        print(i * j ,end=" ")
   #
  # user_input = input("gib zutaten mit comma getrent")
   #raw_ingredient = [z.strip().lower() for z in user_input.split(",")]#listencomprehensiv

   #print(raw_ingredient)
   #text = " das ist ein Satz"
   #print(text.split())

   # 2. Anderes Trennzeichen
  # datum = "07.10.2026"
  # print(datum.split("."))
   # ['07', '10', '2026']

   # 3. Mit Strichpunkt
   #daten = "Daniel;25;Wien"
   #print(daten.split(";"))
   # ['Daniel', '25', 'Wien']

   #zutaten = ["Mehl", "Zucker", "Eier"]
   #print(", ".join(zutaten))

   # 4. maxsplit: nur begrenzt oft trennen
   #text = "a-b-c-d"
   #print(text.split("-", 2))
   # ['a', 'b-c-d']

   #zutaten = ["Mehl Zucker Eier"]

   #print(", ".join(zutaten))  # Mehl, Zucker, Eier
   #print("-".join(zutaten))  # Mehl-Zucker-Eier
   #print(" ".join(zutaten))  # Mehl Zucker Eier
   #print("".join(zutaten))  # MehlZuckerEier
   #print(" ; ".join(zutaten))
   # Mehl, Zucker, Eier

# all_recipes = {
#     "pizza": {
#         "ingredients": ["mehl", "tomaten", "kaese"],
#         "instructions": "Teig herstellen und Pizza backen."
#     },
#     "salat": {
#         "ingredients": ["salat", "tomaten", "gurke"],
#         "instructions": "Zutaten schneiden und mischen."
#     },
#     "pasta": {
#         "ingredients": ["nudeln", "tomatensauce", "kaese"],
#         "instructions": "Nudeln kochen und mit Sauce vermischen."
#     }
# }

# for key, value in all_recipes.items():
#     print(key.upper())
#     print("zutaten:")
#
#     for ingredient in value["ingredients"]:
#         print(ingredient)
#     print({value["instructions"]})

#zutaten_liste = ["Mehl", "Zucker", "Eier"]
#for zutat in zutaten_liste:
   # print(zutat)
   # text = "Mehl,Zucker,Eier"
   # teile = text.split(",")
   # print(teile)
   #
   # zutaten = ["Mehl", "Zucker", "Eier"]
   # print(";".join(zutaten))  # Mehl-Zucker-Eier


    #zahlen = [5,2,9.1]
   # print(sorted(zahlen))
   # print(sorted(zahlen, reverse=True))


   #preise = {"apfel": 1.2, "brot": 2.5, "milch": 1.8}
   #print(sorted(preise))
   #print(sorted(preise.values()))

   #zahlen = [5, 2, 9, 1]
   #zahlen.sort(reverse=True)  # verändert die Liste selbst, gibt None zurück
   #print(zahlen)  # [1, 2, 5, 9]

   #alter = 25
   #print("Ich bin " + str(alter) + " Jahre alt")  # Ich bin 25 Jahre alt
   #text = " hallo welt"
   #print(text.replace("welt", "python"))
   #satz = "python macht spaß"
   #print(satz.title())#title() macht erste buchstabe jedes wort in gorss geschrieben
   #print(satz.startswith("macht"))#pruft ob die satzt mit wort in klame anfangt unf ergibt ture oder false zuruck
   #print(satz.find("macht"))#7 position
   #print(satz.count("a"))# 2 mal ist a drinen

   #=================================================================
   #  lambda
   #==============================================================
   # normale funktion
   # def verdoppel(x):
   #     return x * 2
   #
   # # dasselbe als lambda
   # verdoppel = lambda x: x * 2
   # print(verdoppel(5))
   #
   # addiere = lambda a, b: a + b
   # print(addiere(3,4))
   #
   # ist_gerade = lambda x: x % 2 == 0
   # print(ist_gerade(4))
   # print(ist_gerade(7))
   #
   # noten = [("Daniel", 2), ("Anna", 1), ("Peter", 3)]
   # print(sorted(noten, key=lambda x: x[1]))

   #=====================================================
   # filter # behält nur die Elemente, bei denen die Funktion True zurückgibt.
   #====================================================
   #zahlen = [1, 2, 3, 4, 5, 6, 7, 8]

   # Nur gerade Zahlen
   #gerade = list(filter(lambda x: x % 2 == 0, zahlen))
   #print(gerade)  # [2, 4, 6, 8]

   #gross = list(filter(lambda x: x > 3, zahlen))
   #print(gross)

   #noten = {"Daniel": 2, "Anna": 1, "peter": 3, "lista": 4}
   #gut = dict(filter(lambda e: e[1] < 3, noten.items()))
   #print(gut)

   #==============================================================================
   # all()
   #===========================================================================
   #print(all([True, True, True]))# es soll alle element true sein bis true ausgibt
   noten = [2, 1, 3, 2]
   print(all(n <= 4 for n in noten))


if __name__ == "__main__":
    main()
