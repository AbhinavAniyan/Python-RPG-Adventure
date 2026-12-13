
# Legends of the Forgotten Realm
# Leveling Module


def check_level_up(player):

    required_xp = player.level * 100

    while player.xp >= required_xp:

        if player.level >= 100:
            print("Maximum level reached!")
            player.xp = 0
            break

        player.xp -= required_xp
        player.level += 1

        player.max_hp += 20
        player.hp = player.max_hp

        player.attack += 5
        player.defense += 2
        player.max_mana += 10
        player.mana = player.max_mana

        print("\nLEVEL UP!")
        print("New Level:", player.level)
        print("HP increased!")
        print("Attack increased!")
        print("Defense increased!")
        print("Mana increased!")

        required_xp = player.level * 100


def show_level_progress(player):

    required_xp = player.level * 100

    print("\n===== LEVEL PROGRESS =====")
    print("Current Level:", player.level)
    print("Current XP:", player.xp)
    print("Required XP:", required_xp)
