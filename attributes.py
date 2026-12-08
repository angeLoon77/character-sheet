
def default_player_attributes():
    default_attributes = {
        "level": 5, 
        "vigor": 1,
        "dexterity": 1,
        "insight": 1,
        "willpower": 1,
        "dice": 4               # ALWAYS 4 BASE DICE, THEN ADD 2 DICE PER ATTRIBUTE POINT
    }

    return default_attributes["level"], default_attributes["vigor"], default_attributes["dexterity"], default_attributes["insight"], default_attributes["willpower"], default_attributes["dice"]

def choose_player_attributes():
    base = default_player_attributes()

    current_level = int(input("What is the level of your character? (Default: 5): "))
    current_vigor = int(input("How many points do you want to assign to Vigor? (Default: 1): "))
    current_dexterity = int(input("How many points do you want to assign to Dexterity? (Default: 1): "))
    current_insight = int(input("How many points do you want to assign to Insight? (Default: 1): "))
    current_willpower = int(input("How many points do you want to assign to Willpower? (Default: 1): "))

    if current_level < 1:
        print("Level must be at least 1.")
        return

    if current_vigor > 4 or current_dexterity > 4 or current_insight > 4 or current_willpower > 4:
        print("You can only assign a maximum of 4 points and a minimum of 1 point to each attribute.")
        return 

    if current_vigor < 1 or current_dexterity < 1 or current_insight < 1 or current_willpower < 1:
        print("You can only assign a maximum of 4 points and a minimum of 1 point to each attribute.")
        return
    
    return current_level, current_vigor, current_dexterity, current_insight, current_willpower, base[5]
    
def dice_calculator(attribute_name, attrs):

    if attribute_name == "vigor_dice":
        # VIGOR DICE
        if attrs[1] > 0:
            vigor_dice = attrs[5] + 2 * attrs[1]
            return vigor_dice
        
    # DEX DICE    
    elif attribute_name == "dexterity_dice":
        if attrs[2] > 0:
            dexterity_dice = attrs[5] + 2 * attrs[2]
            return dexterity_dice
            
    # INSIGHT DICE
    elif attribute_name == "insight_dice":
        if attrs[3] > 0:
            insight_dice = attrs[5] + 2 * attrs[3]
            return insight_dice

     # WILLPOWER DICE   

    elif attribute_name == "willpower_dice":
        if attrs[4] > 0:
            willpower_dice = attrs[5] + 2 * attrs[4]
            return willpower_dice

def player_stats(attrs):

    health = dice_calculator("vigor_dice", attrs) * 5 + attrs[0]
    mana = dice_calculator("willpower_dice", attrs) * 5 + attrs[0]

    return health, mana


## TESTES

attrs = choose_player_attributes()
print(player_stats(attrs))
print(dice_calculator("vigor_dice", attrs))
print(dice_calculator("dexterity_dice", attrs))
print(dice_calculator("insight_dice", attrs))
print(dice_calculator("willpower_dice", attrs))