class Joueur:

    def __init__(self, nom):
        self.nom = nom
        self.cartes = []

    def recevoir_carte(self, carte):
        self.cartes.append(carte)

    def jouer_carte(self):
        return self.cartes.pop()

    def ramasser(self, cartes_gagnees):
        for carte in cartes_gagnees:
            self.cartes.insert(0, carte)

    def nombre_de_cartes(self):
        return len(self.cartes)