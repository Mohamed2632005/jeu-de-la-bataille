# Tests du jeu de la Bataille
# Pour chaque test : on affiche le résultat attendu et le résultat obtenu,
# puis "assert" arrête le programme si le test échoue.

from paquet import Paquet
from joueur import Joueur
from carte import Carte
from jeu import Jeu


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


def test_3_comparaison_de_2_cartes():
    print("Test 3 : comparaison de 2 cartes")
    dame = Carte("cœur", 12)
    sept = Carte("pique", 7)
    as_trefle = Carte("trèfle", 1)
    roi = Carte("carreau", 13)

    print("  Attendu : Dame > 7 : True, 7 > Dame : False, As > Roi : False")
    print(f"  Obtenu  : Dame > 7 : {dame.est_plus_forte_que(sept)}, "
          f"7 > Dame : {sept.est_plus_forte_que(dame)}, "
          f"As > Roi : {as_trefle.est_plus_forte_que(roi)}")
    assert dame.est_plus_forte_que(sept) == True
    assert sept.est_plus_forte_que(dame) == False
    assert as_trefle.est_plus_forte_que(roi) == False
    print("  -> OK")


def test_4_egalite_bataille():
    print("Test 4 : égalité (bataille)")

    # Partie A : même valeur, couleur différente -> aucune des deux n'est plus forte
    sept_coeur = Carte("cœur", 7)
    sept_pique = Carte("pique", 7)
    egalite = not sept_coeur.est_plus_forte_que(sept_pique) and not sept_pique.est_plus_forte_que(sept_coeur)
    print("  Attendu (A) : 7 de cœur contre 7 de pique -> égalité : True")
    print(f"  Obtenu  (A) : égalité : {egalite}")
    assert egalite == True

    # Partie B : une vraie bataille avec des cartes choisies à la main
    # rappel : le dessus du paquet = la FIN de la liste
    jeu = Jeu("Test1", "Test2")
    jeu.joueur1.cartes = [Carte("cœur", 2), Carte("cœur", 10), Carte("cœur", 3), Carte("cœur", 7)]
    jeu.joueur2.cartes = [Carte("pique", 4), Carte("pique", 5), Carte("pique", 9), Carte("pique", 7)]
    # 7 contre 7 -> bataille : cachées 3 et 9, puis 10 contre 5 -> Test1 gagne les 6 cartes
    jeu.jouer_tour()

    print("  Attendu (B) : Test1 : 7 cartes, Test2 : 1 carte, table vide (0)")
    print("  Obtenu  (B) : Test1 :", jeu.joueur1.nombre_de_cartes(), "cartes, Test2 :",
          jeu.joueur2.nombre_de_cartes(), "carte, table :", len(jeu.table))
    assert jeu.joueur1.nombre_de_cartes() == 7
    assert jeu.joueur2.nombre_de_cartes() == 1
    assert len(jeu.table) == 0
    print("  -> OK")


def test_5_conservation_des_cartes():
    print("Test 5 : conservation du nombre total de cartes")
    jeu = Jeu("Test1", "Test2")
    jeu.afficher = False   # sinon le test affiche des milliers de lignes (anomalie n°2)
    jeu.preparer()

    # on joue une partie entière, et on recompte les cartes après CHAQUE tour
    # (limite de 1000 tours : ici personne ne peut taper q pour arrêter)
    erreurs = 0
    while not jeu.partie_terminee() and jeu.numero_tour < 1000:
        jeu.jouer_tour()
        total = jeu.joueur1.nombre_de_cartes() + jeu.joueur2.nombre_de_cartes() + len(jeu.table)
        if total != 52:
            erreurs = erreurs + 1

    print("  Attendu : 52 cartes après chaque tour, 0 erreur")
    print("  Obtenu  :", jeu.numero_tour, "tours joués,", erreurs, "erreur(s)")
    assert erreurs == 0
    print("  -> OK")


def test_6_fin_de_partie():
    print("Test 6 : détection de fin de partie")

    # Partie A : au début, les deux joueurs ont 26 cartes -> la partie n'est pas finie
    jeu = Jeu("Test1", "Test2")
    jeu.preparer()
    print("  Attendu (A) : début de partie (26 / 26) -> terminée : False")
    print(f"  Obtenu  (A) : terminée : {jeu.partie_terminee()}")
    assert jeu.partie_terminee() == False

    # Partie B : Test1 pose sa dernière carte et elle est plus PETITE -> la partie est finie
    jeu = Jeu("Test1", "Test2")
    jeu.afficher = False
    jeu.joueur1.cartes = [Carte("cœur", 3)]
    jeu.joueur2.cartes = [Carte("pique", 4), Carte("pique", 9)]
    jeu.jouer_tour()   # 3 contre 9 -> Test2 gagne
    print("  Attendu (B) : dernière carte perdue -> Test1 : 0, Test2 : 3, terminée : True")
    print(f"  Obtenu  (B) : Test1 : {jeu.joueur1.nombre_de_cartes()}, "
          f"Test2 : {jeu.joueur2.nombre_de_cartes()}, terminée : {jeu.partie_terminee()}")
    assert jeu.joueur1.nombre_de_cartes() == 0
    assert jeu.joueur2.nombre_de_cartes() == 3
    assert jeu.partie_terminee() == True

    # Partie C : Test1 pose sa dernière carte et elle est plus FORTE -> la partie continue
    jeu = Jeu("Test1", "Test2")
    jeu.afficher = False
    jeu.joueur1.cartes = [Carte("cœur", 13)]
    jeu.joueur2.cartes = [Carte("pique", 4), Carte("pique", 9)]
    jeu.jouer_tour()   # Roi contre 9 -> Test1 gagne
    print("  Attendu (C) : dernière carte gagnante -> Test1 : 2, Test2 : 1, terminée : False")
    print(f"  Obtenu  (C) : Test1 : {jeu.joueur1.nombre_de_cartes()}, "
          f"Test2 : {jeu.joueur2.nombre_de_cartes()}, terminée : {jeu.partie_terminee()}")
    assert jeu.joueur1.nombre_de_cartes() == 2
    assert jeu.joueur2.nombre_de_cartes() == 1
    assert jeu.partie_terminee() == False
    print("  -> OK")


def test_7_pas_assez_de_cartes_pour_la_bataille():
    print("Test 7 : un joueur n'a pas assez de cartes pour la bataille")

    # Partie A : égalité, Test1 n'a plus AUCUNE carte -> il perd, Test2 ramasse la table
    jeu = Jeu("Test1", "Test2")
    jeu.joueur1.cartes = [Carte("cœur", 7)]
    jeu.joueur2.cartes = [Carte("pique", 4), Carte("pique", 9), Carte("pique", 7)]
    jeu.jouer_tour()   # 7 contre 7 -> bataille, mais Test1 a 0 carte
    print("  Attendu (A) : Test1 : 0, Test2 : 4, table : 0, terminée : True, match nul : False")
    print(f"  Obtenu  (A) : Test1 : {jeu.joueur1.nombre_de_cartes()}, Test2 : {jeu.joueur2.nombre_de_cartes()}, "
          f"table : {len(jeu.table)}, terminée : {jeu.partie_terminee()}, match nul : {jeu.match_nul}")
    assert jeu.joueur1.nombre_de_cartes() == 0
    assert jeu.joueur2.nombre_de_cartes() == 4
    assert len(jeu.table) == 0
    assert jeu.partie_terminee() == True
    assert jeu.match_nul == False

    # Partie B : égalité, Test1 n'a plus qu'UNE carte -> il perd aussi sa dernière carte
    jeu = Jeu("Test1", "Test2")
    jeu.afficher = False
    jeu.joueur1.cartes = [Carte("cœur", 2), Carte("cœur", 7)]
    jeu.joueur2.cartes = [Carte("pique", 4), Carte("pique", 9), Carte("pique", 7)]
    jeu.jouer_tour()   # 7 contre 7 -> bataille, Test1 n'a qu'1 carte : elle part chez Test2
    print("  Attendu (B) : Test1 : 0, Test2 : 5, table : 0, terminée : True")
    print(f"  Obtenu  (B) : Test1 : {jeu.joueur1.nombre_de_cartes()}, Test2 : {jeu.joueur2.nombre_de_cartes()}, "
          f"table : {len(jeu.table)}, terminée : {jeu.partie_terminee()}")
    assert jeu.joueur1.nombre_de_cartes() == 0
    assert jeu.joueur2.nombre_de_cartes() == 5
    assert len(jeu.table) == 0
    assert jeu.partie_terminee() == True
    print("  -> OK")


def test_8_les_deux_a_court():
    print("Test 8 : les deux joueurs à court de cartes en même temps")

    # Partie A : égalité, il reste 1 carte à chacun (autant) -> match nul
    jeu = Jeu("Test1", "Test2")
    jeu.joueur1.cartes = [Carte("cœur", 3), Carte("cœur", 7)]
    jeu.joueur2.cartes = [Carte("pique", 5), Carte("pique", 7)]
    jeu.jouer_tour()   # 7 contre 7 -> bataille impossible pour les deux
    total = jeu.joueur1.nombre_de_cartes() + jeu.joueur2.nombre_de_cartes() + len(jeu.table)
    print("  Attendu (A) : match nul : True, terminée : True, total des cartes : 4")
    print(f"  Obtenu  (A) : match nul : {jeu.match_nul}, terminée : {jeu.partie_terminee()}, total des cartes : {total}"
          f"  (Test1 : {jeu.joueur1.nombre_de_cartes()}, Test2 : {jeu.joueur2.nombre_de_cartes()}, table : {len(jeu.table)})")
    assert jeu.match_nul == True
    assert jeu.partie_terminee() == True
    assert total == 4
    jeu.afficher_gagnant()

    # Partie B : égalité, il ne reste AUCUNE carte à personne (autant) -> match nul
    jeu = Jeu("Test1", "Test2")
    jeu.afficher = False
    jeu.joueur1.cartes = [Carte("cœur", 7)]
    jeu.joueur2.cartes = [Carte("pique", 7)]
    jeu.jouer_tour()
    print("  Attendu (B) : match nul : True, terminée : True")
    print(f"  Obtenu  (B) : match nul : {jeu.match_nul}, terminée : {jeu.partie_terminee()}")
    assert jeu.match_nul == True
    assert jeu.partie_terminee() == True

    # Partie C : les deux sont à court, mais pas autant (0 contre 1) -> celui qui en a le moins perd
    jeu = Jeu("Test1", "Test2")
    jeu.afficher = False
    jeu.joueur1.cartes = [Carte("cœur", 7)]
    jeu.joueur2.cartes = [Carte("pique", 2), Carte("pique", 7)]
    jeu.jouer_tour()   # 7 contre 7 -> Test1 : 0 carte, Test2 : 1 carte -> Test1 perd
    print("  Attendu (C) : Test1 : 0, Test2 : 3, match nul : False, terminée : True")
    print(f"  Obtenu  (C) : Test1 : {jeu.joueur1.nombre_de_cartes()}, Test2 : {jeu.joueur2.nombre_de_cartes()}, "
          f"match nul : {jeu.match_nul}, terminée : {jeu.partie_terminee()}")
    assert jeu.joueur1.nombre_de_cartes() == 0
    assert jeu.joueur2.nombre_de_cartes() == 3
    assert jeu.match_nul == False
    assert jeu.partie_terminee() == True
    print("  -> OK")


# ===== On lance les tests =====
test_1_generation_du_paquet()
test_2_distribution()
test_3_comparaison_de_2_cartes()
test_4_egalite_bataille()
test_5_conservation_des_cartes()
test_6_fin_de_partie()
test_7_pas_assez_de_cartes_pour_la_bataille()
test_8_les_deux_a_court()
