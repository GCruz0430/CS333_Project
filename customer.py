import random

class Customer:
    def __init__(self, menu,):
        self.order = self.change_order(menu)

    def change_order(self, menu):
        self.order = random.choice(menu)

    def order(self):
        #Print text for customer order
        return f"Customer says: One {self.order.name}, please!"

    def performance(self, player_ingredients):
        #Rates performance of player's choices for customer's order via set symmetry.

        #If accuracy returns 0 (elements in both recipe and player's picks are the same),
        #Return full 10 points for scoring.

        #If player picks more/missing more than 1 ingredient, return no points.
        served = set(self, player_ingredients)
        accuracy = len(self.order.ingredients ^ served)
        if accuracy == 0:
            return 10
        if accuracy == 1:
            return 5
        return 0

    def text_result(self, points):
        #Print text for reaction to drink
        if points == 10:
            return f"Customer loves it!"
        if points == 5:
            return f"Customer says it's okay."
        return f"Customer frowns and leaves."
