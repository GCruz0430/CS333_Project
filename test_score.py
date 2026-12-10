import unittest
from score import Score

class TestScore(unittest.TestCase):
    #Unit tests
    def test_earned_is_base_times_mult_default(self):
        sc = Score()
        self.assertEqual(sc.add_to_total_score_drinks(10), 10)

    def test_earned_is_base_times_mult_default(self):
        sc = Score()
        sc.update_multiplier(10)
        self.assertEqual(sc.add_to_total_score_drinks(10), 20)

    def test_update_score_updates_drinks_served(self):
        sc = Score()
        sc.add_to_total_score_drinks(10)
        self.assertEqual(sc.drinks_served, 1)

    def test_no_mult_if_drink_imperfect(self):
        sc = Score()
        sc.update_multiplier(10)
        result = sc.add_to_total_score_drinks(5)
        self.assertEqual(result, 5)

    def test_no_points_returned_if_drink_wrong(self):
        sc = Score()
        result = sc.add_to_total_score_drinks(0)
        self.assertEqual(result, 0)

    def test_mult_updated_if_perfect(self):
        sc = Score()
        sc.update_multiplier(10)
        self.assertTrue(sc.multiplier == 2)

    def test_mult_reset_to_default_if_mistake(self):
        sc = Score()
        sc.update_multiplier(10)
        sc.update_multiplier(5)
        self.assertTrue(sc.multiplier == 1)

    def test_mult_reset_to_default_if_wrong(self):
            sc = Score()
            sc.update_multiplier(10)
            sc.update_multiplier(0)
            self.assertTrue(sc.multiplier == 1)

    def test_final_score_has_drinks_served(self):
        sc = Score()
        sc.add_to_total_score_drinks(10)
        sc.add_to_total_score_drinks(10)
        self.assertIn("2", sc.final_score())

    def test_final_score_has_total_score(self):
            sc = Score()
            sc.add_to_total_score_drinks(10)
            sc.add_to_total_score_drinks(10)
            #Initial perfect (+10) + perfect * multiplier (+20) = 30
            self.assertIn("30", sc.final_score())

    def test_multiplier_capped_at_5(self):
        sc = Score()
        for i in range(7):
            sc.add_to_total_score_drinks(10)
        self.assertTrue(sc.multiplier == 5)
        
if __name__ == "__main__":
    unittest.main()
