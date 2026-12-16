from jeu import Jeu

print("===== JEU DE LA BATAILLE =====")
nom1 = input("Nom du joueur 1 : ")
nom2 = input("Nom du joueur 2 : ")

jeu = Jeu(nom1, nom2)
jeu.lancer()