# Journal du processus : création du jeu de la Bataille

Ce document raconte **comment** le projet a été construit, étape par étape :
ce qu'on a fait, dans quel ordre, pourquoi, et les choix qu'on a dû faire.

---

## Étape 1 : Lecture et compréhension du sujet

Avant d'écrire la moindre ligne de code, j'ai lu le sujet pour séparer :

**Ce qui est imposé :**
- un jeu de **52 cartes**, chaque carte ayant une **couleur** (cœur, carreau, trèfle, pique) et une **valeur** (de 1 à 13) ;
- le jeu de **la bataille**, entre **deux joueurs** ;
- utiliser la **programmation orientée objet** (des classes) ;
- jouer dans la **console** (pas d'interface graphique) ;
- rendre : un document de conception, les fichiers Python et les résultats des tests.

**Ce qui est libre :**
- l'organisation du programme (combien de classes, quels fichiers) ;
- certaines règles précises du jeu, que le sujet ne détaille pas → **il faut les choisir nous-mêmes** (voir étape 2).

**Ce que le programme doit savoir faire :**
générer le paquet → le mélanger → distribuer → jouer un tour → gérer l'égalité → enchaîner les tours → trouver le gagnant.

---

## Étape 2 : Réflexion sur les règles du jeu

### 2.1 Les règles de base de la bataille

1. On mélange les 52 cartes et on les distribue : **26 cartes chacun**.
2. À chaque tour, les deux joueurs retournent la carte du dessus de leur paquet.
3. **La carte la plus forte gagne** : son joueur ramasse les deux cartes et les met **sous** son paquet.
4. Si les deux cartes ont **la même valeur**, c'est **la bataille** : chaque joueur pose une carte
   face cachée, puis une carte face visible. La plus forte des cartes visibles remporte **toutes**
   les cartes posées sur la table. Si c'est encore égal, on recommence.
5. La partie se termine quand un joueur **n'a plus de cartes** : l'autre a gagné.

### 2.2 Les valeurs des cartes

| Carte  | Valeur |
|--------|--------|
| As     | 1      |
| 2 à 10 | leur numéro |
| Valet  | 11     |
| Dame   | 12     |
| Roi    | 13     |

La **couleur** ne compte pas pour savoir qui gagne : seule la valeur compte.

### 2.3 Discussion des règles à appliquer dans les différents cas de figure

**Ce qu'on fait dans cette partie, et pourquoi :**

Avant de coder, on a pris le temps de **discuter et de fixer les règles de base** que notre programme
va appliquer dans **tous les cas de figure** qui peuvent arriver pendant une partie.

C'est une étape importante, pour trois raisons :
- **le sujet ne précise pas tout** : certaines situations ne sont pas expliquées, donc c'est à nous de décider ;
- **un ordinateur ne sait pas improviser** : quand deux humains jouent et tombent sur un cas bizarre,
  ils se mettent d'accord sur le moment. Un programme, lui, doit savoir **à l'avance** quoi faire dans chaque situation,
  sinon il fait n'importe quoi ou il **plante** ;
- **décider avant de coder évite de tout réécrire après** : si on découvre un cas oublié en plein milieu
  du code, il faut souvent modifier plusieurs morceaux déjà écrits.

Pour chaque cas, on a suivi la même méthode :
1. identifier **le problème** (la situation qui pose question) ;
2. lister **les options possibles** ;
3. prendre **une décision** ;
4. expliquer **pourquoi** on a choisi cette option.

Les décisions sont présentées ci-dessous, une par une.

### 2.4 Choix n°1 : la valeur de l'As

**Le problème :** dans la vraie bataille, l'As est la carte **la plus forte**. Mais le sujet dit
que les valeurs vont **de 1 à 13**, donc l'As vaudrait 1, ce qui en fait la carte **la plus faible**.

**Les deux options envisagées :**
- **Option A :** l'As vaut 1, c'est la carte la plus faible (on suit le sujet à la lettre).
- **Option B :** l'As est la plus forte (vraie règle, mais il faut un cas spécial dans le code).

**Décision : option A, l'As vaut 1.**

**Pourquoi :**
- ça respecte exactement le sujet (valeurs de 1 à 13) ;
- le code reste simple : pour comparer deux cartes, il suffit de comparer deux nombres avec `>` ;
- pas de cas spécial à gérer, donc moins de risques de bug.

### 2.5 Choix n°2 : un joueur n'a plus assez de cartes pendant une bataille

**Le problème :** pour faire une bataille, chaque joueur doit poser **2 cartes** (une face cachée,
une face visible). Que se passe-t-il s'il y a égalité alors qu'un joueur n'a plus que 0 ou 1 carte ?
Si on ne prévoit rien, le programme va essayer de prendre une carte dans un paquet vide, et **il va planter**.

**Les deux options envisagées :**
- **Option A :** le joueur qui n'a pas assez de cartes pour faire la bataille **perd la partie**.
- **Option B :** il joue avec les cartes qui lui restent (par exemple, sa dernière carte sert directement de carte visible).

**Décision : option A, il perd la partie.**

**Pourquoi :**
- c'est simple à coder : avant chaque bataille, on vérifie juste que chaque joueur a **au moins 2 cartes** ;
- la règle est claire et facile à expliquer ;
- l'option B demande de gérer plusieurs petits cas différents, donc plus de risques d'erreurs.

### 2.6 Choix n°3 : une partie qui ne se termine jamais

**Le problème :** la bataille est un jeu de pur hasard, personne ne fait de choix. Les cartes peuvent
passer d'un joueur à l'autre puis revenir, encore et encore, sans que personne n'arrive jamais à 0 carte.
Exemple simplifié avec 2 cartes chacun :

```
Joueur 1 : [5, 9]      Joueur 2 : [7, 3]
Tour 1 : 5 contre 7 → J2 gagne     J1 : [9]        J2 : [3, 7, 5]
Tour 2 : 9 contre 3 → J1 gagne     J1 : [9, 3]     J2 : [7, 5]
Tour 3 : 9 contre 7 → J1 gagne     J1 : [3, 9, 7]  J2 : [5]
Tour 4 : 3 contre 5 → J2 gagne     J1 : [9, 7]     J2 : [5, 3]
...
```

Notre programme répète les tours dans une boucle (« tant que les deux joueurs ont des cartes, on joue »).
Si la partie ne se termine jamais, **la boucle tourne à l'infini** et le programme ne s'arrête plus.

**Les options envisagées :**
- **Option A :** fixer un **nombre maximum de tours** (par exemple 1000). Arrivé là, on arrête automatiquement.
- **Option B :** ne rien prévoir, et l'utilisateur arrête le programme de force (Ctrl+C). Pas propre.
- **Option C :** laisser **les joueurs décider** : à chaque tour, ils peuvent continuer ou **abandonner / arrêter la partie**.

**Décision : option C, les joueurs peuvent arrêter la partie quand ils veulent.**

Après chaque tour, le programme demande :
« Appuyez sur Entrée pour jouer le tour suivant, ou tapez q pour arrêter la partie. »

**Pourquoi :**
- une limite fixe comme 1000 tours est **arbitraire** : pourquoi 1000 et pas 500 ou 5000 ?
  Ce sont plutôt les joueurs qui savent quand ils en ont assez ;
- ça règle le problème de la partie infinie : la boucle s'arrête soit quand un joueur n'a plus de cartes,
  soit quand les joueurs décident d'arrêter ;
- ça permet aussi de **suivre la partie tour par tour** dans la console, comme le demande le sujet ;
- c'est simple à coder avec `input()`.

**Inconvénient accepté :** une partie peut durer plusieurs centaines de tours, donc il faut appuyer
souvent sur Entrée. Mais les joueurs peuvent arrêter à tout moment.

**Qui gagne si on arrête la partie ?** Le joueur qui a **le plus de cartes** à ce moment-là.
S'ils en ont autant, c'est **match nul**.

**Résumé : la partie peut donc se terminer de 3 façons :**
1. un joueur n'a plus de cartes → l'autre gagne (fin normale) ;
2. un joueur n'a pas assez de cartes pour faire une bataille → il perd (choix n°2) ;
3. les joueurs arrêtent la partie → celui qui a le plus de cartes gagne, ou match nul (choix n°3).

### 2.7 Choix n°4 : l'ordre des cartes ramassées

**Le problème :** quand un joueur gagne un tour, il met les cartes gagnées **sous** son paquet.
Mais dans quel ordre ? Ça paraît un détail, mais l'ordre des cartes sous le paquet
change toute la suite de la partie.

**Les deux options envisagées :**
- **Option A :** toujours **le même ordre** : d'abord la carte du joueur 1, puis celle du joueur 2.
  Pour une bataille, toutes les cartes de la table dans l'ordre où elles ont été posées.
- **Option B :** **mélanger** les cartes gagnées (avec `random.shuffle`) avant de les mettre sous le paquet.

**Au départ, on préférait l'option B**, parce qu'elle rend le jeu **plus aléatoire et plus intéressant** :
l'ordre change à chaque fois, et les parties qui tournent en boucle deviennent beaucoup plus rares.

**Décision finale : option A, toujours le même ordre.**

**Pourquoi on a changé d'avis :**
- on a choisi cette option **pour rendre les tests plus simples** : avec un ordre fixe, le résultat est **prévisible**.
  Si on prépare une situation de départ (des cartes choisies à la main), on peut savoir **à l'avance**
  ce que doit contenir le paquet de chaque joueur après un tour, puis vérifier que le programme donne bien ce résultat ;
- avec l'option B, le résultat change à chaque exécution, donc impossible d'écrire « résultat attendu » précisément ;
- le hasard est déjà présent dans le jeu grâce au **mélange du paquet au début de la partie**.

**Amélioration possible plus tard :** passer à l'option B une fois que tout est testé et validé
(ça ne demanderait qu'une ligne de code en plus).

> **Mise à jour (16/12/2026, pendant les tests) : choix revu, on passe à l'option B.**
> Le test 5 a montré qu'avec l'ordre fixe, **8 parties sur 10 ne se terminaient jamais** (plus de 1000 tours).
> On mélange donc maintenant les cartes ramassées. Détails : `CORRECTIONS.md`, anomalie n°1.

---

## Étape 3 : Repérage des pièges techniques

**Ce qu'on fait dans cette partie, et pourquoi :**

À l'étape 2, on a réglé les pièges **de règles** (ce que le jeu doit faire dans chaque situation).
Ici, on cherche les pièges **techniques** : les endroits où le **code** peut se tromper
même si les règles sont claires. Les repérer **avant** de coder permet de faire attention
au bon moment, et de savoir quoi vérifier pendant les tests (étape 6).

### Piège n°1 : une carte jouée doit être retirée du paquet

Quand un joueur pose une carte, il faut la **retirer** de son paquet, pas juste la regarder.
Sinon, elle reste dans son paquet **et** elle est gagnée par un joueur : elle est en double.
→ On utilisera une méthode qui **enlève** la carte de la liste et la renvoie (`pop`).

### Piège n°2 : le nombre total de cartes doit toujours être 52

À tout moment : cartes du joueur 1 + cartes du joueur 2 + cartes sur la table = **52**.
Si ce n'est pas le cas, une carte a été perdue ou dupliquée quelque part.
→ Ce sera un de nos tests principaux (« conservation du nombre total de cartes »).

### Piège n°3 : où est « le dessus du paquet » ?

Un paquet de cartes sera une **liste Python**. Il faut décider une fois pour toutes
quel bout de la liste est le dessus, et s'y tenir partout dans le code.

**Décision : le dessus du paquet, c'est la fin de la liste.**

Conséquences :
- pour **poser** la carte du dessus, on prend le dernier élément : `paquet.pop()` ;
- pour mettre des cartes **sous** le paquet (cartes gagnées), on les ajoute **au début** de la liste : `paquet.insert(0, carte)`.

Il faudra faire attention : comme on ajoute au début, chaque nouvelle carte ajoutée passe **en dessous**
de la précédente. Il faudra donc bien vérifier que l'ordre obtenu correspond à notre choix n°4.

### Piège n°4 : plusieurs batailles d'affilée

Après une égalité, la bataille peut donner **une nouvelle égalité**, puis encore une autre…
Les cartes posées doivent donc **s'accumuler sur la table** jusqu'à ce qu'un joueur gagne,
et le gagnant ramasse **tout**. Il faut aussi revérifier à chaque nouvelle bataille
que les joueurs ont encore assez de cartes (choix n°2).

### Piège n°5 : on compare la valeur, pas la couleur

Un 7 de cœur contre un 7 de pique, c'est **une égalité**. La couleur ne sert qu'à afficher la carte.
→ Lors de la comparaison, on n'utilise que l'attribut `valeur`.

### Piège n°6 : le paquet doit contenir 52 cartes toutes différentes

4 couleurs × 13 valeurs = 52 cartes, **sans doublon et sans oubli**.
→ On créera le paquet avec deux boucles (une pour les couleurs, une pour les valeurs),
et on le vérifiera dans les tests (« génération du paquet de cartes »).

## Étape 4 : Conception orientée objet

### 4.1 Trouver les objets du jeu

**Méthode utilisée :** on s'est imaginé une vraie partie de bataille, à une table,
et on a listé tout ce qu'on manipule. Ma première liste était :
« les cartes, les cartes par joueur, les cartes jouées, les couleurs, les valeurs de 1 à 13 ».

**Ce qu'on a appris :** tout ne devient pas une classe. Il faut faire la différence entre :
- un **objet**, qui existe tout seul → il devient une **classe** ;
- une **information** qui sert à décrire un objet → elle devient un **attribut** de cette classe.

Question qu'on s'est posée pour chaque élément :
**« Est-ce que cette chose existe toute seule, ou est-ce qu'elle décrit autre chose ? »**

| Élément de ma liste | Objet ou information ? | Ce que ça devient |
|---|---|---|
| les cartes | objet (on peut la tenir dans la main) | **classe `Carte`** |
| les couleurs | information qui décrit une carte | attribut `couleur` de `Carte` |
| les valeurs de 1 à 13 | information qui décrit une carte | attribut `valeur` de `Carte` |
| les cartes par joueur | c'est surtout le **joueur** qui a des cartes | **classe `Joueur`**, avec une liste de cartes |
| les cartes jouées | simplement des cartes posées sur la table | une **liste `table`** (pas besoin de classe, elle ne fait rien de spécial) |

**Ce qui manquait dans ma liste :**
- **le paquet de 52 cartes** du début : on le crée, on le mélange, on le distribue.
  Ça fait 3 actions, donc il mérite sa propre **classe `Paquet`** ;
- **la partie elle-même** : il faut un « arbitre » qui fait jouer les tours, compare les cartes,
  gère les batailles, demande si on continue et annonce le gagnant → **classe `Jeu`**.

### 4.2 Les 4 classes retenues et leurs liens

```
Jeu  (l'arbitre, il fait tourner la partie)
 ├── utilise un Paquet  (crée, mélange, distribue les 52 cartes)
 ├── a 2 Joueurs        (chacun a sa liste de cartes)
 └── a une table        (liste des cartes posées pendant le tour)

Carte  (une couleur + une valeur), utilisée par toutes les autres classes
```

### 4.3 Détail de chaque classe

#### Classe `Carte`

**Rôle :** représenter une seule carte du jeu.

**Attributs (ce qu'une carte a) :**

| Attribut | Type | Exemple | Explication |
|---|---|---|---|
| `couleur` | texte | `"cœur"` | une des 4 couleurs : cœur, carreau, trèfle, pique |
| `valeur` | nombre entier | `12` | de 1 (As) à 13 (Roi) |

Une carte ne sait pas à qui elle appartient ni si elle est sur la table : ce n'est pas son rôle.

**Méthodes (ce qu'une carte fait) :**

| Méthode | Ce qu'elle fait | Exemple |
|---|---|---|
| afficher la carte (`__str__`) | renvoie le nom de la carte en texte lisible | `Dame de cœur` |
| `est_plus_forte_que(autre_carte)` | renvoie `True` si cette carte a une valeur plus grande que l'autre, sinon `False` | 12 contre 7 → `True` |

Pour l'affichage : 1 → `As`, 2 à 10 → le numéro, 11 → `Valet`, 12 → `Dame`, 13 → `Roi`.

**Choix n°5 : qui compare deux cartes ?**

- **Option A :** c'est la classe `Jeu` qui compare elle-même les deux valeurs.
- **Option B :** c'est la carte qui sait se comparer à une autre, grâce à la méthode `est_plus_forte_que`.

**Décision : option B.**

**Pourquoi :**
- c'est plus dans l'esprit de la **programmation orientée objet** : chaque objet s'occupe de ce qui le concerne,
  et comparer des cartes, ça concerne les cartes ;
- ça rend **le test de comparaison très simple** : on crée deux cartes et on appelle la méthode,
  sans avoir besoin de lancer une partie ;
- ça ne demande que deux lignes de code en plus.

**Comment le `Jeu` saura qui gagne un tour** (avec la carte `c1` du joueur 1 et la carte `c2` du joueur 2) :
- si `c1` est plus forte que `c2` → le joueur 1 gagne ;
- sinon, si `c2` est plus forte que `c1` → le joueur 2 gagne ;
- sinon → aucune n'est plus forte que l'autre, donc **égalité** → bataille.

#### Classe `Paquet`

**Rôle :** représenter le paquet de 52 cartes du début de la partie.

**Attributs :**

| Attribut | Type | Explication |
|---|---|---|
| `cartes` | liste d'objets `Carte` | les cartes du paquet |

**Méthodes :**

| Méthode | Ce qu'elle fait |
|---|---|
| création (`__init__`) | fabrique directement les 52 cartes, avec deux boucles : pour chaque couleur, pour chaque valeur de 1 à 13, on crée une `Carte` |
| `melanger()` | mélange la liste des cartes avec `random.shuffle` |
| `distribuer(joueur1, joueur2)` | donne les cartes aux deux joueurs, une chacun à tour de rôle, jusqu'à ce que le paquet soit vide |

**Pourquoi le paquet se remplit dès sa création :** un paquet vide ne sert à rien dans notre jeu.
Comme ça, on ne peut pas oublier de le remplir.

**Choix n°6 : comment distribuer les cartes ?**

- **Option A :** une carte chacun à tour de rôle, comme dans la vraie vie (boucle `while` + `pop()`).
- **Option B :** couper le paquet en deux (26 premières cartes au joueur 1, 26 autres au joueur 2),
  avec le découpage de liste `cartes[:26]`.

**Décision : option A, une carte chacun à tour de rôle.**

**Pourquoi :** c'est comme dans la vraie vie, et ça n'utilise que des notions qu'on connaît déjà
(`while`, `pop`, `append`). Le découpage de liste est une notion nouvelle pour moi.

**Choix n°7 : qui s'occupe de mélanger avant la distribution ?**

On a fait remarquer qu'**il faut toujours mélanger avant de distribuer**, sinon la partie serait
toujours la même. La question était donc : qui s'en occupe ?

- **Option A :** deux méthodes séparées, `melanger()` puis `distribuer()`, que le `Jeu` appelle dans le bon ordre.
- **Option B :** `distribuer()` mélange toute seule avant de donner les cartes.

**Décision : option A, deux méthodes séparées.**

**Pourquoi :**
- le sujet présente bien « mélanger » et « distribuer » comme **deux étapes différentes** ;
- **pour les tests** : si on distribue un paquet **non mélangé**, on sait exactement quelles cartes
  chaque joueur doit recevoir, donc on peut écrire un résultat attendu précis ;
- c'est le `Jeu` qui garantit l'ordre au début de la partie : **créer le paquet → mélanger → distribuer**.

#### Classe `Joueur`

**Rôle :** représenter un des deux joueurs et son tas de cartes.

**Attributs :**

| Attribut | Type | Exemple | Explication |
|---|---|---|---|
| `nom` | texte | `"Mohamed"` | pour savoir qui joue dans l'affichage |
| `cartes` | liste d'objets `Carte` | | son tas de cartes ; **le dessus = la fin de la liste** (piège n°3) |

**Méthodes :**

| Méthode | Ce qu'elle fait | En code |
|---|---|---|
| `recevoir_carte(carte)` | ajoute une carte à son tas pendant la distribution | `append` |
| `jouer_carte()` | **retire** la carte du dessus de son tas et la renvoie (piège n°1) | `pop()` |
| `ramasser(cartes_gagnees)` | met les cartes gagnées **sous** son tas | `insert(0, ...)` |
| `nombre_de_cartes()` | renvoie le nombre de cartes qu'il lui reste | `len` |

**À quoi sert `nombre_de_cartes()` :**
- savoir si un joueur n'a plus de cartes (fin de partie) ;
- savoir s'il a au moins 2 cartes pour faire une bataille (choix n°2) ;
- savoir qui a le plus de cartes si on arrête la partie (choix n°3) ;
- vérifier dans les tests que le total fait toujours 52 (piège n°2).

**Pourquoi deux méthodes différentes (`recevoir_carte` et `ramasser`) alors que les deux ajoutent des cartes ?**
- à la distribution, on peut ajouter au bout de la liste, puisque le paquet est déjà mélangé ;
- les cartes gagnées doivent aller **sous** le tas, donc au **début** de la liste.
  Si on les mettait au bout, le joueur rejouerait tout de suite les cartes qu'il vient de gagner,
  et ce ne serait plus les règles de la bataille.

> **À dire à l'oral :** « Remarquez bien que `recevoir_carte` et `ramasser` sont **deux méthodes différentes**,
> alors que les deux ajoutent des cartes au tas du joueur. Ce n'est pas un doublon : `recevoir_carte` ajoute
> au **dessus** (fin de la liste, avec `append`) pendant la distribution, et `ramasser` ajoute **en dessous**
> (début de la liste, avec `insert(0, ...)`) pendant la partie. Si on avait utilisé une seule méthode avec `append`,
> le joueur rejouerait tout de suite les cartes qu'il vient de gagner, et le jeu ne respecterait plus les règles. »

**Choix n°8 : les noms des joueurs**

- **Option A :** demander les noms au début de la partie avec `input()`.
- **Option B :** des noms fixes, « Joueur 1 » et « Joueur 2 ».

**Décision : option A, on demande les noms.**

**Pourquoi :** c'est plus vivant, et l'utilisateur suit plus facilement la partie avec de vrais noms.

**Détail important :** ce n'est **pas** la classe `Joueur` qui fait le `input()`.
On demande le nom **avant**, puis on le donne au joueur quand on le crée : `Joueur("Mohamed")`.
Comme ça, dans les tests, on peut créer des joueurs directement (`Joueur("Test1")`)
sans que le programme s'arrête pour demander quelque chose au clavier.

#### Classe `Jeu` (l'arbitre)

**Rôle :** faire tourner la partie du début à la fin, en utilisant toutes les autres classes.

**Attributs :**

| Attribut | Explication |
|---|---|
| `joueur1`, `joueur2` | les deux objets `Joueur` |
| `table` | liste des cartes posées pendant le tour en cours ; elles s'accumulent en cas de bataille (piège n°4) |
| `numero_tour` | numéro du tour en cours, pour l'affichage (« Tour 12 ») |
| `match_nul` | `True` si la partie s'est terminée par un match nul *(ajouté pendant la programmation, voir choix n°10)* |
| `afficher` | `True` : on affiche chaque tour (pour jouer) ; `False` : rien n'est affiché (pour les tests) *(ajouté pendant les tests, voir `CORRECTIONS.md`, anomalie n°2)* |

**Méthodes :**

| Méthode | Ce qu'elle fait |
|---|---|
| création (`__init__`) | reçoit les deux noms, crée les deux joueurs et une table vide |
| `preparer()` | crée le paquet → le mélange → le distribue (choix n°7) |
| `jouer_tour()` | chaque joueur pose une carte, on compare, on gère les batailles, le gagnant ramasse la table |
| `partie_terminee()` | renvoie `True` si un des joueurs n'a plus de cartes |
| `afficher_gagnant()` | annonce le gagnant, ou match nul (choix n°3) ; affiche aussi les cartes restées sur la table s'il y en a *(ajouté pendant les tests, anomalie n°3)* |
| `texte_cartes(nombre)` | renvoie « 1 carte » ou « 5 cartes » *(ajoutée pendant les tests, anomalie n°4)* |
| `lancer()` | la boucle principale : prépare la partie, puis joue les tours un par un en demandant à chaque fois « Entrée pour continuer, q pour arrêter » |

**Déroulement d'un tour (`jouer_tour`) :**

```
1. Chaque joueur joue sa carte du dessus → elles vont sur la table
2. On compare les deux cartes :
     - une est plus forte → son joueur ramasse toute la table → fin du tour
     - égalité → BATAILLE :
          a. on vérifie que chacun a au moins 2 cartes (choix n°2)
          b. chacun pose 1 carte cachée + 1 carte visible sur la table
          c. on compare les 2 cartes visibles → on recommence à l'étape 2
3. La table est vidée pour le tour suivant
```

**Choix n°9 : comment coder « le joueur qui ne peut pas faire la bataille perd la partie » (choix n°2) ?**

- **Option A :** ajouter un attribut spécial (par exemple `perdant`) qu'on remplit quand ça arrive.
  Mais alors `partie_terminee()` et `afficher_gagnant()` doivent aussi vérifier cet attribut :
  c'est un cas spécial de plus à gérer à plusieurs endroits.
- **Option B :** l'adversaire **ramasse tout** : la table **et** les dernières cartes du joueur qui ne peut pas suivre.
  Ce joueur se retrouve à **0 carte**, et c'est la règle normale (« un joueur n'a plus de cartes → l'autre gagne »)
  qui termine la partie.

**Décision : option B.**

**Pourquoi :**
- le résultat est exactement le même (le joueur perd la partie), mais **sans cas spécial** dans le code ;
- **aucune carte ne disparaît** : le total reste toujours à 52 (piège n°2), donc le test de conservation marche toujours ;
- toutes les fins de partie « par manque de cartes » passent par la même vérification : `partie_terminee()`.

**Tous les cas de fin de partie, vérifiés un par un :**

On a fait attention à ne pas oublier le cas **le plus simple** : un joueur pose sa **dernière carte**
pendant un tour normal, et elle est **plus petite** que celle de l'adversaire. Il perd sa carte,
il a 0 carte → la partie est finie. C'est pour ça qu'on vérifie `partie_terminee()` **après chaque tour**.

| Situation | Ce qui se passe | Fin de partie ? |
|---|---|---|
| Un joueur pose sa dernière carte et elle est **plus petite** | il perd sa carte → 0 carte | **Oui**, l'adversaire gagne |
| Un joueur pose sa dernière carte et elle est **plus forte** | il ramasse les 2 cartes → il en a 2 | Non, la partie continue |
| Un joueur pose sa dernière carte et c'est une **égalité** | il a 0 carte, il ne peut pas faire la bataille → l'adversaire ramasse tout (choix n°9) | **Oui**, l'adversaire gagne |
| Égalité et un joueur n'a plus qu'**1 carte** | il ne peut pas poser 2 cartes → l'adversaire ramasse tout, y compris sa dernière carte | **Oui**, l'adversaire gagne |
| Égalité et **les deux** joueurs n'ont plus assez de cartes *(cas ajouté pendant la programmation, voir choix n°10)* | celui qui a le moins de cartes perd ; s'ils en ont autant → match nul | **Oui** |
| Les joueurs tapent **q** | on arrête et on compare le nombre de cartes | **Oui** : le plus de cartes gagne, ou match nul (choix n°3) |

## Étape 5 : Programmation bloc par bloc

**Méthode :** on a écrit le programme **petit bloc par petit bloc**, en commençant par la classe
la plus simple (`Carte`), dont toutes les autres dépendent. Pour chaque bloc : on lit le code,
on comprend ce qu'il fait, on le colle, et on vérifie avant de passer au suivant.

### Fichier `carte.py`

**Bloc 1 : la classe `Carte` et `__init__`.**
Crée une carte avec une couleur et une valeur, rangées dans les attributs `self.couleur` et `self.valeur`.
Notion importante comprise : `self` désigne l'objet en train d'être créé ; le paramètre `couleur`
disparaît à la fin de `__init__`, alors que l'attribut `self.couleur` reste dans la carte.

**Bloc 2 : la méthode `__str__` (affichage).**
Renvoie le nom lisible de la carte (`Dame de cœur`). Python l'appelle automatiquement lors d'un `print(carte)`.
Des `if / elif` transforment 1, 11, 12, 13 en As, Valet, Dame, Roi ; `str()` transforme les autres valeurs
en texte pour pouvoir les coller avec `+`.

**Bloc 3 : la méthode `est_plus_forte_que`.**
Renvoie `True` si la valeur de la carte est plus grande que celle de l'autre carte, sinon `False`.
Une seule ligne : `return self.valeur > autre_carte.valeur` (la comparaison donne directement `True` ou `False`).
Si aucune des deux cartes n'est plus forte que l'autre, c'est une égalité.

### Ordre des fichiers

Après `carte.py`, on a choisi d'écrire **`joueur.py` avant `paquet.py`**, parce que la méthode
`distribuer` du paquet a besoin des joueurs pour leur donner les cartes.
On code toujours **d'abord ce dont les autres ont besoin**.

### Fichier `joueur.py`

**Bloc 1 : `__init__`, `recevoir_carte` et `jouer_carte`.**
Un joueur est créé avec un nom et un tas vide (`[]`). `recevoir_carte` ajoute une carte sur le dessus
avec `append` (fin de la liste). `jouer_carte` utilise `pop()`, qui **retire et renvoie** la carte du dessus
en une seule opération : c'est comme ça qu'on évite le piège n°1 (carte en double).

**Bloc 2 : `ramasser` et `nombre_de_cartes`.**
`ramasser` reçoit la liste des cartes gagnées et les place une par une **sous** le tas avec `insert(0, carte)`.
Si la table contient `[A, B, C]`, le tas devient `[C, B, A, ...]` : comme on joue par la fin de la liste,
le joueur rejouera plus tard A, puis B, puis C, dans l'ordre où elles ont été posées (ordre fixe, choix n°4).
`nombre_de_cartes` renvoie `len(self.cartes)`.

#### Un cas oublié, découvert pendant la programmation

**En codant ce bloc** (la méthode `ramasser`, qui gère les cartes gagnées après un tour ou une bataille),
je me suis posé une question : **et s'il n'y avait que des batailles à la suite ?**
Par exemple, les deux joueurs posent 2 et 2, puis 6 et 6, puis 4 et 4… indéfiniment ?

**Première analyse : ça ne peut pas être infini.**
Pendant une suite de batailles, personne ne ramasse rien : les cartes s'accumulent sur la table.
Chaque bataille coûte 2 cartes à chaque joueur (une cachée + une visible). Le nombre de cartes étant limité,
un tas finit forcément par se vider. Avec 26 cartes au départ : 1 carte pour le premier coup,
puis 2 par bataille → au maximum **12 batailles d'affilée**, ensuite le choix n°2 s'applique.

**Mais ça nous a fait découvrir un nouveau cas :** dans cet exemple, les deux joueurs perdent leurs cartes
**au même rythme**. Ils peuvent donc arriver à court de cartes **en même temps**.
Or notre choix n°2 dit « le joueur qui n'a pas assez de cartes perd »… et là, **les deux** n'en ont pas assez.
Sans rien prévoir, le code vérifierait sûrement le joueur 1 en premier et le ferait perdre **à chaque fois** :
le programme ne planterait pas, mais ce serait **injuste**.

**Choix n°10 : les deux joueurs n'ont plus assez de cartes pour la bataille en même temps**

- **Option A :** celui qui a **le moins de cartes** perd ; s'ils en ont **autant**, c'est **match nul**.
- **Option B :** ne pas gérer ce cas (très rare) et l'indiquer comme une limite connue du programme.

**Décision : option A.**

**Pourquoi :**
- c'est **juste** : on ne fait pas perdre un joueur juste parce qu'il s'appelle « joueur 1 » ;
- ça ne demande que quelques lignes en plus dans la classe `Jeu` ;
- on a décidé de **le prendre en compte** même si c'est rare, parce qu'un programme doit savoir quoi faire
  dans **tous** les cas, et pas seulement dans les cas courants.

**Ce que ça nous a appris :** même après une conception soignée (étapes 2 à 4), on peut encore découvrir
des cas oubliés **pendant la programmation**. Quand ça arrive, on s'arrête, on analyse, on décide,
et on met à jour la conception.

### Fichier `paquet.py`

**Bloc 1 : imports et `__init__` (création des 52 cartes).**
`import random` charge l'outil de hasard (pour mélanger) ; `from carte import Carte` va chercher
la classe `Carte` dans `carte.py`, car le paquet **crée** des cartes (le joueur, lui, n'en crée jamais,
donc il n'avait pas besoin de cet import). Deux boucles imbriquées : pour chaque couleur, pour chaque valeur
→ 4 × 13 = 52 cartes sans doublon (piège n°6).
**Petit piège Python rencontré :** `range(1, 14)` donne les nombres de 1 à **13**, car le dernier nombre
n'est pas inclus. Avec `range(1, 13)`, il manquerait les Rois.

**Bloc 2 : `melanger` et `distribuer`.**
`melanger` utilise `random.shuffle(self.cartes)`, qui mélange la liste **directement** et ne renvoie rien
(piège : écrire `self.cartes = random.shuffle(...)` viderait le paquet, car `shuffle` renvoie `None`).
`distribuer` retire les cartes du paquet avec `pop()` et les donne une à une, à tour de rôle,
grâce à la méthode `recevoir_carte` du joueur, jusqu'à ce que le paquet soit vide → 26 cartes chacun.
**Interaction entre objets :** le paquet ne touche pas directement à la liste du joueur,
il lui **demande** de recevoir la carte. Chaque classe gère ses propres données.

### Fichier `jeu.py`

La classe `Jeu` étant la plus grosse, on l'a découpée en 5 blocs :
création et préparation → tour simple → bataille → manque de cartes → fin de partie et boucle principale.

**Bloc 1 : imports, `__init__` et `preparer`.**
Le jeu reçoit les deux **noms** et crée lui-même les deux joueurs, une table vide et un compteur de tours.
`preparer` crée le paquet, le mélange, puis le distribue (choix n°7). Le paquet est une simple variable
(sans `self.`) : une fois distribué, il est vide et ne sert plus.
**Mise à jour de la conception :** on a ajouté l'attribut `match_nul` (au départ `False`), qui n'était pas prévu
à l'étape 4. Il vient du choix n°10, découvert pendant la programmation.

**Bloc 2 : `jouer_tour` (tour simple, sans égalité).**
Le compteur de tours augmente et s'affiche. Chaque joueur joue sa carte du dessus, qui va sur la table
(joueur 1 puis joueur 2 : ordre fixe, choix n°4). On compare avec `est_plus_forte_que`, on range le gagnant
dans une variable `gagnant` (pour ne pas écrire deux fois le même code), il ramasse la table,
puis on **vide la table** (`self.table = []`). Sans cette dernière ligne, les cartes seraient
ramassées une deuxième fois au tour suivant → cartes en double, plus de 52 cartes (piège n°2).
**Défaut volontaire et temporaire :** en cas d'égalité, c'est le joueur 2 qui gagne (on tombe dans le `else`).
On a choisi d'écrire d'abord le tour simple, puis d'ajouter la bataille au bloc suivant, pour avancer par petites étapes.

**Bloc 3 : la bataille (boucle `while` dans `jouer_tour`).**
Insérée juste avant le `if` qui désigne le gagnant. Condition : « tant que la carte 1 n'est pas plus forte
**et** que la carte 2 n'est pas plus forte », autrement dit tant qu'il y a égalité.
On utilise un `while` et pas un `if`, pour pouvoir enchaîner **plusieurs batailles d'affilée** (piège n°4).
Chaque joueur pose une carte cachée puis une carte visible ; les 4 cartes vont sur la table, qui s'accumule.
`carte1` et `carte2` sont remplacées par les nouvelles cartes visibles : à la sortie de la boucle,
le `if` du bloc 2 compare donc automatiquement les dernières cartes posées, sans rien changer à son code.
**Manque volontaire :** ce bloc ne vérifie pas encore que les joueurs ont assez de cartes.
Si un tas est vide, `pop()` provoque l'erreur `IndexError: pop from empty list` et le programme plante.
On l'a laissé pour le bloc 4, pour bien montrer à quoi sert cette vérification.

**Choix n°11 : est-ce qu'une bataille compte comme un nouveau tour ?**

Question qu'on s'est posée en codant la bataille.

- **Option A :** la bataille **fait partie du même tour**.
- **Option B :** chaque bataille compte comme un tour à part.

**Décision : option A, une bataille fait partie du même tour.**

**Pourquoi :**
- **un tour se termine quand quelqu'un ramasse les cartes** ; la bataille ne fait que départager
  une égalité, personne n'a encore gagné tant qu'elle n'est pas finie ;
- le sujet dit « jouer un tour et **déterminer son gagnant** » : chaque tour doit avoir **un** gagnant.
  Avec l'option B, le tour de l'égalité n'aurait pas de gagnant ;
- c'est plus simple à coder : un appel à `jouer_tour()` = un tour complet, du début jusqu'au ramassage.
  Le compteur `numero_tour` n'augmente qu'une fois, en haut de la méthode, et la boucle de bataille
  se trouve à l'intérieur de cette même méthode.

**Bloc 4 : `manque_de_cartes` (choix n°2, 9 et 10 en code).**
Nouvelle méthode qui répond à la question « est-ce qu'il manque des cartes à quelqu'un pour la bataille ? » :
- les deux ont au moins 2 cartes → `False`, la bataille peut avoir lieu ;
- ils ont autant de cartes (donc moins de 2 chacun) → match nul, `match_nul` passe à `True` → `True` ;
- sinon, **celui qui a le moins de cartes perd** : il pose toutes ses dernières cartes sur la table,
  l'adversaire ramasse tout, la table est vidée → `True`.

**Remarque :** une seule règle (« celui qui a le moins de cartes perd ») couvre à la fois le choix n°2
(un seul joueur à court) et le choix n°10 (les deux à court, mais pas autant).

Elle est appelée **au début de la boucle de bataille**, avant de poser des cartes :
`if self.manque_de_cartes(): return`. Le `return` fait sortir tout de suite de `jouer_tour`,
car le ramassage a déjà été fait : sans lui, le code continuerait vers le `if gagnant` et ferait n'importe quoi.
→ **Le plantage `IndexError: pop from empty list` du bloc 3 est corrigé.**

**Bloc 5 : `partie_terminee`, `afficher_gagnant` et `lancer`.**
- `partie_terminee` : la partie est finie s'il y a match nul **ou** si un joueur a 0 carte ;
- `afficher_gagnant` : une seule règle, **le plus de cartes gagne** (autant → match nul),
  qui marche pour toutes les fins de partie (0 carte, arrêt avec `q`, match nul du choix n°10) ;
- `lancer` : prépare la partie, puis boucle `while` tant que la partie n'est pas finie.
  Après chaque tour : affichage du nombre de cartes, puis `input()` « Entrée pour continuer, q pour arrêter ».
  `break` fait sortir de la boucle si on tape `q`. On revérifie `partie_terminee()` avant de poser la question,
  pour ne pas demander « continuer ? » alors que la partie vient de se terminer.

### Fichier `main.py`

Le point de départ du programme (pas de classe) : il demande les noms des deux joueurs avec `input()`
(choix n°8), crée un `Jeu` avec ces noms et appelle `lancer()`.
Les noms sont demandés ici, et pas dans `Joueur` ou `Jeu`, pour que les tests puissent créer
un jeu sans rien taper au clavier.

**Premier lancement : le jeu fonctionne.**

#### Une remarque faite en jouant pour la première fois

En lançant une partie et en tapant `q` tout de suite, le programme annonce **qu'un des joueurs a gagné**.

**Explication :**
1. le tour 1 se joue automatiquement, car la question « Entrée ou q ? » n'arrive qu'**après** un tour ;
2. le gagnant de ce premier tour a 27 cartes, l'autre 25 ;
3. en tapant `q`, on applique le choix n°3 : **celui qui a le plus de cartes gagne** → 27 contre 25, il « gagne ».

Le code fait exactement ce qu'on lui a demandé : c'est **la règle** qui donne un résultat étrange
(gagner une partie sur un seul tour).

**Choix n°12 : que faire quand on arrête la partie très tôt ?**

- **Option A :** garder la règle telle quelle (le plus de cartes gagne, même après un seul tour).
- **Option B :** si on arrête la partie, il n'y a pas de gagnant (« partie abandonnée »).
- **Option C :** imposer un nombre minimum de tours avant de pouvoir désigner un gagnant.

**Décision : option A, on garde la règle.**

**Pourquoi :**
- la règle reste **simple et cohérente** : il n'y a qu'une seule façon de désigner le gagnant,
  « le plus de cartes gagne », qui marche pour **toutes** les fins de partie ;
- l'option C nous ramène au problème d'un nombre **arbitraire** (pourquoi 20 tours et pas 50 ?),
  qu'on avait justement voulu éviter au choix n°3 ;
- arrêter la partie est **un choix des joueurs** : s'ils arrêtent tôt, ils acceptent que le joueur
  qui mène à ce moment-là soit déclaré gagnant.

> **À dire à l'oral :** « En testant le jeu, j'ai remarqué que si on arrête la partie dès le premier tour,
> un joueur est quand même déclaré gagnant, parce qu'il a 27 cartes contre 25. Ce n'est pas un bug :
> le programme applique notre règle "le plus de cartes gagne". On a réfléchi à d'autres solutions
> (pas de gagnant en cas d'abandon, ou un nombre minimum de tours), mais on a gardé cette règle
> pour qu'elle reste simple et la même pour toutes les fins de partie. C'est une **limite connue**
> de notre programme, et une amélioration possible serait de déclarer la partie "abandonnée" sans gagnant. »

## Organisation : ajout de Trello et Git (16/12/2026)

**Ce qu'on a fait :** une fois la programmation terminée, et avant de commencer les tests,
on a mis en place deux outils de suivi :
- un **dépôt Git**, publié sur **GitHub** : chaque étape du projet y est enregistrée par un *commit* (une sauvegarde
  avec un message qui explique ce qui a été fait) ;
- un **tableau Trello** : les tâches sont rangées en listes « À faire », « En cours », « Fait »,
  et une liste « Blocages et solutions » reprend les problèmes rencontrés et la façon dont on les a réglés.

**Pourquoi maintenant :** jusqu'ici, tout le suivi se trouvait dans ce journal. Mais le journal raconte
le projet **après coup** ; Git et Trello montrent l'avancement **au fur et à mesure**, ce qui permet de voir
l'organisation du travail d'un coup d'œil.

**À savoir (honnêteté) :** comme les outils ont été ajoutés après la programmation, le travail des étapes 1 à 5
a été enregistré dans Git le 16/12, en plusieurs commits dans l'ordre où il a été fait (journal, puis
`carte.py`, `joueur.py`, `paquet.py`, `jeu.py`, `main.py`). Les dates de ces commits sont donc celles du 16/12,
pas celles où le code a vraiment été écrit. À partir des tests, chaque bloc est enregistré au moment où il est fait.

**Le tableau Trello** a été créé à la fin du projet : https://trello.com/b/MjDXA8bh/projet-bataille-python-poo
Il contient 5 listes (« Fait », « En cours », « À faire », « Blocages et solutions », « Anomalies trouvées par les tests »)
et 37 cartes. Chaque carte d'étape renvoie vers son commit sur GitHub.

**Ce que ça nous a appris :** il aurait été mieux de créer le dépôt Git et le tableau Trello **dès le début**
du projet. C'est une amélioration qu'on retient pour les prochains projets.

## Étape 6 : Tests

### 6.1 Quels tests, et pourquoi 8 ?

Le sujet demande 6 tests : génération du paquet, distribution, comparaison de 2 cartes, égalité,
conservation du nombre total de cartes, détection de fin de partie.

On en a ajouté **2 de plus**, pour vérifier les règles qu'on a **choisies nous-mêmes** :
- **test 7 :** un joueur n'a pas assez de cartes pour faire la bataille → il perd (choix n°2 et 9) ;
- **test 8 :** les deux joueurs sont à court en même temps avec autant de cartes → match nul (choix n°10).

**Pourquoi :** ces cas sont rares dans une vraie partie, donc on ne les verrait presque jamais en jouant.
Le seul moyen d'être sûr que le programme les gère bien, c'est de les **provoquer exprès** dans un test.

### 6.2 Méthode

- Tous les tests sont dans **`tests.py`**. Chaque test est une **fonction** qui affiche le **résultat attendu**
  et le **résultat obtenu**, puis vérifie avec **`assert`** (si c'est faux, le programme s'arrête avec une erreur :
  un problème ne peut pas passer inaperçu).
- Les résultats sont recopiés dans **`resultats_tests.md`**.
- On écrit les tests **deux par deux**, et chaque bloc est enregistré dans un commit sur GitHub.
- Si un test révèle un problème : on le note dans **`CORRECTIONS.md`**, on corrige, on relance le test,
  et la correction part dans un **commit à part**, pour qu'on puisse voir l'avant / après sur GitHub.

### 6.3 Tests 1 et 2 : génération du paquet et distribution

- **Test 1 :** on crée un `Paquet` et on vérifie qu'il contient **52 cartes**. Pour vérifier qu'elles sont
  **toutes différentes**, on range le nom de chaque carte (`"Dame de cœur"`…) dans une liste, seulement
  s'il n'y est pas déjà : si on obtient 52 noms, il n'y a aucun doublon.
- **Test 2 :** on crée deux joueurs de test (`Joueur("Test1")`, sans `input()` grâce au choix n°8),
  on distribue, et on vérifie : **26 cartes chacun** et **paquet vide**.

**Résultat : les deux tests passent du premier coup.** Aucune correction nécessaire.

### 6.4 Tests 3 et 4 : comparaison de 2 cartes et égalité

- **Test 3 :** on crée des cartes à la main et on appelle `est_plus_forte_que`. On vérifie une Dame contre un 7
  dans les deux sens, et **l'As contre le Roi** : ce dernier cas vérifie le choix n°1 (l'As vaut 1, il est le plus faible).
- **Test 4, partie A :** un 7 de cœur contre un 7 de pique. Aucune des deux n'est plus forte → égalité.
  Ça vérifie que **seule la valeur compte, pas la couleur** (piège n°5).
- **Test 4, partie B : une vraie bataille.** Dans une partie normale, le paquet est mélangé : impossible de savoir
  à l'avance quand une bataille va arriver. On a donc **remplacé les tas des joueurs par 4 cartes choisies à la main**
  pour **provoquer** une bataille, puis on a joué un seul tour :

  ```
  Test1 : [2, 10, 3, 7]     Test2 : [4, 5, 9, 7]     (le dessus = la fin de la liste)
  7 contre 7     → égalité, BATAILLE
  cachées 3 et 9, puis 10 contre 5 → Test1 gagne les 6 cartes de la table
  Attendu : Test1 a 1 + 6 = 7 cartes, Test2 a 1 carte, la table est vide
  ```

  On a pu écrire ce résultat attendu **précis** grâce au choix n°4 (ordre fixe des cartes) : tout est prévisible.

**Résultat : les tests 3 et 4 passent du premier coup.** Aucune correction nécessaire.

### 6.5 Un moment de doute : à quoi servent les tests ?

Après 4 tests réussis du premier coup, je me suis demandé si les tests servaient vraiment à quelque chose :
j'avais l'impression de vérifier des choses que je savais déjà. Ce qui m'intéressait, c'était plutôt de repérer
des **anomalies**, comme celles trouvées pendant la programmation.

On a donc **changé d'état d'esprit** pour la suite : au lieu d'écrire un test pour « confirmer que ça marche »,
on écrit un test pour **essayer de casser le code**. (Ce qu'on en a retenu est noté dans le bilan, étape 7.)

### 6.6 Test 5 : conservation du nombre total de cartes

**Idée :** au lieu de vérifier le total sur un seul tour, on fait jouer **une partie entière automatiquement**
et on recompte après **chaque tour** : cartes du joueur 1 + cartes du joueur 2 + cartes sur la table = 52.
Si une carte se perd ou se duplique une seule fois, on le voit.

**Une limite de 1000 tours dans le test :** au choix n°3, on avait refusé un nombre maximum de tours dans le jeu,
parce que ce sont les joueurs qui décident d'arrêter avec `q`. Mais dans un test, **personne ne peut taper `q`** :
sans limite, le test pourrait ne jamais s'arrêter. La limite existe donc **seulement dans le test**, pas dans le jeu.

**Résultat :** 1000 tours joués, **0 erreur** : le total reste toujours à 52. Le test passe.

**Mais le test a révélé deux anomalies** qu'on n'avait jamais vues en jouant :
1. **la plupart des parties ne se terminent jamais** : en relançant le test 10 fois, 8 parties ont atteint
   la limite de 1000 tours ;
2. **le test affiche plus de 5 000 lignes**, parce que la classe `Jeu` affiche chaque tour.

Les deux sont détaillées dans `CORRECTIONS.md` (anomalies n°1 et 2).

### 6.7 Les deux corrections

Comme prévu dans notre méthode, on a **noté les anomalies avant de corriger**, puis chaque correction
a été enregistrée dans **son propre commit**, pour qu'on puisse comparer l'avant et l'après sur GitHub.

1. **Parties sans fin → on mélange les cartes ramassées** (`joueur.py`, méthode `ramasser`).
   On revient donc sur le choix n°4. Après correction, le test 5 relancé 10 fois : **les 10 parties se terminent**,
   entre 126 et 654 tours.
2. **5 099 lignes affichées → attribut `afficher` dans `Jeu`** (`True` pour jouer, `False` dans le test 5).
   Après correction : **30 lignes** pour l'ensemble des tests.

Après les deux corrections, **les tests 1 à 5 passent toujours**. C'est l'intérêt d'avoir des tests :
on a modifié deux fichiers, et on a pu vérifier en une seconde qu'on n'avait rien cassé.

**Mise à jour de la conception :** la classe `Jeu` a un attribut de plus, `afficher`, et la méthode `ramasser`
de `Joueur` mélange maintenant les cartes.

### 6.8 Test 6 : détection de fin de partie

On teste la méthode `partie_terminee()` dans trois situations, en reprenant le tableau
« Tous les cas de fin de partie » de l'étape 4 :
- **A : début de partie** (26 cartes chacun) → la partie ne doit **pas** être finie ;
- **B : un joueur pose sa dernière carte et elle est plus petite** (3 contre 9) → il a 0 carte, la partie **est** finie.
  C'est le cas « le plus simple » qu'on avait fait attention à ne pas oublier pendant la conception ;
- **C : un joueur pose sa dernière carte et elle est plus forte** (Roi contre 9) → il ramasse 2 cartes,
  la partie **continue**. Ce cas est là pour **essayer de piéger le code** : le joueur a joué sa dernière carte,
  mais il ne doit pas perdre pour autant.

**Attention au mélange :** depuis la correction n°1, les cartes ramassées sont mélangées, donc leur ordre
n'est plus prévisible. Le test **compte** les cartes, il ne regarde pas leur ordre.

**Résultat : le test 6 passe du premier coup.** Aucune correction nécessaire.

### 6.9 Tests 7 et 8 : nos propres règles (manque de cartes)

Ces deux tests vérifient la méthode `manque_de_cartes()` (choix n°2, 9 et 10). Ces situations sont **très rares**
dans une vraie partie : avant ces tests, on n'avait **jamais vu ce code tourner**. On les provoque exprès
avec des cartes choisies à la main, toujours avec une **égalité** (7 contre 7) pour déclencher une bataille.

**Test 7 : un seul joueur n'a pas assez de cartes**
- **A :** Test1 n'a plus **aucune** carte après l'égalité → il perd, Test2 ramasse la table.
- **B :** Test1 n'a plus qu'**une** carte → il ne peut pas en poser 2, il perd, et sa dernière carte part aussi chez Test2
  (choix n°9 : l'adversaire ramasse tout, aucune carte ne disparaît).

**Test 8 : les deux joueurs sont à court en même temps** (le cas découvert pendant la programmation, choix n°10)
- **A :** il reste **1 carte à chacun** → match nul ;
- **B :** il reste **0 carte à chacun** → match nul ;
- **C :** les deux sont à court mais **pas autant** (0 contre 1) → celui qui en a le moins perd.

**Résultat : les tests 7 et 8 passent du premier coup.** La règle « celui qui a le moins de cartes perd »
couvre bien tous les cas.

**Deux remarques en lisant le résultat du test 8 A :**
1. en cas de match nul, **les cartes de la dernière égalité restent sur la table** (Test1 : 1, Test2 : 1, table : 2).
   Aucune carte n'est perdue (le total fait bien 4), mais l'écran de fin n'en parle pas ;
2. l'écran de fin affiche **« 1 cartes »**, avec un « s » en trop.

**Décision : on corrige les deux** (anomalies n°3 et n°4 dans `CORRECTIONS.md`, un commit chacune) :
- l'écran de fin affiche maintenant « Cartes restées sur la table : … » quand il y en a ;
- une petite méthode `texte_cartes(nombre)` écrit « 1 carte » ou « 5 cartes ».

Après les corrections, **les 8 tests passent toujours**.

### 6.10 Bilan des tests

- **8 tests** (dont 2 pour nos propres règles), **tous réussis** à la fin.
- **4 anomalies** trouvées grâce aux tests, alors qu'on ne les avait **jamais vues en jouant** :
  parties sans fin, test illisible (5 099 lignes), cartes restées sur la table non affichées, « 1 cartes ».
- Chaque anomalie a été **notée avant d'être corrigée**, puis corrigée dans **son propre commit**
  (avant / après visible sur GitHub, détails dans `CORRECTIONS.md`).
- Après chaque correction, on a **relancé tous les tests** pour vérifier qu'on n'avait rien cassé.

## Rédaction du document de conception (16/12/2026)

Le sujet demande un **document de conception** (`conception.md`). On l'a écrit **après les tests**, à partir
des étapes 2 à 4 de ce journal, pour qu'il décrive **la version finale** du programme, avec les changements
faits pendant la programmation et les tests.

**Différence entre les deux documents :**
- `conception.md` décrit **ce qu'est** le programme : règles, classes, attributs, méthodes, schéma ;
- `PROCESSUS.md` (ce journal) raconte **comment on y est arrivé** : options envisagées, choix, erreurs, corrections.

La dernière partie de `conception.md` résume ce qui a changé par rapport à la conception de départ,
et pourquoi.

## Étape 7 : Bilan

### 7.1 Ce qui a été le plus difficile : prendre du recul sur son propre code

Le code en lui-même était **facile à comprendre**. Le plus difficile, c'était de **trouver les bons bugs et les bons pièges**.
Une fois qu'un code est fini, on n'arrive pas à avoir de recul dessus : à nos yeux, il est bon et il fonctionne,
puisqu'on l'a écrit pour ça. On ne voit pas naturellement **où il peut « foirer »**.

C'est pour ça que les étapes de réflexion (les pièges, les cas de figure) et les tests « qui essaient de casser le code »
ont été si utiles : ils obligent à regarder le code **comme quelqu'un qui cherche la faille**, et pas comme
quelqu'un qui veut qu'il marche. La preuve : 4 anomalies ont été trouvées par les tests alors que le jeu
« marchait » quand je jouais.

### 7.2 Ce que j'ai compris

Une grande partie du code a été écrite par l'IA, mais **j'ai tout compris**. On a utilisé un langage que je connais bien
et on n'a pas codé de façon trop compliquée (c'était une règle fixée dès le départ : rester au niveau débutant).
Je peux donc expliquer **plus ou moins tout le programme** : le rôle de chaque classe, ce que fait chaque méthode,
et surtout **pourquoi** elle est écrite comme ça, puisque chaque choix est noté dans ce journal.

### 7.3 Les moments marquants

Pas de moment vraiment marquant, à part peut-être **les fois où j'ai moi-même imaginé des cas de figure**
où l'application pouvait ne pas fonctionner. Par exemple :
- « et s'il n'y avait que des batailles à la suite ? » → ça a révélé que les deux joueurs pouvaient tomber
  à court en même temps (choix n°10) ;
- il faut toujours mélanger avant de distribuer (choix n°7) ;
- en jouant, un joueur gagnait si on tapait `q` dès le premier tour (choix n°12).

Ce sont les moments où j'ai eu l'impression de **vraiment réfléchir comme un programmeur**.

### 7.4 Réfléchir avant d'agir : le point le plus important du projet

Pour moi, travailler **bloc par bloc**, et surtout **réfléchir avant de coder**, a été **indispensable**.
C'est **mille fois plus facile, plus rapide et plus efficace** de se lancer dans la conception et le code
quand on a déjà pensé à un maximum de choses, plutôt que de se jeter directement dans le code.

**Ce que ça a changé concrètement dans ce projet :**
- **Avant d'écrire une seule ligne**, on avait lu le sujet (étape 1), fixé les règles de **tous les cas de figure**
  (étape 2 : choix n°1 à 4), repéré **6 pièges techniques** (étape 3) et décidé des classes et de leurs méthodes (étape 4).
  Quand on a commencé à coder, on savait déjà **quoi** écrire et **pourquoi** : il ne restait plus qu'à l'écrire.
- **Les problèmes prévus n'ont pas fait perdre de temps.** Par exemple, on savait dès l'étape 2 qu'un joueur pouvait
  manquer de cartes pendant une bataille (choix n°2). Quand le plantage `IndexError` est arrivé au bloc 3 de `jeu.py`,
  ce n'était pas une surprise : la solution était déjà décidée, il suffisait de l'écrire au bloc 4.
- **Réfléchir avant donne un code plus simple.** Le choix n°9 (« l'adversaire ramasse tout » au lieu d'un attribut
  `perdant` spécial) a évité un cas particulier à gérer à plusieurs endroits. Ce genre d'idée vient quand on réfléchit
  au calme, pas quand on corrige un bug dans l'urgence.
- **Sans réflexion, chaque cas oublié coûte cher** : il faut revenir en arrière et modifier plusieurs morceaux
  déjà écrits, au risque de casser autre chose. C'est comme construire une maison sans plan : on peut y arriver,
  mais on passe son temps à démolir des murs.

**Le travail bloc par bloc** va avec : chaque bloc est **petit**, on le comprend, on le vérifie, et seulement ensuite
on passe au suivant. Quand quelque chose ne marche pas, on sait tout de suite où chercher : dans le dernier bloc.

**Ce que j'en retiens aussi :** même avec beaucoup de réflexion avant, on n'anticipe **pas tout**
(le choix n°10 a été découvert pendant la programmation, et 4 anomalies pendant les tests). La réflexion
ne remplace pas les tests, mais elle fait que **les surprises sont rares et faciles à gérer** : on sait déjà
comment le programme est organisé, donc on sait où et comment corriger.

### 7.5 Comment j'ai utilisé l'IA : « l'IA a été mon stylo »

J'ai utilisé l'IA pour **écrire le code** (conception, programmation et tests), mais d'une façon bien précise :
- je lui ai demandé **explicitement** de me donner le code **bloc par bloc**, parfois **ligne par ligne** ;
- pour chaque bloc, je lui ai expliqué **ce que je voulais** : ce que devait faire telle fonction,
  telle partie du code, et même parfois tout un fichier ;
- les **décisions** (les 12 choix de règles, l'organisation des classes, quoi corriger après les tests) ont été
  prises par moi : l'IA proposait des options, je choisissais.

**L'intérêt de travailler comme ça :** même si c'est l'IA qui met en place le code (c'est elle qui place les `if`,
les boucles…), c'est **moi qui lui ai dit ce que ce bloc devait faire**. Donc je sais **pourquoi** chaque partie existe
et **ce qu'elle est censée faire**. En gros, **l'IA a été mon stylo** : elle écrit mieux que moi,
mais **c'est moi qui ai dicté**.

**Et le bloc par bloc, c'est ce qui fait la différence.** Si j'avais demandé tout le programme d'un coup,
j'aurais su **ce que** le programme fait (puisque c'est moi qui l'ai demandé), mais pas **comment** il le fait.
En recevant le code bloc par bloc, avec une explication à chaque fois, j'ai compris **ce que fait chaque fonction
et chaque ligne**, et pas seulement le résultat final. C'est toute la différence entre **avoir un code qui marche**
et **comprendre son code** : avec l'IA, on finit toujours par avoir un code qui marche ; le vrai travail,
c'est de le comprendre et de savoir l'expliquer.

*(Pour être transparent : à la fin des tests, j'ai demandé à l'IA de coller elle-même le code dans les fichiers
et de lancer les tests, pour aller plus vite. Chaque test et chaque correction m'ont quand même été expliqués,
et c'est moi qui ai décidé de chaque correction.)*

### 7.6 Ce que j'ai compris sur les tests

Au début, je trouvais les tests inutiles, parce qu'ils passaient tous du premier coup : j'avais l'impression
de vérifier des choses que je savais déjà. Puis j'ai compris que :
- un test qui passe, c'est une **preuve** que le code marche, et pas seulement une impression ;
- les tests servent aussi **plus tard** : si on modifie le code, il suffit de les relancer pour savoir
  tout de suite si on a cassé quelque chose ;
- les tests les plus utiles sont ceux qui **essaient de casser le code**, en provoquant des situations
  qu'on ne rencontre presque jamais en jouant. C'est justement le test 5, écrit dans cet esprit, qui a révélé
  **deux anomalies** que je n'avais pas vues en jouant à la main (voir `CORRECTIONS.md`).

### 7.7 Ce que j'améliorerais

**Côté jeu : lui donner de la « dopamine ».**
Le programme fait ce que le sujet demande, mais en l'état, le jeu **manque de dopamine** : on appuie sur Entrée,
une carte bat l'autre, et on recommence. Rien ne donne envie de continuer à jouer. Si je refaisais le projet, j'ajouterais :
- **une interface de statistiques** : nombre de tours, nombre de batailles, plus longue série de victoires,
  qui a mené le plus longtemps… Voir ses chiffres évoluer, c'est déjà une petite dose de dopamine ;
- **des fonctionnalités de jeu plus poussées et plus originales**, pour que la partie ne dépende pas que du hasard
  et qu'il se passe des choses surprenantes (des cartes spéciales, des événements, des récompenses…).

**Côté organisation :** créer le dépôt **Git** et le tableau **Trello dès le début** du projet, et pas seulement
après la programmation, pour que l'avancement soit visible du premier au dernier jour.

**Limite connue qu'on pourrait corriger :** si on arrête la partie dès le premier tour, un joueur est déclaré gagnant
avec 27 cartes contre 25 (choix n°12). On pourrait déclarer la partie « abandonnée » sans gagnant.
