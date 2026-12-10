import unittest
from recipe import Recipe

class TestRecipe(unittest.TestCase):
    #Unit tests
    def test_get_name(self):
        obj = Recipe("Latte", ["espresso", "steamed milk"]) 
        self.assertEqual(obj.get_name(), "Latte")

    def test_matches_out_of_order(self):
        obj = Recipe("Latte", ["espresso", "steamed milk"]) 
        ingr = ["steamed milk", "espresso"]
        player_ingredients = set(ingr)
        self.assertTrue(obj.matches(player_ingredients))

    def test_matches_in_order(self):
        obj = Recipe("Latte", ["espresso", "steamed milk"]) 
        ingr = ["espresso", "steamed milk"]
        player_ingredients = set(ingr)
        self.assertTrue(obj.matches(player_ingredients))

    def test_false_if_not_matching(self):
        obj = Recipe("Latte", ["espresso", "steamed milk"]) 
        ingr = ["oat milk", "espresso"]
        player_ingredients = set(ingr)
        self.assertFalse(obj.matches(player_ingredients))
    
if __name__ == "__main__":
    unittest.main()
