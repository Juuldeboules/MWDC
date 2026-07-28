weapon = input("Which weapon are you using? (e.g. sword, axe): ").lower()

if weapon == "sword":
    type_sword = input("What material is your sword made of? (e.g. wood, diamond, gold): ").lower()
    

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

elif weapon == "axe":
    type_axe = input("What material is your axe made of? (e.g. wood, diamond, gold): ").lower()

    if type_axe == "wood" or type_axe == "gold":
        base_damage = 7
    elif type_axe == "stone" or type_axe == "coppper" or type_axe == "iron" or type_axe == "diamond":
        base_damage = 9
    elif type_axe == "netherite":
        base_damage = 10

crit = input("Is your attack a crit?(yes/no): " ).lower()
if crit == "yes":
    damage = base_damage * 1.5
else:
    damage = base_damage

sharpness_level = int(input(f"What Sharpness is your {weapon}?(0-5): "))
if sharpness_level > 0 and sharpness_level < 6:
    sharpness_damage = 1 + (sharpness_level -1) * 0.5
    damage = damage + sharpness_damage
    
print(f"Your {weapon} deals {damage} damage")

