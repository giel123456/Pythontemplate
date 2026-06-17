import random
# kiest een willekeurig woord.
woorden = ["python", "computer", "scherm", "programma", "muis", "toetsenbord"]

def kies_woord():
    return random.choice(woorden)
# met deze functie speel je als het ware het spel, als je een letter raadt wordt die letter ingevuld op een __, en hiermee worden ook de juiste aantal strepen weergegeven door de for loop.
def toon_woord(woord, geraden):
    weergave = ""
    for letter in woord:
        if letter in geraden:
            weergave = weergave + letter + " "
        else:
            weergave = weergave + "_ "
    print("Woord: " + weergave)
# met deze functie wordt letter voor letter gechecked of het woord klopt. 
def check_gewonnen(woord, geraden):
    for letter in woord:
        if letter not in geraden:
            return False
    return True
# hier hebben we variabelen gemaakt
woord = kies_woord()
geraden = []
fouten = 0
max_fouten = 6

print("Welkom bij Galgje!")
# met deze loop worden de fouten weergegeven, en worden geraden letters weergegeven. 
while fouten < max_fouten:
    print("")
    toon_woord(woord, geraden)
    print("Fouten: " + str(fouten) + "/" + str(max_fouten))
    print("Geraden letters: " + str(geraden))

    gok = input("Raad een letter: ")
# 
    if gok in woord:
        geraden.append(gok)
        print("Goed!")
    else:
        fouten = fouten + 1
        print("Fout!")

    if check_gewonnen(woord, geraden):
        print("Je hebt gewonnen! Het woord was: " + woord)
        break

if fouten == max_fouten:
    print("Game over! Het woord was: " + woord)

    
        

        
    

    
    