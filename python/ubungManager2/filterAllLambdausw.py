######################################
# lambada mini funcion ohne namen und ohne return
# def verdopple(x):
#     return x * 2
# verdopple = lambda x: x * 2
# print(verdopple(2),)
#
# add = lambda a , b: a + b
# print(add(5,4))
#
# ist_gerade = lambda n: n % 2 == 0
# print(ist_gerade(8)) # TRUE
#
# laenge = lambda text: len(text)
# print(laenge("pizza")) # 5
#
#
# ##################################
# # # verschachelte for schleife
# for i in range(1,11):
#     print(i)
#     for j in range(1,11):
#         print(i * j ,end=" ")
# ######################################
# zutaten = ["mehl", "tomaten", "kaese" , "salat"]
# #NACH Laenge sortieren : key sagt m wonach sortieren
# print(sorted(zutaten, key=lambda z: len(z))) # ['mehl', 'salat', 'kaese', 'tomaten']
# # Längstes Wort finden
# print(max(zutaten, key=lambda z: len(z))) # tomaten
#
# #filter(funktion, liste)
# # behält nur die Elemente, bei denen die Funktion True zurückgibt.
# zahlen = [1, 2, 3, 4, 5, 6, 7, 8]
#
# gerade = filter(lambda n: n % 2 == 0, zahlen)
# print(list(gerade))   # [2, 4, 6, 8]
# # Nur Wörter mit mehr als 4 Buchstaben
# woerter = ["pizza", "pasta", "salat", "brot", "suppe"]
# print(list(filter(lambda e: len(e) > 4, woerter)))#['pizza', 'pasta', 'salat', 'suppe']
#
# # nur woerter die mit "p" beginnen
# print(list(filter(lambda w: w.startswith("p"), woerter)))# ['pizza', 'pasta']
#
# print([n for n in zahlen if n % 2 == 1])#[1, 3, 5, 7] List Comprehension
# # all() und any()
# #all(...) ist True, wenn alle Elemente wahr sind.
# #any(...) ist True, wenn mindestens eines wahr ist.
# print(all([True,True,True])) # True
# print(all([True,False,True])) # false
# print(any([False, False, True])) # True
# print(any([False, False])) # false
# zahlen = [2, 4, 6, 8]
# print(all(n % 2 == 0 for n in zahlen)) # True: alle gerade
# print(any(n > 7 for n in zahlen))  # True: mindestens eine über 7
# print(all(n > 3 for n in zahlen)) # False: die 2 ist nicht größer als 3
#
# vorhanden = ['mehl', 'tomaten', 'kaese']
# pizza = ['mehl', 'tomaten', 'kaese']
# print(all(z in vorhanden for z in pizza)) # True

# preise = {'pizza': 9, 'salat':6,' pasta':8, 'suppe':4}
# print(preise.keys())#(['pizza', 'salat', ' pasta', 'suppe'])
# print(preise.values())#([9, 6, 8, 4])
# print(preise.items())#([('pizza', 9), ('salat', 6), (' pasta', 8), ('suppe', 4)])
#
# zahlen =  [1,2,3,4]
# print(list(map(lambda e: e * 2, zahlen))) #[2, 4, 6, 8]
# print(list(map(lambda e: e ** 2, zahlen))) #[1, 4, 9, 16]
#
# woerter = ["pizza", "pasta", "salat"]
# print(list(map(str.upper, woerter)))
# print(list(map(lambda w: w.capitalize(), woerter)))# capitalize() macht erste buchtabe gross

namen = ["pizza", "salat", "pasta"]
preise = [9, 6, 8]
#zip(): Listen paarweise verbinden
#print(list(zip(namen, preise)))#[('pizza', 9), ('salat', 6), ('pasta', 8)]

#for name, preise in zip(namen,preise):
    #print(f"{name}: {preise} Euro")
#print(dict(zip(namen,preise)))

#enumerate(): Zähler beim Durchlaufen
# zutaten = ["mehl", "tomaten", "kaese"]
# for i ,zutat in enumerate(zutaten, start=1):
#     print(i  ,zutat)

zutaten = ["mehl", "tomaten", "kaese"]
print(" - ".join(zutaten))    # mehl - tomaten - kaese
print(" * ".join(zutaten))
print("\n".join(zutaten))
print(zutaten  , end= "")
