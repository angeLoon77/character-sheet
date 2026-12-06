def player_attributes():
    attributes = {
        "level": 5,
        "vigor": 4,
        "dexterity": 3,
        "insight": 1,
        "willpower": 2,
        "dice": 4
    }

    return attributes["level"], attributes["vigor"], attributes["dexterity"], attributes["insight"], attributes["willpower"], attributes["dice"]

def dice_calculator(attribute_name):

    attrs = player_attributes()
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
        

def player_stats():

    health = dice_calculator("vigor_dice") * 5 + player_attributes()[0]
    mana = dice_calculator("willpower_dice") * 5 + player_attributes()[0]

    return health, mana

print (player_stats())
print(dice_calculator("vigor_dice"))
print(dice_calculator("dexterity_dice"))
print(dice_calculator("insight_dice"))
print(dice_calculator("willpower_dice"))