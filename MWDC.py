type_sword = input("What material is your sword made of? (e.g. wood, diamond, gold): ").lower()
sharpness_level = int(input("What Sharpness is your sword?(0-5): "))
crit = input("Is your attack a crit?(yes/no): " ).lower()

if type_sword == "wood" or type_sword == "gold":
    base_damage = 4
elif type_sword == "stone" or type_sword == "copper":
    base_damage = 5
elif type_sword == "iron":
    base_damage = 6
elif type_sword == "diamond":
    base_damage = 7
elif type_sword == "netherite":
    base_damage = 8

if crit == "yes":
    damage = base_damage * 1.5
else:
    damage = base_damage

if sharpness_level > 0 and sharpness_level < 6:
    sharpness_damage = 1 + (sharpness_level -1) * 0.5
    damage = damage + sharpness_damage
    
print(f"Your sword deals {damage} damage")