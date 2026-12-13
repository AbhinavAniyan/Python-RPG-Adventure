
# Legends of the Forgotten Realm
# Enemy Module

import random

enemies = {
    "Goblin": {"hp": 50, "attack": 10, "xp": 20, "gold": 10},
    "Wolf": {"hp": 60, "attack": 15, "xp": 25, "gold": 15},
    "Skeleton": {"hp": 70, "attack": 18, "xp": 30, "gold": 20},
    "Orc": {"hp": 100, "attack": 25, "xp": 40, "gold": 30},
    "Troll": {"hp": 150, "attack": 30, "xp": 60, "gold": 50}
}


def create_enemy():

    enemy_name = random.choice(list(enemies.keys()))

    enemy = enemies[enemy_name].copy()

    enemy["name"] = enemy_name

    return enemy


def show_enemy(enemy):

    print("\n--- ENEMY DETAILS ---")
    print("Name:", enemy["name"])
    print("HP:", enemy["hp"])
    print("Attack:", enemy["attack"])
