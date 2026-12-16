# Jeu de la Bataille en Python (POO)

Mini-projet de cours (Exercice 4) : un programme Python, en **programmation orientée objet**,
pour jouer à **la bataille** dans la console avec un jeu de **52 cartes**.

## Suivi du projet

- **Journal du processus :** [`PROCESSUS.md`](PROCESSUS.md). C'est le document principal : chaque étape,
  chaque choix de règle, chaque problème rencontré et la solution apportée.
- **Registre des corrections :** [`CORRECTIONS.md`](CORRECTIONS.md). Chaque problème trouvé par les tests,
  la correction apportée et le lien du commit pour voir l'avant / après.
- **Tableau Trello :** https://trello.com/b/MjDXA8bh/projet-bataille-python-poo
  (les étapes faites et à faire, les blocages et leurs solutions, et les anomalies trouvées par les tests)
- **Historique Git :** l'onglet *Commits* de ce dépôt montre l'avancement étape par étape.

## Problèmes repérés et solutions

Les problèmes qu'on a anticipés ou rencontrés pendant le projet, et ce qu'on a décidé.
Le détail de chacun est dans le journal (lien dans la dernière colonne).

| Problème | Repéré quand ? | Solution | Détail |
|---|---|---|---|
| L'As est-il la carte la plus faible ou la plus forte ? (le sujet dit « de 1 à 13 ») | en lisant le sujet | l'As vaut 1 (choix n°1) | [voir](PROCESSUS.md#24-choix-n1--la-valeur-de-las) |
| Égalité alors qu'un joueur n'a plus assez de cartes : le programme planterait | avant de coder | le joueur qui ne peut pas faire la bataille perd (choix n°2) | [voir](PROCESSUS.md#25-choix-n2--un-joueur-na-plus-assez-de-cartes-pendant-une-bataille) |
| Une partie peut ne jamais se terminer (boucle infinie) | avant de coder | les joueurs peuvent arrêter avec `q` (choix n°3) | [voir](PROCESSUS.md#26-choix-n3--une-partie-qui-ne-se-termine-jamais) |
| Mélanger les cartes ramassées rendrait les tests imprévisibles | avant de coder | ordre fixe des cartes ramassées (choix n°4) | [voir](PROCESSUS.md#27-choix-n4--lordre-des-cartes-ramassées) |
| 6 pièges techniques : carte en double, total de 52, dessus du paquet, batailles en chaîne… | avant de coder | règles notées et vérifiées pendant les tests | [voir](PROCESSUS.md#étape-3--repérage-des-pièges-techniques) |
| Il faut toujours mélanger avant de distribuer | pendant la conception | deux méthodes séparées, appelées dans l'ordre (choix n°7) | [voir](PROCESSUS.md#classe-paquet) |
| « Et s'il n'y avait que des batailles à la suite ? » → les deux joueurs peuvent tomber à court **en même temps** | **pendant la programmation** | le moins de cartes perd, autant → match nul (choix n°10) | [voir](PROCESSUS.md#un-cas-oublié-découvert-pendant-la-programmation) |
| `range(1, 13)` oublierait les Rois ; `random.shuffle` renvoie `None` | pendant la programmation | `range(1, 14)` ; appeler `random.shuffle(...)` seul | [voir](PROCESSUS.md#fichier-paquetpy) |
| Plantage `IndexError: pop from empty list` pendant une bataille ; cartes en double si la table n'est pas vidée | pendant la programmation | méthode `manque_de_cartes()` ; vider la table après chaque ramassage | [voir](PROCESSUS.md#fichier-jeupy) |
| En tapant `q` dès le 1er tour, un joueur est déclaré gagnant | en jouant | règle gardée volontairement, limite connue (choix n°12) | [voir](PROCESSUS.md#une-remarque-faite-en-jouant-pour-la-première-fois) |

Les problèmes trouvés **grâce aux tests** sont notés à part, dans [`CORRECTIONS.md`](CORRECTIONS.md).

## Lancer une partie

```
python main.py
```

Le programme demande les noms des deux joueurs, puis joue les tours un par un :
appuyer sur **Entrée** pour jouer le tour suivant, ou taper **q** pour arrêter la partie.

## Organisation des fichiers

| Fichier | Contenu |
|---|---|
| `conception.md` | document de conception : règles, classes, attributs, méthodes, schéma |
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

*Dernière mise à jour : 16/12/2026*

**Projet**
- [x] Étape 1 : lecture du sujet
- [x] Étape 2 : règles du jeu et choix à faire
- [x] Étape 3 : repérage des pièges techniques
- [x] Étape 4 : conception orientée objet
- [x] Étape 5 : programmation (le jeu fonctionne)
- [x] Étape 6 : 8 tests, tous réussis ; 4 anomalies trouvées et corrigées (voir `CORRECTIONS.md`)
- [x] Document de conception (`conception.md`)
- [x] Étape 7 : bilan (à la fin de `PROCESSUS.md`)

**Organisation**
- [x] Dépôt Git et GitHub, avec un commit par étape (ajoutés après la programmation, voir `PROCESSUS.md`)
- [x] Registre des corrections (`CORRECTIONS.md`), créé avant les tests
- [x] Tableau Trello (lien en haut de cette page)

**Rendu**
- [ ] Archive ZIP (conception + fichiers Python + résultats des tests)
- [ ] Préparer l'oral
