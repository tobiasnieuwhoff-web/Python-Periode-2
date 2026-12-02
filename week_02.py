player_name = input("Wat je is naam?")
player_gold = 100
inventory = []

shop = ["Sword", "Shield", "Potion", "Bow"]
print ("Currently for sale:")
for a in shop:
    print(a)

i = 0
import time

while i == 0:
    time.sleep(.6)
    print (f"""
    === Fantasy Item Shop ===

    1. Buy Sword (50 gold)
    2. Buy Shield (40 gold)
    3. Buy Potion (20 gold)
    4. Buy Bow (60 gold)
    5. View Inventory
    6. Exit Shop
    7. Sell

    You have {player_gold} gold
    What would you like to do?

    """)

    a = input()

    match a:
        case "1":
            if "Sword" in inventory:
                print("You already have a Sword")
                continue
            else:
                if player_gold >= 50:
                    inventory.append("Sword")
                    player_gold -= 50
                    print("Sword bought")
                    print (f"Remaining gold: {player_gold}")
                else:
                    print("Not enough gold")
        case "2":
            if "Shield" in inventory:
                print("You already have a Shield")
                continue
            else:                
                if player_gold >= 40:
                    inventory.append("Shield")
                    player_gold -= 40
                    print("Shield bought")            
                    print (f"Remaining gold: {player_gold}")
                else:
                    print("Not enough gold")
        case "3":
            print("Hoeveel?")
            hoeveel = int(input())
            if player_gold >= (20 * hoeveel) and hoeveel > 0:
                for x in range(0, hoeveel):                
                    inventory.append("Potion")
                    player_gold -= 20
                print("Potion bought")            
                print (f"Remaining gold: {player_gold}")
            else:
                print("Not enough gold")
        case "4":
            if "Bow" in inventory:
                print("You already have a Bow")
                continue
            else:
                if player_gold >= 60:
                    inventory.append("Bow")
                    player_gold -= 60
                    print("Bow bought")            
                    print (f"Remaining gold: {player_gold}")
                else:
                    print("Not enough gold")
        case "5":
            if not inventory:
                print("Your inventory is empty!")
                continue
            else:
                print ("You currently have:")
                for a in inventory:
                    print (a)
        case "6":
            print ("Goodbye.")
            print (f"You have {player_gold} gold.")
            i = 1
        case "7":
            if not inventory:
                print("You have nothing to sell.")
            else:
                p = 0
                print("Sell:")
                for a in inventory:
                    print (f"{p}. {a} ")
                    p += 1
                b = int(input())
                if b >= 0 and b < p:
                    sold_item = inventory[b]
                    print(f"{sold_item} sold!")
                    inventory.remove(sold_item)
                    match sold_item:
                        case "Sword":
                            player_gold += 25
                        case "Shield":
                            player_gold += 20
                        case "Potion":
                            player_gold += 10
                        case "Bow":
                            player_gold += 30
                    print(f"You currently have {player_gold} gold.")
                else:
                    print("Invalid Input")
                    continue
        case _:
            print ("Ongeldige input")