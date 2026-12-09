VALID_INGREDIENTS = {
    "base": ["espresso", "black tea", "green tea", "hot chocolate"],
    "milk": ["steamed milk", "oat milk", "foam"],
    "flavor": ["vanilla syrup", "caramel syrup", "hazelnut syrup"],
    "topping": ["whipped cream", "cinnamon", "chocolate drizzle"],
}

def get_all_ingredients():
    #Return set of recognized ingredients
    return {item for items in VALID_INGREDIENTS.values() for item in items}

def is_valid_ingredient(name):
    #Check if ingredient is valid. 
    return name.strip().lower() in get_all_ingredients()

def format_answer(name):
    #Format answer for user input for ingredient.
    return name.strip().lower()

def get_category(name):
    #Return the category of an ingredient, or none if it doesn't exist.
    name = format_answer(name)
    for category, items in VALID_INGREDIENTS.items():
        if name in items:
            return category
    return None


