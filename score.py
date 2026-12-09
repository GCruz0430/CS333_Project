from decimal import Decimal

class Score:
    def __init__(self):
        self.total = 0
        self.multiplier = 1

    def add_to_total(self, base_points):
        #Player serves customer and returned points from customer are added to the total.
        #Points are multiplied by player's multiplier (consecutive perfect drinks)
        base_points = base_points * self.multiplier
        self.total = self.total + base_points

    def update_multiplier(self, points):
        #If player serves drink perfectly, they will get a 0.1 bonus to the multiplier.
        #Multiplier is capped at 2.
        #Otherwise, reset multiplier back to 1.
        if points == 10:
            self.multiplier = min((self.multiplier + Decimal("0.1")), 2)
        else:
            self.multiplier = 1

    
