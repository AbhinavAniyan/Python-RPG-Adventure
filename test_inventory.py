
from player import Player
from inventory import add_item, show_inventory, remove_item

player = Player("Abhinav", "Warrior")

sword = {
    "name": "Iron Sword",
    "rarity": "Common"
}

add_item(player, sword)

player.potions.append("Health Potion")

show_inventory(player)

remove_item(player, "Iron Sword")

show_inventory(player)
