'''
COLORS.PY: Color module

__author__  = "Namn Efternamn"
__version__ = "1.0.0"
__email__   = "namn.efternamn@elev.ga.dbgy.se"
'''

class bcolors:
    PURPLE = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    DEFAULT = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

import os
os.system('cls')


# <!-- 1. Gör en lista med namn och skriv ut listan med for-loop -->
mylist = ["Philip", "Sion", "Didi"]
for i in range(1):
    print(mylist)


# <!-- 2. Ändra ett namn (t.ex. names[0] = "Anne Onym" ändrar första namnet) -->
mylist[2] = "Mattias"
for i in range(1):
    print(mylist)


# <!-- 3. Använd samma lista och ändra så programmet sparar ett nytt namn med append() och sedan skriver ut nya listan -->
print("Vill du lägga till ett nytt namn?")
answer = input("Ja, Nej?: ")

while True:
    if answer.lower() == "ja":
        print("Vad för namn vill du lägga till?")
        new = input("Nytt namn: ")
        mylist.append(new)
        print(mylist)
        print("Vill du lägga till ett till namn?")
        answer2 = input("Ja, Nej?: ")
        if answer2.lower() == "ja":
            continue
        elif answer2.lower() == "nej":
            print("Behåller listan som det är")
            break
    elif answer.lower() == "nej":
        print("Behåller listan som det är")
        break

# <!-- 4. Låt programmet skriva ut antal namn som finns i listan med len() -->
print(f"Det finns nu {len(mylist)} namn i listan")

# <!-- 5. Prova vad som händer när man tar bort ett namn med pop() -->
print("Vill du ta bort ett namn?")
answer3 = input("")

while True:
    if answer3.lower() == "ja":
        print("Tar bort ett namn")
        mylist.pop(1)
        print(mylist)

        print("Vill du ta bort ett namn till?")
        answer4 = input("")
        if answer4.lower() == "ja":
            print("Tar bort ett namn")
            mylist.pop(1)
            print(mylist)
            continue
        elif answer4.lower() == "nej":
            print("Behåller listan som den är")
            break
    elif answer3.lower() == "nej":
        print("Behåller listan som den är")
        break

# <!-- 6. Använd samma lista och skapa en while-loop som låter folk skriva in hur många namn som helst -->
print("Vill du lägga till ett nytt namn?")
answer5 = input("Ja, Nej?: ")

while True:
    if answer5.lower() == "ja":
        print("Vad för namn vill du lägga till?")
        answers6 = input("Nytt namn: ")
        mylist.append(new)
        print(mylist)
        print("Vill du lägga till ett till namn?")
        answer7 = input("Ja, Nej?: ")
        if answer7.lower() == "ja":
            continue
        elif answer7.lower() == "nej":
            print("Behåller listan som det är")
            break
    elif answer5.lower() == "nej":
        print("Behåller listan som det är")
        break

# <!-- 7. Lägg till möjligheten att ta bort ett namn med funktionen pop() -->
print("Vill du ta bort ett namn?")
answer7 = input("")

while True:
    if answer7.lower() == "ja":
        print("Tar bort ett namn")
        mylist.pop(1)
        print(mylist)

        print("Vill du ta bort ett namn till?")
        answer8 = input("")
        if answer8.lower() == "ja":
            print("Tar bort ett namn")
            mylist.pop(1)
            print(mylist)
            continue
        elif answer8.lower() == "nej":
            print("Behåller listan som den är")
            break
    elif answer7.lower() == "nej":
        print("Behåller listan som den är")
        break


# <!-- 8. EXTRA: Titta på funktionen remove() -->