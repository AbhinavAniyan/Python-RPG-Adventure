
# Legends of the Forgotten Realm
# Battle Module

import random

from enemy import create_enemy
from skills import show_skills, use_skill


def start_battle(player):

    enemy = create_enemy()

    print("\n===== BATTLE STARTED =====")
    print("Enemy:", enemy["name"])
    print("Enemy HP:", enemy["hp"])

    while player.hp > 0 and enemy["hp"] > 0:

        print("\nYour HP:", player.hp)
        print("Enemy HP:", max(0, enemy["hp"]))

        print("\n1. Attack")
        print("2. Skills")
        print("3. Defend")
        print("4. Run")

        choice = input("Choose action: ")

        if choice == "1":

            damage = player.attack
            enemy["hp"] -= damage
            print("You dealt", damage, "damage!")

        elif choice == "2":

            show_skills(player)

            skill_name = input("Enter skill name: ")

            use_skill(player, enemy, skill_name)

        elif choice == "3":

            print("You defended!")
            damage = max(0, enemy["attack"] // 2)
            player.hp -= damage
            print("Enemy dealt", damage, "damage!")

            continue

        elif choice == "4":

            print("You escaped from battle!")
            return

        else:

            print("Invalid choice!")
            continue

        if enemy["hp"] <= 0:
            break

        damage = max(0, enemy["attack"] - player.defense)
        player.hp -= damage

        print(enemy["name"], "attacked you!")
        print("Damage received:", damage)

    if player.hp <= 0:

        player.hp = 0
        print("\nGame Over! You were defeated.")

    else:

        print("\nVictory! Enemy defeated!")
        player.xp += enemy["xp"]
        player.gold += enemy["gold"]
        player.enemies_defeated += 1

        print("XP gained:", enemy["xp"])
        print("Gold earned:", enemy["gold"])
