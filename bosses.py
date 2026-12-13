import random


bosses = {
    "Goblin King": {
        "hp": 300, "attack": 35, "xp": 200, "gold": 150
    },
    "Forest Guardian": {
        "hp": 450, "attack": 45, "xp": 300, "gold": 200
    },
    "Ancient Golem": {
        "hp": 600, "attack": 55, "xp": 400, "gold": 250
    },
    "Vampire Lord": {
        "hp": 750, "attack": 65, "xp": 500, "gold": 300
    },
    "Dragon Rider": {
        "hp": 900, "attack": 75, "xp": 600, "gold": 350
    },
    "Demon General": {
        "hp": 1100, "attack": 85, "xp": 700, "gold": 400
    },
    "Ice Titan": {
        "hp": 1300, "attack": 95, "xp": 800, "gold": 450
    },
    "Shadow Emperor": {
        "hp": 1500, "attack": 110, "xp": 900, "gold": 500
    },
    "Celestial Dragon": {
        "hp": 1800, "attack": 125, "xp": 1000, "gold": 600
    },
    "Ancient Demon King": {
        "hp": 2500, "attack": 150, "xp": 1500, "gold": 1000
    }
}


def create_boss(boss_name):

    if boss_name in bosses:
        boss = bosses[boss_name].copy()
        boss["name"] = boss_name
        boss["turn"] = 0
        return boss

    print("Boss not found!")
    return None


def boss_attack(boss):

    boss["turn"] += 1

    if boss["turn"] % 3 == 0:
        damage = boss["attack"] * 2
        print("\n", boss["name"], "used SPECIAL ATTACK!")
    else:
        damage = boss["attack"]
        print("\n", boss["name"], "attacked!")

    print("Boss damage:", damage)

    return damage


def show_boss(boss):

    print("\n===== BOSS DETAILS =====")
    print("Name:", boss["name"])
    print("HP:", boss["hp"])
    print("Attack:", boss["attack"])
