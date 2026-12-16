# Jeu de la Bataille en Python (POO)

Mini-projet de cours (Exercice 4) : un programme Python, en **programmation orientée objet**,
pour jouer à **la bataille** dans la console avec un jeu de **52 cartes**.

## Suivi du projet

- **Journal du processus :** [`PROCESSUS.md`](PROCESSUS.md). C'est le document principal : chaque étape,
  chaque choix de règle, chaque problème rencontré et la solution apportée.
- **Registre des corrections :** [`CORRECTIONS.md`](CORRECTIONS.md). Chaque problème trouvé par les tests,
  la correction apportée et le lien du commit pour voir l'avant / après.
- **Tableau Trello :** *(lien à ajouter)*
- **Historique Git :** l'onglet *Commits* de ce dépôt montre l'avancement étape par étape.

## Lancer une partie

```
python main.py
```

Le programme demande les noms des deux joueurs, puis joue les tours un par un :
appuyer sur **Entrée** pour jouer le tour suivant, ou taper **q** pour arrêter la partie.

## Organisation des fichiers

| Fichier | Contenu |
|---|---|
| `PROCESSUS.md` | journal détaillé du projet (étapes, choix, blocages et solutions) |
| `CORRECTIONS.md` | registre des corrections faites après les tests (avec liens avant / après) |
| `carte.py` | classe `Carte` : une couleur et une valeur (1 à 13) |
| `joueur.py` | classe `Joueur` : un nom et un tas de cartes |
| `paquet.py` | classe `Paquet` : création, mélange et distribution des 52 cartes |
| `jeu.py` | classe `Jeu` : l'arbitre qui fait tourner la partie |
| `main.py` | point de départ du programme |
| `tests.py` | les tests (lancer avec `python tests.py`) |
| `resultats_tests.md` | tableau des tests : résultat attendu / obtenu / OK ? |

## Avancement

- [x] Étape 1 : lecture du sujet
- [x] Étape 2 : règles du jeu et choix à faire
- [x] Étape 3 : repérage des pièges techniques
- [x] Étape 4 : conception orientée objet
- [x] Étape 5 : programmation (le jeu fonctionne)
- [ ] Étape 6 : tests (8 tests prévus) et résultats
- [ ] Document de conception (`conception.md`)
- [ ] Étape 7 : bilan
- [ ] Archive ZIP du rendu
