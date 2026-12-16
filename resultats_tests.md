# Résultats des tests

Les tests se trouvent dans `tests.py`. Pour les lancer : `python tests.py`.

Chaque test affiche le **résultat attendu** et le **résultat obtenu**, puis vérifie avec `assert`
(si un test échoue, le programme s'arrête avec une erreur).

| N° | Test | Résultat attendu | Résultat obtenu | OK ? |
|---|---|---|---|---|
| 1 | Génération du paquet | 52 cartes, toutes différentes | 52 cartes, 52 différentes | ✅ |
| 2 | Distribution | 26 cartes chacun, paquet vide (0) | 26 et 26 cartes, paquet : 0 | ✅ |
| 3 | Comparaison de 2 cartes | *(à venir)* | | |
| 4 | Égalité (bataille) | *(à venir)* | | |
| 5 | Conservation du nombre total de cartes | *(à venir)* | | |
| 6 | Détection de fin de partie | *(à venir)* | | |
| 7 | Un joueur n'a pas assez de cartes pour la bataille | *(à venir)* | | |
| 8 | Les deux joueurs à court en même temps → match nul | *(à venir)* | | |
