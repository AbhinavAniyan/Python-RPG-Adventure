
# Legends of the Forgotten Realm
# Potions Module

potions = {
    "Small Health Potion": {"type": "health", "value": 30, "price": 20},
    "Medium Health Potion": {"type": "health", "value": 60, "price": 40},
    "Large Health Potion": {"type": "health", "value": 100, "price": 70},
    "Super Health Potion": {"type": "health", "value": 150, "price": 100},

    "Small Mana Potion": {"type": "mana", "value": 30, "price": 20},
    "Medium Mana Potion": {"type": "mana", "value": 60, "price": 40},
    "Large Mana Potion": {"type": "mana", "value": 100, "price": 70},
    "Super Mana Potion": {"type": "mana", "value": 150, "price": 100},

    "Healing Mix": {"type": "mixed", "value": 50, "price": 80},
    "Power Mix": {"type": "mixed", "value": 100, "price": 120},

    "Attack Boost": {"type": "attack", "value": 10, "price": 60},
    "Strong Attack Boost": {"type": "attack", "value": 20, "price": 100},

    "Defense Boost": {"type": "defense", "value": 10, "price": 60},
    "Speed Boost": {"type": "speed", "value": 15, "price": 80},
    "Critical Boost": {"type": "critical", "value": 20, "price": 100}
}


def show_potions():

    print("\n===== POTION SHOP =====")

    for name, details in potions.items():
        print(name, "|", details["type"],
              "| Value:", details["value"],
              "| Price:", details["price"])


def use_potion(player, potion_name):

    if potion_name not in potions:
        print("Potion not found!")
        return

    potion = potions[potion_name]

    if potion["type"] == "health":
        player.hp = min(player.max_hp, player.hp + potion["value"])
        print("Health restored!")

    elif potion["type"] == "mana":
        player.mana = min(player.max_mana, player.mana + potion["value"])
        print("Mana restored!")

    elif potion["type"] == "mixed":
        player.hp = min(player.max_hp, player.hp + potion["value"])
        player.mana = min(player.max_mana, player.mana + potion["value"])
        print("Health and Mana restored!")

    else:
        print("Buff potion activated!")
        print("Buff:", potion["type"])
        print("Bonus:", potion["value"])
        print("Duration: 3 turns")
