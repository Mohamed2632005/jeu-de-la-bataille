# Résultats des tests

Les tests se trouvent dans `tests.py`. Pour les lancer : `python tests.py`.

Chaque test affiche le **résultat attendu** et le **résultat obtenu**, puis vérifie avec `assert`
(si un test échoue, le programme s'arrête avec une erreur).

| N° | Test | Résultat attendu | Résultat obtenu | OK ? |
|---|---|---|---|---|
| 1 | Génération du paquet | 52 cartes, toutes différentes | 52 cartes, 52 différentes | ✅ |
| 2 | Distribution | 26 cartes chacun, paquet vide (0) | 26 et 26 cartes, paquet : 0 | ✅ |
| 3 | Comparaison de 2 cartes | Dame > 7 : True, 7 > Dame : False, As > Roi : False | Dame > 7 : True, 7 > Dame : False, As > Roi : False | ✅ |
| 4 A | Égalité : même valeur, couleur différente | 7 de cœur contre 7 de pique → égalité : True | égalité : True | ✅ |
| 4 B | Égalité : une vraie bataille (cartes choisies à la main) | Test1 : 7 cartes, Test2 : 1 carte, table vide (0) | Test1 : 7 cartes, Test2 : 1 carte, table : 0 | ✅ |
| 5 | Conservation du nombre total de cartes (une partie entière, recompte après chaque tour, 1000 tours max) | 52 cartes après chaque tour, 0 erreur | avant correction : 1000 tours joués, 0 erreur ; après correction : 326 tours joués, 0 erreur | ✅ (2 anomalies découvertes puis corrigées, voir `CORRECTIONS.md`) |
| 6 A | Fin de partie : début de partie (26 / 26) | terminée : False | terminée : False | ✅ |
| 6 B | Fin de partie : un joueur perd sa dernière carte | Test1 : 0, Test2 : 3, terminée : True | Test1 : 0, Test2 : 3, terminée : True | ✅ |
| 6 C | Fin de partie : un joueur gagne avec sa dernière carte | Test1 : 2, Test2 : 1, terminée : False | Test1 : 2, Test2 : 1, terminée : False | ✅ |
| 7 A | Égalité, Test1 n'a plus aucune carte → il perd | Test1 : 0, Test2 : 4, table : 0, terminée : True, match nul : False | Test1 : 0, Test2 : 4, table : 0, terminée : True, match nul : False | ✅ |
| 7 B | Égalité, Test1 n'a plus qu'une carte → il perd aussi sa dernière carte | Test1 : 0, Test2 : 5, table : 0, terminée : True | Test1 : 0, Test2 : 5, table : 0, terminée : True | ✅ |
| 8 A | Égalité, 1 carte chacun (autant) → match nul | match nul : True, terminée : True, total : 4 | match nul : True, terminée : True, total : 4 (Test1 : 1, Test2 : 1, table : 2) | ✅ |
| 8 B | Égalité, 0 carte chacun (autant) → match nul | match nul : True, terminée : True | match nul : True, terminée : True | ✅ |
| 8 C | Égalité, les deux à court mais pas autant (0 contre 1) → le moins de cartes perd | Test1 : 0, Test2 : 3, match nul : False, terminée : True | Test1 : 0, Test2 : 3, match nul : False, terminée : True | ✅ |
