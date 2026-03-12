

class RiskCalculator:

    def __init__(self):
         self.weights = {
            "email": 2,
            "ip_address": 1,
            "phone": 3,
            "credit_card": 5
        }

    def compute(self, entities):

        score = 0

        for entity in entities:
            score += self.weights.get(entity["label"].lower(), 1)

        return score