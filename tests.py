# Tests du jeu de la Bataille
# Pour chaque test : on affiche le résultat attendu et le résultat obtenu,
# puis "assert" arrête le programme si le test échoue.

from paquet import Paquet
from joueur import Joueur


def test_1_generation_du_paquet():
    print("Test 1 : génération du paquet")
    paquet = Paquet()

    # on garde le nom de chaque carte, une seule fois
    noms = []
    for carte in paquet.cartes:
        nom = str(carte)
        if nom not in noms:
            noms.append(nom)

    print("  Attendu : 52 cartes, 52 différentes")
    print("  Obtenu  :", len(paquet.cartes), "cartes,", len(noms), "différentes")
    assert len(paquet.cartes) == 52
    assert len(noms) == 52
    print("  -> OK")


def test_2_distribution():
    print("Test 2 : distribution")
    paquet = Paquet()
    joueur1 = Joueur("Test1")
    joueur2 = Joueur("Test2")
    paquet.distribuer(joueur1, joueur2)

    print("  Attendu : 26 cartes chacun, paquet vide (0)")
    print("  Obtenu  :", joueur1.nombre_de_cartes(), "et", joueur2.nombre_de_cartes(),
          "cartes, paquet :", len(paquet.cartes))
    assert joueur1.nombre_de_cartes() == 26
    assert joueur2.nombre_de_cartes() == 26
    assert len(paquet.cartes) == 0
    print("  -> OK")


# ===== On lance les tests =====
test_1_generation_du_paquet()
test_2_distribution()
