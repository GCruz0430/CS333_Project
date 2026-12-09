class Recipe:
    def __init__(self, name, ingredients):
        self.name = name
        self.ingredients = set(ingredients)

    def matches(self, player_ingredients):
        #Ensures player input ingredients match a valid recipe
        return self.ingredients == set(player_ingredients)

    def get_name(self):
        return self.name
    
    def get_recipe_ingredients(self):
        return self.ingredients()

#List of valid drinks
MENU = [Recipe("Latte", ["espresso", "steamed milk"]),
        Recipe("Vanilla Latte", ["espresso", "steamed milk", "vanilla syrup"]),
        Recipe("Mocha", ["espresso", "steamed milk", "hot chocolate"]),
        Recipe("Caramel Macchiato", ["espresso", "steamed milk", "caramel syrup", "foam"]),
        Recipe("Chai Latte", ["black tea", "steamed milk", "cinnamon"]),
        Recipe("Matcha Latte", ["green tea", "oat milk"]),]