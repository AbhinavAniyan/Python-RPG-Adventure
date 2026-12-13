
from bosses import create_boss, boss_attack, show_boss

boss = create_boss("Goblin King")

show_boss(boss)

damage = boss_attack(boss)
damage = boss_attack(boss)
damage = boss_attack(boss)

print("\nTotal special attack damage:", damage)
