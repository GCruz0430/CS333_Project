import unittest
from game import Game
from recipe import Recipe

#Helper class for  customers giving scripted orders, mitigates patching class random
class ScriptedRNG:
    def __init__(self, recipes):
        self._recipes = iter(recipes)

    def choice(self, _options):
        return next(self._recipes)

class TestGame(unittest.TestCase):
    def setUp(self):
        self.latte = Recipe("Latte", ["espresso", "steamed milk"])
        self.mocha = Recipe("Mocha", ["espresso", "steamed milk", "hot chocolate"])
        self.menu = [self.latte, self.mocha]

    #Helper for creating games with deterministic order of drinks
    def make_custom_game(self, orders, shift_length=3):
        return Game(self.menu, shift_length, rng=ScriptedRNG(orders))

    #Unit tests
    def test_is_shift_over_false_when_total_customers_not_served(self):
        #default drinks served is 0
        orders = [self.latte, self.latte, self.latte]
        g = self.make_custom_game(orders)
        self.assertFalse(g.is_shift_over())

    def test_raise_error_when_invalid_ingredient(self):
        orders = [self.latte, self.latte, self.latte]
        g = self.make_custom_game(orders)
        ingr = ["espresso", "something"]
        player_ingr = set(ingr)
        with self.assertRaises(ValueError):
            g.serve(player_ingr)

    #Integration tests
    def test_customer_order_changes_after_served(self):
        #Using scriptedRNG, order will change from latte to mocha after being served
        orders = [self.latte, self.mocha]
        g = self.make_custom_game(orders)
        ingr = ["espresso", "steamed milk"]
        player_ingr = set(ingr)
        g.serve(player_ingr)
        self.assertTrue(g.customer.order == self.mocha)
    
    def test_is_shift_over_true_when_total_customers_served(self):
        orders = [self.latte, self.latte, self.latte]
        g = self.make_custom_game(orders)
        ingr = ["espresso", "steamed milk"]
        player_ingr = set(ingr)
        #Serve perfect drinks
        for i in range(3):
            g.serve(player_ingr)
        self.assertTrue(g.is_shift_over())

    def test_invalid_ingredient_does_not_change_drinks_served(self):
        orders = [self.latte, self.latte, self.latte]
        g = self.make_custom_game(orders)
        ingr = ["espresso", "something"]
        player_ingr = set(ingr)
        with self.assertRaises(ValueError):
            g.serve(player_ingr)
        self.assertTrue(g.score.drinks_served == 0)

    def test_invalid_ingredient_does_not_change_score(self):
        orders = [self.latte, self.latte, self.latte]
        g = self.make_custom_game(orders)
        ingr = ["espresso", "something"]
        player_ingr = set(ingr)
        with self.assertRaises(ValueError):
            g.serve(player_ingr)
        self.assertTrue(g.score.total == 0)

    def test_invalid_ingredient_does_not_change_mult(self):
        orders = [self.latte, self.latte, self.latte]
        g = self.make_custom_game(orders)
        ingr = ["espresso", "something"]
        player_ingr = set(ingr)
        with self.assertRaises(ValueError):
            g.serve(player_ingr)
        self.assertTrue(g.score.multiplier == 1)

    def test_serve_updates_drinks_served(self):
        orders = [self.latte, self.latte, self.latte]
        g = self.make_custom_game(orders)
        ingr = ["espresso", "steamed milk"]
        player_ingr = set(ingr)
        g.serve(player_ingr)
        self.assertTrue(g.score.drinks_served == 1)

    def test_serve_updates_drinks_served_even_if_drink_imperfect(self):
        orders = [self.latte, self.latte, self.latte]
        g = self.make_custom_game(orders)
        ingr = ["espresso"]
        player_ingr = set(ingr)
        g.serve(player_ingr)
        self.assertTrue(g.score.drinks_served == 1)

    def test_serve_updates_score(self):
        orders = [self.latte, self.latte, self.latte]
        g = self.make_custom_game(orders)
        ingr = ["espresso", "steamed milk"]
        player_ingr = set(ingr)
        g.serve(player_ingr)
        self.assertTrue(g.score.total == 10)

    def test_serve_perfect_drink_updates_mult(self):
        orders = [self.latte, self.latte, self.latte]
        g = self.make_custom_game(orders)
        ingr = ["espresso", "steamed milk"]
        player_ingr = set(ingr)
        g.serve(player_ingr)
        self.assertTrue(g.score.multiplier == 2)

    def test_serve_imperfect_dirnk_resets_mult(self):
        orders = [self.latte, self.latte, self.latte]
        g = self.make_custom_game(orders)
        ingr1 = ["espresso", "steamed milk"]
        ingr2 = ["espresso"]
        player_ingr1 = set(ingr1)
        player_ingr2 = set(ingr2)
        g.serve(player_ingr1)
        g.serve(player_ingr2)
        self.assertTrue(g.score.multiplier == 1)   
    
if __name__ == "__main__":
    unittest.main()
