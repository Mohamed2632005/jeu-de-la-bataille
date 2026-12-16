class Carte:

    def __init__(self, couleur, valeur):
        self.couleur = couleur
        self.valeur = valeur

    #ce qui fait que on ecrit les noms des cartes
    def __str__(self):
        if self.valeur == 1:
            nom = "As"
        elif self.valeur == 11:
            nom = "Valet"
        elif self.valeur == 12:
            nom = "Dame"
        elif self.valeur == 13:
            nom = "Roi"
        else:
            nom = str(self.valeur)
        return nom + " de " + self.couleur

    #fonction qui fait dire a la carte si elle est plus forte ou non que celle d'en face
    def est_plus_forte_que(self, autre_carte):
        return self.valeur > autre_carte.valeur
