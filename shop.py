
# Legends of the Forgotten Realm
# Shop Module

from weapons import weapons
from armor import armors
from potions import potions


def show_shop():

    print("\n===== GAME SHOP =====")
    print("1. Weapons")
    print("2. Armor")
    print("3. Potions")
    print("4. Exit")


def buy_weapon(player):

    print("\n===== WEAPONS =====")

    for weapon in weapons:
        print(
            weapon["name"],
            "| Price:", weapon["price"],
            "| Level:", weapon["level"]
        )

    name = input("\nEnter weapon name: ")

    for weapon in weapons:

        if weapon["name"].lower() == name.lower():

            if player.level < weapon["level"]:
                print("Your level is too low!")
                return

            if player.gold >= weapon["price"]:
                player.gold -= weapon["price"]
                player.inventory.append(weapon.copy())
                print("Weapon purchased!")

            else:
                print("Not enough gold!")

            return

    print("Weapon not found!")


def buy_armor(player):

    print("\n===== ARMOR =====")

    for armor in armors:
        print(armor["name"], "| Price:", armor["price"])

    name = input("\nEnter armor name: ")

    for armor in armors:

        if armor["name"].lower() == name.lower():

            if player.gold >= armor["price"]:
                player.gold -= armor["price"]
                player.inventory.append(armor.copy())
                print("Armor purchased!")

            else:
                print("Not enough gold!")

            return

    print("Armor not found!")


def buy_potion(player):

    print("\n===== POTIONS =====")

    for name, details in potions.items():
        print(name, "| Price:", details["price"])

    name = input("\nEnter potion name: ")

    if name in potions:

        price = potions[name]["price"]

        if player.gold >= price:
            player.gold -= price
            player.potions.append(name)
            print("Potion purchased!")

        else:
            print("Not enough gold!")

    else:
        print("Potion not found!")


def shop_menu(player):

    while True:

        show_shop()

        choice = input("Choose option: ")

        if choice == "1":
            buy_weapon(player)

        elif choice == "2":
            buy_armor(player)

        elif choice == "3":
            buy_potion(player)

        elif choice == "4":
            print("Leaving shop...")
            break

        else:
            print("Invalid choice!")
