import random
from jeu import jeu

if __name__ == "__main__":
    random.seed(9122003)
    j = jeu()
    print("test avec 4 agents")
    j.partie(4)
    print("test avec 6 agents")
    j.partie(6)
    print("test avec 8 agents")
    j.partie(8)