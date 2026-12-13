
# Legends of the Forgotten Realm
# Save and Load Module

import json


def save_game(player):

    player_data = {
        "name": player.name,
        "character_class": player.character_class,
        "level": player.level,
        "xp": player.xp,
        "hp": player.hp,
        "max_hp": player.max_hp,
        "mana": player.mana,
        "max_mana": player.max_mana,
        "attack": player.attack,
        "defense": player.defense,
        "gold": player.gold,
        "inventory": player.inventory,
        "potions": player.potions,
        "enemies_defeated": player.enemies_defeated,
        "bosses_defeated": player.bosses_defeated
    }

    try:
        with open("save_game.json", "w") as file:
            json.dump(player_data, file, indent=4)

        print("Game saved successfully!")

    except Exception as error:
        print("Error saving game:", error)


def load_game():

    try:
        with open("save_game.json", "r") as file:
            player_data = json.load(file)

        from player import Player

        player = Player(
            player_data["name"],
            player_data["character_class"]
        )

        for key, value in player_data.items():
            setattr(player, key, value)

        print("Game loaded successfully!")
        return player

    except FileNotFoundError:
        print("No saved game found!")

    except Exception as error:
        print("Error loading game:", error)

    return None
