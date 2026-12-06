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
    if attribute_name == "vigor_dice":
        # VIGOR DICE
        if player_attributes()[1] > 0:
            for i in range(player_attributes()[1]):
                vigor_dice = player_attributes()[5] + 2 * player_attributes()[1]
                return vigor_dice
        
    # DEX DICE    
    elif attribute_name == "dexterity_dice":
        if player_attributes()[2] > 0:
            for i in range(player_attributes()[2]):
                dexterity_dice = player_attributes()[5] + 2 * player_attributes()[2]
                return dexterity_dice
            
    # INSIGHT DICE
    elif attribute_name == "insight_dice":
        if player_attributes()[3] > 0:
            for i in range(player_attributes()[3]):
                insight_dice = player_attributes()[5] + 2 * player_attributes()[3]
                return insight_dice

     # WILLPOWER DICE   

    elif attribute_name == "willpower_dice":
        if player_attributes()[4] > 0:
            for i in range(player_attributes()[4]):
                willpower_dice = player_attributes()[5] + 2 * player_attributes()[4]
                return willpower_dice
        

def player_stats():
    health = []
    mana = []

    health = dice_calculator("vigor_dice") * 5 + player_attributes()[0]
    mana = dice_calculator("willpower_dice") * 5 + player_attributes()[0]

    return health, mana

print (player_stats())
#12 
