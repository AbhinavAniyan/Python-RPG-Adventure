
# Legends of the Forgotten Realm
# Skills Module

skills = {
    "Warrior": {
        "Power Strike": {"damage": 50, "mana": 15},
        "Shield Bash": {"damage": 30, "mana": 10}
    },

    "Mage": {
        "Fireball": {"damage": 70, "mana": 25},
        "Ice Blast": {"damage": 60, "mana": 20}
    },

    "Archer": {
        "Arrow Rain": {"damage": 55, "mana": 20},
        "Quick Shot": {"damage": 35, "mana": 10}
    },

    "Assassin": {
        "Shadow Strike": {"damage": 80, "mana": 30},
        "Poison Attack": {"damage": 45, "mana": 15}
    }
}


def show_skills(player):

    print("\n===== YOUR SKILLS =====")

    class_skills = skills[player.character_class]

    for name, details in class_skills.items():
        print(name, "| Damage:", details["damage"],
              "| Mana:", details["mana"])


def use_skill(player, enemy, skill_name):

    class_skills = skills[player.character_class]

    if skill_name not in class_skills:
        print("Invalid skill!")
        return

    skill = class_skills[skill_name]

    if player.mana < skill["mana"]:
        print("Not enough mana!")
        return

    player.mana -= skill["mana"]
    enemy["hp"] -= skill["damage"]

    print(skill_name, "used!")
    print("Damage dealt:", skill["damage"])
    print("Enemy HP:", max(0, enemy["hp"]))
