weapons = {
    "sword": {
        "Supports_sharpness": True,
        "Supports_power":False,
        "Has_material_types": True,
        "Supports_crit": True,
        "Supports_smash": False,
        "Supports_charge": False,
        "Supports_proj": False,
        "Base_damage": {
            "wood": 4,
            "gold": 4,
            "stone": 5,
            "copper": 5,
            "iron": 6,
            "diamond": 7,
            "netherite": 8    
        }
    },
    "axe": {
        "Supports_sharpness": True,
        "Supports_power":False,
        "Has_material_types": True,
        "Supports_crit": True,
        "Supports_smash": False,
        "Supports_charge": False,
        "Supports_proj": False,
        "Base_damage":{
            "wood": 7,
            "gold": 7,
            "stone": 9,
            "copper": 9,
            "iron": 9,
            "diamond": 9,
            "netherite": 10
        }
    },
    "spear":{
        "Supports_sharpness": False,
        "Supports_power":False,
        "Has_material_types": True,
        "Supports_crit": False,
        "Supports_smash": False,
        "Supports_charge": True,
        "Supports_proj": False,
        "Base_damage":{
            "wood": 1,
            "gold": 1,
            "stone": 2,
            "copper": 2,
            "iron": 3,
            "diamond": 4,
            "netherite": 5
        },
        "Charge_multiplier":{
            "wood": 0.7,
            "gold": 0.7,
            "stone": 0.82,
            "copper": 0.82,
            "iron": 0.95,
            "diamond": 1.075,
            "netherite":1.2
        },
        "Charge_ways":{
            "sprinting": 5.61,
            "horse riding": 9.7
        }
    },
    "mace": {
        "Supports_sharpness": False,
        "Supports_power":False,
        "Has_material_types": False,
        "Supports_crit": True,
        "Supports_smash": True,
        "Supports_charge": False,
        "Supports_proj": False,
        "Base_damage": 6
    },
    "trident": {
        "Supports_sharpness": False,
        "Supports_power":False,
        "Has_material_types": False,
        "Supports_crit": True,
        "Supports_smash": False,
        "Supports_charge": False,
        "Supports_proj": True,
        "Base_damage": 9,
        "Proj_damage": 8,
    },
    "bow": {
        "Supports_sharpness": False,
        "Supports_power":True,
        "Has_material_types": False,
        "Supports_crit": True,
        "Supports_smash": False,
        "Supports_charge": False,
        "Supports_proj": True,
        "Base_damage": 1,
        "Proj_damage": 6,
    }
}

weapon = input("Which weapon are you using? (e.g. sword, axe, mace, spear, trident, bow): ").lower()

weapon_info = weapons[weapon]

if weapon_info["Has_material_types"]:
    material = input(f"What material is your {weapon} made of? (e.g. wood, diamond, gold): ").lower()
    base_damage = weapon_info["Base_damage"][material]
else:
    base_damage = weapon_info["Base_damage"]

damage = base_damage


is_proj = "no"
if weapon_info["Supports_proj"]:
    is_proj = input(f"Did you throw/shoot your {weapon}? (yes/no): ").lower()
    if is_proj == "yes":
        damage = weapon_info["Proj_damage"]


if weapon_info ["Supports_crit"] and is_proj == "no":
    crit = input("Is your attack a crit?(yes/no): " ).lower()
    if crit == "yes":
        damage = base_damage * 1.5
    else:
        damage = base_damage


if weapon_info["Supports_sharpness"]:
    sharpness_level = int(input(f"Which Sharpness level is your {weapon}?(0-5): "))
    if sharpness_level > 0 and sharpness_level <6:
        sharpness_damage = 1 + (sharpness_level - 1) * 0.5
        damage = damage + sharpness_damage


if weapon_info["Supports_power"]:
    power_level = int(input(f"Which Power level is your {weapon}?(0-5): "))
    if power_level > 0 and power_level < 6:
        damage = damage * (1 + 0.25 * (power_level + 1))

if weapon_info["Supports_smash"]:
    fall_distance = float(input("how many blocks did you fall?: "))
    if fall_distance > 1.5:
        if fall_distance <= 3:
            smash_damage = 4 * fall_distance
        elif fall_distance <= 8:
            smash_damage = 12 + 2 * (fall_distance - 3)
        else:
            smash_damage = 22 + (fall_distance - 8)

        density_level = int(input("What Density is your mace? (0-5): "))
        if density_level > 0 and density_level <6:
            density_damage = 0.5 * density_level * fall_distance
        else:
            density_damage = 0
        
        damage = damage + smash_damage + density_damage


if weapon_info["Supports_charge"]:
    attack_type = input("Did you jab or charge?: ").lower()

    if attack_type == "charge":
        charge_kind = input("How did you charge the spear? (e.g. sprinting, horse riding, falling): ").lower()
    
        if charge_kind in weapon_info["Charge_ways"]:
            speed = weapon_info["Charge_ways"][charge_kind]
            multiplier = weapon_info["Charge_multiplier"][material]
            damage = speed * multiplier
    
        elif charge_kind == "falling":
            fall_height = float(input("How many blocks did you fall?: "))
            v_tick = 0.0
            fallen = 0.0
            while fallen < fall_height:
                v_tick = (v_tick + 0.08) * 0.98
                fallen = fallen + v_tick

            speed = v_tick * 20
            if speed >= 4.6:
                multiplier = weapon_info["Charge_multiplier"][material]
                damage = speed * multiplier



damage = round(damage,1)
print(f"Your {weapon} deals {damage} damage")