import unittest
from customer import Customer

class TestCustomer(unittest.TestCase):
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
