# Document de conception : jeu de la Bataille en Python (POO)

Ce document décrit **la version finale** du programme : les règles appliquées, les classes,
leurs attributs et méthodes, et comment elles travaillent ensemble.
Le raisonnement complet (options envisagées, pourquoi chaque choix) est dans `PROCESSUS.md`.

---

## 1. Les règles du jeu appliquées

### 1.1 Règles de base

1. Le paquet de **52 cartes** (4 couleurs × 13 valeurs) est mélangé puis distribué : **26 cartes chacun**.
2. À chaque tour, les deux joueurs posent la carte du **dessus** de leur tas.
3. **La carte la plus forte gagne** : son joueur ramasse toutes les cartes de la table et les met **sous** son tas.
4. **Égalité → bataille** : chaque joueur pose une carte **face cachée**, puis une carte **face visible**.
   On compare les cartes visibles ; si c'est encore égal, on recommence. Le gagnant ramasse **toute** la table.
5. Une bataille fait partie du **même tour** : un tour se termine quand quelqu'un ramasse les cartes.

### 1.2 Valeur des cartes

| Carte | As | 2 à 10 | Valet | Dame | Roi |
|---|---|---|---|---|---|
| Valeur | 1 | leur numéro | 11 | 12 | 13 |

Seule la **valeur** compte pour gagner ; la **couleur** sert uniquement à l'affichage.

### 1.3 Règles qu'on a choisies nous-mêmes (le sujet ne les précise pas)

| N° | Situation | Règle choisie |
|---|---|---|
| 1 | Valeur de l'As | l'As vaut **1** : c'est la carte la plus faible (on suit le sujet, « de 1 à 13 ») |
| 2 et 9 | Égalité, mais un joueur a **moins de 2 cartes** (il ne peut pas faire la bataille) | il **perd** : l'adversaire ramasse la table **et** ses dernières cartes |
| 10 | Égalité, et **les deux** joueurs ont moins de 2 cartes | celui qui a **le moins** de cartes perd ; s'ils en ont **autant** → **match nul** |
| 3 et 12 | Une partie peut durer très longtemps | après chaque tour : **Entrée** pour continuer, **q** pour arrêter. Si on arrête : **le plus de cartes gagne** (autant → match nul) |
| 4 | Ordre des cartes ramassées | elles sont **mélangées** avant d'aller sous le tas *(choix revu pendant les tests : avec un ordre fixe, la plupart des parties ne se terminaient jamais)* |
| 8 | Noms des joueurs | demandés au début de la partie |

### 1.4 Fin de la partie

La partie se termine quand :
- un joueur n'a **plus de cartes** → l'autre gagne ;
- il y a **match nul** (règle n°10) ;
- les joueurs **tapent q** → le joueur qui a le plus de cartes gagne.

---

## 2. Les objets du jeu

**Méthode :** on a imaginé une vraie partie à une table et listé tout ce qu'on manipule.
Pour chaque élément, on s'est demandé : **« est-ce que ça existe tout seul, ou est-ce que ça décrit autre chose ? »**
- ce qui existe tout seul devient une **classe** ;
- ce qui décrit autre chose devient un **attribut**.

| Élément | Ce que ça devient |
|---|---|
| une carte | classe **`Carte`** |
| la couleur, la valeur | attributs de `Carte` |
| le paquet de 52 cartes (créé, mélangé, distribué) | classe **`Paquet`** |
| un joueur et son tas de cartes | classe **`Joueur`** |
| les cartes posées pendant un tour | une simple **liste `table`** dans `Jeu` (pas besoin de classe) |
| l'arbitre qui fait tourner la partie | classe **`Jeu`** |

---

## 3. Le détail des classes

### 3.1 Classe `Carte` (fichier `carte.py`)

**Rôle :** représenter une seule carte.

| Attribut | Type | Exemple |
|---|---|---|
| `couleur` | texte | `"cœur"` (cœur, carreau, trèfle ou pique) |
| `valeur` | nombre entier | `12` (de 1 à 13) |

| Méthode | Ce qu'elle fait |
|---|---|
| `__init__(couleur, valeur)` | crée la carte |
| `__str__()` | renvoie le nom lisible de la carte, par exemple `"Dame de cœur"` (utilisé par `print`) |
| `est_plus_forte_que(autre_carte)` | renvoie `True` si sa valeur est plus grande que celle de l'autre carte, sinon `False` |

Si aucune des deux cartes n'est plus forte que l'autre, c'est une **égalité**.

### 3.2 Classe `Paquet` (fichier `paquet.py`)

**Rôle :** le paquet de 52 cartes du début de la partie.

| Attribut | Type |
|---|---|
| `cartes` | liste d'objets `Carte` |

| Méthode | Ce qu'elle fait |
|---|---|
| `__init__()` | fabrique directement les **52 cartes** avec deux boucles (pour chaque couleur, pour chaque valeur de 1 à 13) |
| `melanger()` | mélange les cartes avec `random.shuffle` |
| `distribuer(joueur1, joueur2)` | donne les cartes **une à une, à tour de rôle**, jusqu'à ce que le paquet soit vide |

### 3.3 Classe `Joueur` (fichier `joueur.py`)

**Rôle :** un joueur et son tas de cartes.

| Attribut | Type | Remarque |
|---|---|---|
| `nom` | texte | pour l'affichage |
| `cartes` | liste d'objets `Carte` | **le dessus du tas = la fin de la liste** |

| Méthode | Ce qu'elle fait | En Python |
|---|---|---|
| `__init__(nom)` | crée un joueur avec un tas vide | `[]` |
| `recevoir_carte(carte)` | ajoute une carte **sur** le tas (distribution) | `append` |
| `jouer_carte()` | **retire** la carte du dessus et la renvoie | `pop()` |
| `ramasser(cartes_gagnees)` | **mélange** les cartes gagnées puis les met **sous** le tas | `random.shuffle` + `insert(0, ...)` |
| `nombre_de_cartes()` | renvoie le nombre de cartes du tas | `len` |

`recevoir_carte` et `ramasser` ajoutent toutes les deux des cartes, mais **pas au même endroit** :
au-dessus pendant la distribution, en dessous pendant la partie.

### 3.4 Classe `Jeu` (fichier `jeu.py`)

**Rôle :** l'arbitre. Il fait tourner la partie du début à la fin en utilisant les autres classes.

| Attribut | Explication |
|---|---|
| `joueur1`, `joueur2` | les deux objets `Joueur` |
| `table` | liste des cartes posées pendant le tour (elles s'accumulent en cas de bataille) |
| `numero_tour` | numéro du tour en cours, pour l'affichage |
| `match_nul` | `True` si la partie s'est terminée par un match nul |
| `afficher` | `True` : chaque tour est affiché (pour jouer) ; `False` : rien n'est affiché (pour les tests) |

| Méthode | Ce qu'elle fait |
|---|---|
| `__init__(nom1, nom2)` | crée les deux joueurs, une table vide, le compteur de tours |
| `preparer()` | crée le `Paquet`, le **mélange**, puis le **distribue** |
| `jouer_tour()` | joue un tour complet : chaque joueur pose une carte, comparaison, batailles éventuelles, le gagnant ramasse la table |
| `manque_de_cartes()` | appelée avant chaque bataille : vérifie que chacun a au moins 2 cartes, sinon applique les règles n°2, 9 et 10 |
| `partie_terminee()` | renvoie `True` s'il y a match nul ou si un joueur n'a plus de cartes |
| `texte_cartes(nombre)` | renvoie « 1 carte » ou « 5 cartes » (singulier pour 0 et 1) |
| `afficher_gagnant()` | affiche l'écran de fin : cartes de chaque joueur, cartes restées sur la table s'il y en a, et le gagnant ou le match nul |
| `lancer()` | la boucle principale : prépare la partie, puis joue les tours un par un en demandant « Entrée pour continuer, q pour arrêter » |

### 3.5 Fichier `main.py` (pas de classe)

Le point de départ du programme : il demande les noms des deux joueurs, crée un `Jeu` et appelle `lancer()`.
Les noms sont demandés **ici** (et pas dans `Joueur` ou `Jeu`) pour que les tests puissent créer
un jeu sans rien taper au clavier.

---

## 4. Le schéma des classes

```
                    main.py
                       │  crée un Jeu avec les deux noms, puis appelle lancer()
                       ▼
┌──────────────────────────────────────────┐
│                   Jeu                    │
├──────────────────────────────────────────┤
│ joueur1, joueur2 : Joueur                │
│ table : liste de Carte                   │
│ numero_tour, match_nul, afficher         │
├──────────────────────────────────────────┤
│ preparer()        jouer_tour()           │
│ manque_de_cartes() partie_terminee()     │
│ texte_cartes()    afficher_gagnant()     │
│ lancer()                                 │
└──────┬───────────────────────┬───────────┘
       │ utilise 1             │ a 2
       ▼                       ▼
┌──────────────────┐    ┌──────────────────────┐
│      Paquet      │    │        Joueur        │
├──────────────────┤    ├──────────────────────┤
│ cartes : liste   │    │ nom                  │
├──────────────────┤    │ cartes : liste       │
│ melanger()       │    ├──────────────────────┤
│ distribuer(j1,j2)│───▶│ recevoir_carte()     │
└────────┬─────────┘    │ jouer_carte()        │
         │ contient 52  │ ramasser()           │
         ▼              │ nombre_de_cartes()   │
┌──────────────────┐    └──────────┬───────────┘
│      Carte       │◀──────────────┘ a des cartes
├──────────────────┤
│ couleur, valeur  │
├──────────────────┤
│ __str__()        │
│ est_plus_forte_  │
│        que()     │
└──────────────────┘
```

La flèche entre `Paquet` et `Joueur` : pendant la distribution, le paquet **demande** au joueur de recevoir
chaque carte (`recevoir_carte`). Il ne touche jamais directement à la liste du joueur :
**chaque classe gère ses propres données**.

---

## 5. Comment les objets travaillent ensemble

### 5.1 Début de la partie

```
main.py ──▶ Jeu("Alice", "Bob")       crée 2 Joueur et une table vide
        ──▶ jeu.lancer()
               └─▶ preparer()
                     ├─▶ Paquet()                 crée les 52 Carte
                     ├─▶ paquet.melanger()
                     └─▶ paquet.distribuer(...)   26 cartes chacun (recevoir_carte)
```

### 5.2 Déroulement d'un tour (`jouer_tour`)

```
1. Chaque joueur joue la carte du dessus (jouer_carte) → elles vont sur la table
2. On compare (est_plus_forte_que) :
     - une carte est plus forte → son joueur ramasse toute la table (ramasser) → fin du tour
     - égalité → BATAILLE :
          a. manque_de_cartes() : si un joueur a moins de 2 cartes, la partie se règle ici
          b. chacun pose 1 carte cachée + 1 carte visible sur la table
          c. on compare les cartes visibles → retour à l'étape 2
3. La table est vidée pour le tour suivant
```

### 5.3 Boucle principale (`lancer`)

```
tant que la partie n'est pas terminée (partie_terminee) :
    jouer un tour
    afficher le nombre de cartes de chaque joueur
    si la partie n'est pas terminée : « Entrée pour continuer, q pour arrêter »
        si q → on arrête
afficher_gagnant()
```

---

## 6. Ce qui a changé par rapport à la conception de départ

La conception a été faite **avant** de coder (étapes 2 à 4 du journal). Certaines choses ont été ajoutées
ou modifiées **pendant la programmation ou les tests** :

| Changement | Quand | Pourquoi |
|---|---|---|
| attribut `match_nul` et règle n°10 | programmation | cas oublié : les deux joueurs à court en même temps |
| méthode `manque_de_cartes()` | programmation | éviter le plantage `IndexError: pop from empty list` pendant une bataille |
| `ramasser` mélange les cartes (choix n°4 revu) | tests (anomalie n°1) | avec un ordre fixe, 8 parties sur 10 ne se terminaient jamais |
| attribut `afficher` | tests (anomalie n°2) | le test 5 affichait 5 099 lignes |
| `afficher_gagnant` affiche les cartes restées sur la table | tests (anomalie n°3) | en cas de match nul, des cartes restaient sur la table sans être affichées |
| méthode `texte_cartes()` | tests (anomalie n°4) | l'écran affichait « 1 cartes » |

Détails : `PROCESSUS.md` (étapes 5 et 6) et `CORRECTIONS.md`.
