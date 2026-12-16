import random
from carte import Carte

#la partie qui prend les cartes pour les préparer et les modifier
class Paquet:

    def __init__(self):
        self.cartes = []
        couleurs = ["cœur", "carreau", "trèfle", "pique"]
        for couleur in couleurs:
            for valeur in range(1, 14):
                self.cartes.append(Carte(couleur, valeur))
    #on melange
    def melanger(self):
        random.shuffle(self.cartes)
    #on distribue 
    def distribuer(self, joueur1, joueur2):
        while len(self.cartes) > 0:
            joueur1.recevoir_carte(self.cartes.pop())
            joueur2.recevoir_carte(self.cartes.pop())