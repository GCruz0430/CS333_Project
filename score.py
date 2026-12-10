class Score:
    def __init__(self):
        self.total = 0
        self.multiplier = 1
        self.drinks_served = 0

    def add_to_total_score_drinks(self, points):
        self.drinks_served += 1
        if points == 10:
            earned_points = points * self.multiplier
        else:
            earned_points = points
        self.total += earned_points
        self.update_multiplier(points)
        return earned_points

    def update_multiplier(self, points):
        #If player serves drink perfectly, they will get a bonus to the multiplier.
        #Multiplier is capped at 5.
        #Otherwise, reset multiplier back to 1.
        if points == 10:
            self.multiplier = min((self.multiplier + 1), 5)
        else:
            self.multiplier = 1

    def final_score(self):
        return f"Served {self.drinks_served} drinks. Final score: {self.total}"

    
