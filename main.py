
# Legends of the Forgotten Realm
# Main Game File

from player import Player
from battle import start_battle
from shop import shop_menu
from inventory import show_inventory
from save_load import save_game, load_game


def create_character():

    name = input("\nEnter your character name: ")

    print("\nChoose your class:")
    print("1. Warrior")
    print("2. Mage")
    print("3. Archer")
    print("4. Assassin")

    choice = input("Enter choice: ")

    classes = {
        "1": "Warrior",
        "2": "Mage",
        "3": "Archer",
        "4": "Assassin"
    }

    if choice in classes:
        player = Player(name, classes[choice])
        print("\nCharacter created successfully!")
        return player

    print("Invalid class!")
    return None


def game_menu(player):

    while player.hp > 0:

        print("\n===== GAME MENU =====")
        print("1. Explore / Battle")
        print("2. Shop")
        print("3. Inventory")
        print("4. View Stats")
        print("5. Save Game")
        print("6. Exit to Main Menu")

        choice = input("Choose option: ")

        if choice == "1":
            start_battle(player)

        elif choice == "2":
            shop_menu(player)

        elif choice == "3":
            show_inventory(player)

        elif choice == "4":
            player.show_stats()

        elif choice == "5":
            save_game(player)

        elif choice == "6":
            break

        else:
            print("Invalid choice!")

    if player.hp <= 0:
        print("\nGAME OVER!")


def instructions():

    print("\n===== GAME INSTRUCTIONS =====")
    print("1. Create your character.")
    print("2. Explore and fight enemies.")
    print("3. Earn XP and gold.")
    print("4. Buy weapons, armor and potions.")
    print("5. Level up and defeat bosses.")
    print("6. Save your game progress.")


def main():

    while True:

        print("\n================================")
        print(" LEGENDS OF THE FORGOTTEN REALM")
        print("================================")
        print("1. New Game")
        print("2. Continue")
        print("3. Instructions")
        print("4. Exit")

        choice = input("\nChoose option: ")

        if choice == "1":

            player = create_character()

            if player is not None:
                game_menu(player)

        elif choice == "2":

            player = load_game()

            if player is not None:
                game_menu(player)

        elif choice == "3":
            instructions()

        elif choice == "4":
            print("Thanks for playing!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
