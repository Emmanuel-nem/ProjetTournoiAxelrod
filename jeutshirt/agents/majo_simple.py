import random
class majo_simple:
    def __init__(self):
        self.memoire = []
        self.score = 0
        rand = random.randint(0,1)
        if(rand == 0): self.couleur =  "R"
        else: self.couleur =  "B"
        pass

    def choix(self):
        nb_r = 0
        nb_b = 0
        if(len(self.memoire) == 0):
            return(self.couleur)
            
        for i in range(len(self.memoire)):
            if(self.memoire[i]) == "R":
                nb_r += 1
            else: nb_b +=1
        
        if (nb_r > nb_b):
            return "R"
        elif (nb_r < nb_b):
            return "B"
        else:
            return(self.couleur)
            
    def memoriser(self, couleur_vue, score_tour, couleur_choisie):
        self.memoire.append(couleur_vue)
        self.couleur = couleur_choisie
        
    def get_couleur(self):
        return self.couleur