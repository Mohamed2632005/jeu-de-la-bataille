from paquet import Paquet
from joueur import Joueur

#on met en place la "table"
class Jeu:

    def __init__(self, nom1, nom2):
        self.joueur1 = Joueur(nom1)
        self.joueur2 = Joueur(nom2)
        self.table = []
        self.numero_tour = 0
        self.match_nul = False
        # True : on affiche chaque tour (pour jouer) ; False : on n'affiche rien (pour les tests)
        self.afficher = True

    #on met en place les cartes aux joueurs
    def preparer(self):
        paquet = Paquet()
        paquet.melanger()
        paquet.distribuer(self.joueur1, self.joueur2)

    #la partie qui gere un tour
    def jouer_tour(self):
        self.numero_tour = self.numero_tour + 1
        if self.afficher:
            print()
            print(" Tour n°", self.numero_tour)

        carte1 = self.joueur1.jouer_carte()
        carte2 = self.joueur2.jouer_carte()
        self.table.append(carte1)
        self.table.append(carte2)
        if self.afficher:
            print(self.joueur1.nom, "joue", carte1)
            print(self.joueur2.nom, "joue", carte2)

        while not carte1.est_plus_forte_que(carte2) and not carte2.est_plus_forte_que(carte1):
            if self.afficher:
                print("Égalité ! BATAILLE !")
            if self.manque_de_cartes():
                return
            cachee1 = self.joueur1.jouer_carte()
            cachee2 = self.joueur2.jouer_carte()
            carte1 = self.joueur1.jouer_carte()
            carte2 = self.joueur2.jouer_carte()
            self.table.append(cachee1)
            self.table.append(cachee2)
            self.table.append(carte1)
            self.table.append(carte2)
            if self.afficher:
                print(self.joueur1.nom, "pose une carte cachée, puis", carte1)
                print(self.joueur2.nom, "pose une carte cachée, puis", carte2)

        if carte1.est_plus_forte_que(carte2):
            gagnant = self.joueur1
        else:
            gagnant = self.joueur2

        if self.afficher:
            print(gagnant.nom, "remporte", len(self.table), "cartes")
        gagnant.ramasser(self.table)
        self.table = []

    #fonction qui verif qu'on a les cartes
    def manque_de_cartes(self):
        nb1 = self.joueur1.nombre_de_cartes()
        nb2 = self.joueur2.nombre_de_cartes()

        if nb1 >= 2 and nb2 >= 2:
            return False

        if nb1 == nb2:
            if self.afficher:
                print("Aucun joueur n'a assez de cartes pour la bataille : match nul !")
            self.match_nul = True
            return True

        if nb1 < nb2:
            perdant = self.joueur1
            gagnant = self.joueur2
        else:
            perdant = self.joueur2
            gagnant = self.joueur1

        if self.afficher:
            print(perdant.nom, "n'a pas assez de cartes pour la bataille !")
        while perdant.nombre_de_cartes() > 0:
            self.table.append(perdant.jouer_carte())

        if self.afficher:
            print(gagnant.nom, "remporte", len(self.table), "cartes")
        gagnant.ramasser(self.table)
        self.table = []
        return True

    def partie_terminee(self):
        if self.match_nul:
            return True
        if self.joueur1.nombre_de_cartes() == 0 or self.joueur2.nombre_de_cartes() == 0:
            return True
        return False

    # renvoie "1 carte" ou "5 cartes" : singulier pour 0 et 1, comme en français (anomalie n°4)
    def texte_cartes(self, nombre):
        if nombre <= 1:
            return str(nombre) + " carte"
        else:
            return str(nombre) + " cartes"

    def afficher_gagnant(self):
        nb1 = self.joueur1.nombre_de_cartes()
        nb2 = self.joueur2.nombre_de_cartes()
        print()
        print("===== FIN DE LA PARTIE =====")
        print(self.joueur1.nom, ":", self.texte_cartes(nb1))
        print(self.joueur2.nom, ":", self.texte_cartes(nb2))
        # en cas de match nul, les cartes de la dernière égalité restent sur la table (anomalie n°3)
        if len(self.table) > 0:
            print("Cartes restées sur la table :", len(self.table))
        if nb1 == nb2:
            print("Match nul !")
        elif nb1 > nb2:
            print(self.joueur1.nom, "gagne la partie !")
        else:
            print(self.joueur2.nom, "gagne la partie !")

    def lancer(self):
        self.preparer()
        print("Les cartes sont distribuées : 26 cartes chacun.")
        while not self.partie_terminee():
            self.jouer_tour()
            print(self.joueur1.nom, ":", self.texte_cartes(self.joueur1.nombre_de_cartes()), "|",
                  self.joueur2.nom, ":", self.texte_cartes(self.joueur2.nombre_de_cartes()))
            if not self.partie_terminee():
                reponse = input("Entrée pour continuer, q pour arrêter : ")
                if reponse == "q":
                    print("Partie arrêtée par les joueurs.")
                    break
        self.afficher_gagnant()
