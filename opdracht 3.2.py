menu = {
    "Basic Burger": 3.99,
    "Cheese Burger": 3.99,
    "Friet": 2.99,
    "Nuggets 9": 3.99,
    "Milkshake": 2.99
}
bestelling = []
i = 0
import time

def home():
    time.sleep(.6)
    print("""
    ----------------
    1 - toon het menu
    2 - doe een bestelling
    3 - rond de bestelling af
    ----------------
    """)

def bestellen():
    print("Wat wilt u bestellen?")
    b = input()
    match b:
         case "Basic Burger":
             print("Basic Burger 3,99 toegevoegd")
             bestelling.append("Basic Burger")
         case "Cheese Burger":
             print("Cheese Burger 3,99 toegevoegd")
             bestelling.append("Cheese Burger")
         case "Friet":
             print("Friet 2,99 toegevoegd")
             bestelling.append("Friet")
         case "Nuggets 9":
             print("Nuggets 9 3,99 toegevoegd")
             bestelling.append("Nuggets 9")
         case "Milkshake":
             print("Milkshake 2,99 toegevoegd")
             bestelling.append("Milkshake")
         case _:
             print("Ongeldige item")

def check():
    global i
    a = input()
    match a:
        case "1":
            print("----------------")
            for item in menu:
                print(item, menu[item])
                print("----------------")
        case "2":
               bestellen()
        case "3":
            if bestelling:
                print("Bestelling afronden, gekozen items:")
                for be in bestelling:
                    print(be)
                i = 1
            else:
                print("Geen item gekozen")

print("Welkom bij Tobias-burger")

while i == 0:
    home()
    check()
    