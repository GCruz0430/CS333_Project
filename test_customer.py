import unittest
from customer import Customer
from recipe import Recipe

class TestCustomer(unittest.TestCase):
    #Set up to mitigate randomness, making testing easier
    def setUp(self):
        self.latte = Recipe("Latte", ["espresso", "steamed milk"])
        self.customer = Customer([self.latte]) 

    #Unit tests
    def test_greeting_says_proper_drink(self):
        #Random comment
        self.assertIn("Latte", self.customer.greeting())

    def test_performance_returns_10_if_perfect(self):
        ingr = ["espresso", "steamed milk"]
        player_ingredients = set(ingr)
        self.assertEqual(10, self.customer.performance(player_ingredients))

    def test_performance_returns_5_if_1_mistake(self):
        ingr = ["espresso"]
        player_ingredients = set(ingr)
        self.assertEqual(5, self.customer.performance(player_ingredients))

    def test_performance_returns_0_if_2_or_more_mistakes(self):
        ingr = [""]
        player_ingredients = set(ingr)
        self.assertEqual(0, self.customer.performance(player_ingredients))

    def test_proper_reaction_if_10_points(self):
        self.assertEqual("Customer loves it!", self.customer.reaction(10))

    def test_proper_reaction_if_5_points(self):
        self.assertEqual("Customer says it's okay.", self.customer.reaction(5))
    
    def test_proper_reaction_if_0_points(self):
        self.assertEqual("Customer frowns and leaves.", self.customer.reaction(0))    

if __name__ == "__main__":
    unittest.main()
