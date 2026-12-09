import random
from customer import Customer
from recipe import Recipe
from score import Score
import ingredients

class Game:
    def __init__(self, menu, shift_length, score):
        self.menu = menu
        self.shift_length = shift_length
        self.customer = Customer(menu, random)
        self.score = Score()

    def is_shift_over(self):
        return self.score.drinks_served >= self.shift_length

    def serve(self, player_ingredients):
        if self.is_over():
            raise RuntimeError("The shift is over.")

        cleaned = [ingredients.format_answer(i) for i in player_ingredients]
        invalid = [i for i in cleaned if not ingredients.is_valid_ingredient(i)]
        if invalid:
            raise ValueError(f"Unknown ingredients: {invalid}")

        base_points = self.customer.performance(cleaned)
        earned = self.score.record(base_points)
        reaction = self.customer.reaction(base_points)

        if not self.is_over():
            self.customer.change_order()
        return earned, reaction

    def summary(self):
        return self.score.summary()

    