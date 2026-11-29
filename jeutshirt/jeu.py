import random
from agents.majo_simple import majo_simple
from agents.plus_forte_rec import plus_forte_rec

class jeu:
    def __init__(self):
        self.strategies = ["MAJO_SIMPLE", "PLUS_FORTE_REC"]
        self.agents = []

    def tour(self, agent1,agent2):        
        choix_a1 = agent1.choix()
        choix_a2 = agent2.choix()
        
        if (choix_a1 == choix_a2):
            agent1.memoriser(choix_a2, 1, choix_a1)
            agent2.memoriser(choix_a1, 1, choix_a2)
        else:
            agent1.memoriser(choix_a2, 0, choix_a1)
            agent2.memoriser(choix_a1, 0, choix_a2)
    
    def partie(self, nb_agents):
        for j in range(int(nb_agents/2)):
            self.agents.append(majo_simple())
            self.agents.append(plus_forte_rec())
            
        tour_max = 1500
        tour_j = 0
        couleur_unique = False
        while(tour_j < tour_max and couleur_unique == False):
            liste = list(range(len(self.agents)))
            while(len(liste) > 0):
                rand = random.randint(0,len(liste)-1)
                n1 = liste[rand]
                liste.remove(n1)
                rand = random.randint(0,len(liste)-1)
                n2 = liste[rand]
                liste.remove(n2)
                self.tour(self.agents[n1], self.agents[n2])
                
            couleur = self.agents[0].get_couleur()
            for agent in range(len(self.agents)):
                if (self.agents[agent].get_couleur() != couleur):
                    couleur_unique = False
                    break
                couleur_unique = True
            tour_j += 1
        
        if(couleur_unique == True):
            print("Tous les agents ont obtenu la même couleur : ", couleur, " au bout de ", tour_j, " tours")
        else:
            print("Les agents ont essayé pendant ", tour_max, " tours mais n'ont pas pu s'accorder sur une unique couleur.")
        