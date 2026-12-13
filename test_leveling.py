
from player import Player
from leveling import check_level_up, show_level_progress

player = Player("Abhinav", "Warrior")

player.xp = 150

check_level_up(player)

show_level_progress(player)

player.show_stats()
