
from player import Player
from shop import shop_menu

player = Player("Abhinav", "Warrior")

shop_menu(player)

print("\nRemaining Gold:", player.gold)
