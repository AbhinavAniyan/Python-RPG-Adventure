
# Player Class

class Player:

    def __init__(self, name, character_class):
        self.name = name
        self.character_class = character_class
        self.level = 1
        self.xp = 0
        self.gold = 100

        if character_class == "Warrior":
            self.hp = 150
            self.attack = 25
            self.mana = 50
            self.defense = 20

        elif character_class == "Mage":
            self.hp = 90
            self.attack = 35
            self.mana = 150
            self.defense = 10

        elif character_class == "Archer":
            self.hp = 110
            self.attack = 30
            self.mana = 80
            self.defense = 15

        else:
            self.hp = 100
            self.attack = 40
            self.mana = 100
            self.defense = 12

        self.max_hp = self.hp
        self.max_mana = self.mana

        # Inventory
        self.inventory = []
        self.potions = []

        # Game Progress
        self.enemies_defeated = 0
        self.bosses_defeated = 0

    def show_stats(self):
        print("\n--- PLAYER DETAILS ---")
        print("Name:", self.name)
        print("Class:", self.character_class)
        print("Level:", self.level)
        print("HP:", self.hp)
        print("Mana:", self.mana)
        print("Attack:", self.attack)
        print("Defense:", self.defense)
        print("Gold:", self.gold)
