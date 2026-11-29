import random
class plus_forte_rec:
    def __init__(self):
        self.score_r = 0
        self.score_b = 0
        self.score = 0
        rand = random.randint(0,1)
        if(rand == 0): self.couleur =  "R"
        else: self.couleur =  "B"
        pass

    def choix(self):        
        if (self.score_r > self.score_b):
            return "R"
        elif (self.score_r < self.score_b):
            return "B"
        else:
            if(self.couleur == "R"):
                return "B"
            else: return "R"
    
    def memoriser(self, couleur_vue, score_tour, couleur_choisie):
        if(couleur_choisie == "R"):
            self.score_r += score_tour
        else:
            self.score_b += score_tour
        self.couleur = couleur_choisie
        
    def get_couleur(self):
        return self.couleur