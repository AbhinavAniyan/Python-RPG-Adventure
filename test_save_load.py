
from player import Player
from save_load import save_game, load_game

player = Player("Abhinav", "Warrior")

player.level = 5
player.gold = 500
player.xp = 200

save_game(player)

loaded_player = load_game()

if loaded_player is not None:
    loaded_player.show_stats()
