
# Legends of the Forgotten Realm
# Inventory Module


def add_item(player, item):

    player.inventory.append(item)

    print(item["name"], "added to inventory!")


def remove_item(player, item_name):

    for item in player.inventory:

        if item["name"] == item_name:
            player.inventory.remove(item)
            print(item_name, "removed from inventory!")
            return

    print("Item not found!")


def show_inventory(player):

    print("\n===== PLAYER INVENTORY =====")

    if len(player.inventory) == 0:
        print("Inventory is empty!")

    else:
        for item in player.inventory:
            print(item["name"], "-", item["rarity"])

    print("\n===== POTIONS =====")

    if len(player.potions) == 0:
        print("No potions available!")

    else:
        for potion in player.potions:
            print(potion)

