
# Legends of the Forgotten Realm
# Weapons Module

weapons = [
    {"name": "Wooden Sword", "rarity": "Common", "damage": 10, "price": 20, "level": 1},
    {"name": "Iron Sword", "rarity": "Common", "damage": 15, "price": 40, "level": 1},
    {"name": "Steel Sword", "rarity": "Uncommon", "damage": 25, "price": 80, "level": 3},
    {"name": "Hunter Bow", "rarity": "Common", "damage": 12, "price": 30, "level": 1},
    {"name": "Long Bow", "rarity": "Uncommon", "damage": 22, "price": 70, "level": 3},
    {"name": "Fire Staff", "rarity": "Rare", "damage": 35, "price": 120, "level": 5},
    {"name": "Ice Staff", "rarity": "Rare", "damage": 38, "price": 140, "level": 5},
    {"name": "Shadow Dagger", "rarity": "Rare", "damage": 40, "price": 150, "level": 6},
    {"name": "Golden Sword", "rarity": "Super Rare", "damage": 50, "price": 250, "level": 10},
    {"name": "Dragon Blade", "rarity": "Epic", "damage": 70, "price": 400, "level": 15},
    {"name": "Thunder Axe", "rarity": "Epic", "damage": 75, "price": 450, "level": 18},
    {"name": "Crystal Bow", "rarity": "Epic", "damage": 80, "price": 500, "level": 20},
    {"name": "Demon Sword", "rarity": "Mythical", "damage": 100, "price": 700, "level": 25},
    {"name": "Phoenix Staff", "rarity": "Mythical", "damage": 110, "price": 800, "level": 30},
    {"name": "Heavenly Blade", "rarity": "Legendary", "damage": 150, "price": 1200, "level": 40},
    {"name": "Dark Reaper", "rarity": "Legendary", "damage": 160, "price": 1400, "level": 45},
    {"name": "Storm Breaker", "rarity": "Rare", "damage": 45, "price": 180, "level": 8},
    {"name": "Moon Blade", "rarity": "Super Rare", "damage": 60, "price": 300, "level": 12},
    {"name": "Soul Destroyer", "rarity": "Mythical", "damage": 120, "price": 900, "level": 35},
    {"name": "God Slayer", "rarity": "Legendary", "damage": 200, "price": 2000, "level": 60}
]


def show_weapons():

    print("\n===== WEAPON SHOP =====")

    for weapon in weapons:
        print(
            weapon["name"],
            "|", weapon["rarity"],
            "| Damage:", weapon["damage"],
            "| Price:", weapon["price"],
            "| Level:", weapon["level"]
        )
