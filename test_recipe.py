import unittest
from recipe import Recipe

class TestRecipe(unittest.TestCase):
    def test_get_name(self):
        obj = Recipe("Latte", ["espresso", "steamed milk"]) 
        self.assertEqual(obj.get_name(), "Latte")

    def test_matches_out_of_order(self):
        obj = Recipe("Latte", ["espresso", "steamed milk"]) 
        ingr = ["steamed milk", "espresso"]
        player_ingredients = set(ingr)
        self.assertTrue(obj.matches(player_ingredients))

if __name__ == "__main__":
    unittest.main()
