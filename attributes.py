
def default_player_attributes():
    default_attributes = {
        "level": 5, 
        "vigor": 1,
        "dexterity": 1,
        "might": 1,
        "willpower": 1,
        "dice": 4               # ALWAYS 4 BASE DICE, THEN ADD 2 DICE PER ATTRIBUTE POINT
    }

    return default_attributes["level"], default_attributes["vigor"], default_attributes["dexterity"], default_attributes["might"], default_attributes["willpower"], default_attributes["dice"]

def choose_player_attributes():
    base = default_player_attributes()

    current_level = int(input("What is the level of your character? (Default: 5): ").strip() or base[0]) 
    current_vigor = int(input("How many points do you want to assign to Vigor? (Default: 1): ").strip() or base[1])
    current_dexterity = int(input("How many points do you want to assign to Dexterity? (Default: 1): ").strip() or base[2])
    current_might = int(input("How many points do you want to assign to Might? (Default: 1): ").strip() or base[3])
    current_willpower = int(input("How many points do you want to assign to Willpower? (Default: 1): ").strip() or base[4])

    if current_level < 1:
        raise ValueError("Level must be at least 1.")

    if current_vigor > 4 or current_dexterity > 4 or current_might > 4 or current_willpower > 4:
        raise ValueError("You can only assign a maximum of 4 points to each attribute.")

    if current_vigor < 1 or current_dexterity < 1 or current_might < 1 or current_willpower < 1:
        raise ValueError("You must assign at least 1 point to each attribute.")
    
    return current_level, current_vigor, current_dexterity, current_might, current_willpower, base[5]
    
def dice_calculator(attribute_name, attrs):

    if attrs is None:
        raise ValueError("Attributes cannot be None.")

    indexes_attributes = {"vigor_dice": 1, "dexterity_dice": 2, "might_dice": 3, "willpower_dice": 4} 
    
    if attribute_name not in indexes_attributes:
        raise ValueError(f"Invalid attribute name: {attribute_name}. Valid options are: {list(indexes_attributes.keys())}")

    index = indexes_attributes[attribute_name]
    base_dice = attrs[5]
    attribute_points = attrs[index]

    return base_dice + 2 * attribute_points

def calc_debuffs(attrs, conditions):
    dice = {
        "dexterity": dice_calculator("dexterity_dice", attrs),
        "willpower": dice_calculator("willpower_dice", attrs),
        "might": dice_calculator("might_dice", attrs),
        "vigor": dice_calculator("vigor_dice", attrs),
    }

    if "slowed" in conditions:
        dice["dexterity"] -= 2

    if "shaken" in conditions:
        dice["willpower"] -= 2

    if "knocked" in conditions:
        dice["might"] -= 2

    if "weakened" in conditions:
        dice["vigor"] -= 2

    if "enraged" in conditions:
        dice["dexterity"] -= 2
        dice["willpower"] -= 2

    if "poisoned" in conditions:
        dice["vigor"] -= 2
        dice["might"] -= 2

    for attr in dice:
        if dice[attr] < 6:
            dice[attr] = 6

    return dice

def player_stats(attrs):
    if attrs is None:
        raise ValueError("Attributes cannot be None")

    health = dice_calculator("vigor_dice", attrs) * 5 + attrs[0]
    mana = dice_calculator("willpower_dice", attrs) * 5 + attrs[0]
    armor = dice_calculator("dexterity_dice", attrs)
    magic_armor = dice_calculator("willpower_dice", attrs)

    return health, mana, armor, magic_armor

## TESTES

try:
    attrs = choose_player_attributes()
    print(player_stats(attrs))
    print(dice_calculator("vigor_dice", attrs))
    print(dice_calculator("dexterity_dice", attrs))
    print(dice_calculator("might_dice", attrs))
    print(dice_calculator("willpower_dice", attrs))

    print(calc_debuffs(attrs, ["enraged", "slowed"]))

except ValueError as err:
    print(f"Error: {err}")