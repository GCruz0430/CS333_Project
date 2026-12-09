import random

class Customer:
    def __init__(self, menu, rng=random):
        self.order = rng.choice(menu)

    def order(self):
        return f"Customer says: One {self.order.name}, please!"

    def performance(player_ingredients, self):
        #Rates performance of player's choices for customer's order via set symmetry.

        #If accuracy returns 0 (elements in both recipe and player's picks are the same),
        #Return full 10 points for scoring.

        #If player picks more/missing more than 1 ingredient, return no points.
        served = set(player_ingredients, self)
        accuracy = len(self.order.ingredients ^ served)
        if accuracy == 0:
            return 10
        if accuracy == 1:
            return 5
        return 0

    def text_result(points, self):
        if points == 10:
            return f"Customer loves it!"
        if points == 5:
            return f"Customer says it's okay."
        return f"Customer frowns and leaves."
