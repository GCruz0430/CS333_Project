import unittest
import ingredients as ing

class TestIngredients(unittest.TestCase):
    #Unit tests
    def test_valid_ingredient(self):
        self.assertTrue(ing.is_valid_ingredient("espresso"))

    def test_invalid_ingredient(self):
        self.assertFalse(ing.is_valid_ingredient("pickles"))

    def test_case_and_whitespace_ignored(self):
        self.assertTrue(ing.is_valid_ingredient("  Espresso "))

    def test_get_category(self):
        self.assertEqual(ing.get_category("vanilla syrup"), "flavor")

    def test_get_category_unknown(self):
        self.assertIsNone(ing.get_category("pickles"))

    def test_normalize(self):
        self.assertEqual(ing.format_answer("  Foam "), "foam")

    def test_get_all_ingredients_gets_all_ingredients(self):
        result = ing.get_all_ingredients()
        for items in ing.VALID_INGREDIENTS.values():
            for item in items:
                self.assertIn(item, result)


if __name__ == "__main__":
    unittest.main()
