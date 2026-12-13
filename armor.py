
# Legends of the Forgotten Realm
# Armor Module

armors = [
    {"name": "Leather Armor", "rarity": "Common", "defense": 5, "hp": 10, "mana": 0, "price": 30},
    {"name": "Wooden Armor", "rarity": "Common", "defense": 8, "hp": 15, "mana": 0, "price": 50},
    {"name": "Iron Armor", "rarity": "Uncommon", "defense": 15, "hp": 20, "mana": 0, "price": 100},
    {"name": "Steel Armor", "rarity": "Uncommon", "defense": 20, "hp": 25, "mana": 5, "price": 150},
    {"name": "Knight Armor", "rarity": "Rare", "defense": 30, "hp": 35, "mana": 5, "price": 250},
    {"name": "Shadow Armor", "rarity": "Rare", "defense": 28, "hp": 20, "mana": 15, "price": 280},
    {"name": "Golden Armor", "rarity": "Super Rare", "defense": 40, "hp": 45, "mana": 10, "price": 400},
    {"name": "Dragon Armor", "rarity": "Epic", "defense": 55, "hp": 60, "mana": 15, "price": 600},
    {"name": "Phoenix Armor", "rarity": "Epic", "defense": 60, "hp": 50, "mana": 25, "price": 700},
    {"name": "Demon Armor", "rarity": "Mythical", "defense": 75, "hp": 80, "mana": 30, "price": 1000},
    {"name": "Celestial Armor", "rarity": "Legendary", "defense": 90, "hp": 100, "mana": 50, "price": 1500},
    {"name": "God Armor", "rarity": "Legendary", "defense": 120, "hp": 150, "mana": 75, "price": 2500}
]


def show_armors():

    print("\n===== ARMOR SHOP =====")

    for armor in armors:
        print(
            armor["name"],
            "|", armor["rarity"],
            "| Defense:", armor["defense"],
            "| HP Bonus:", armor["hp"],
            "| Mana Bonus:", armor["mana"],
            "| Price:", armor["price"]
        )
