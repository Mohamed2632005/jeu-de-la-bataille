# Registre des corrections

Ce fichier garde une trace de **chaque correction** faite dans le code après sa première version,
en particulier les problèmes **découverts grâce aux tests**.

**Comment on travaille :**
1. un test révèle un problème (ou une amélioration à faire) ;
2. on note ici le problème **avant** de corriger ;
3. on corrige le code, on relance le test ;
4. on enregistre la correction dans un **commit à part**, envoyé sur GitHub ;
5. on ajoute le lien du commit ici.

**Pour voir l'avant / après :** cliquer sur le lien du commit. GitHub affiche en **rouge** les lignes
supprimées (avant) et en **vert** les lignes ajoutées (après).

---

## Anomalie n°1 : la plupart des parties ne se terminent jamais

- **Date :** 16/12/2026
- **Découvert par :** test n°5 (une partie entière jouée automatiquement, limite de 1000 tours)
- **Le problème :** sur 10 lancements du test, **8 parties ont atteint la limite de 1000 tours** sans qu'aucun joueur
  n'arrive à 0 carte. Les 2 autres se sont terminées en 784 et 757 tours.
- **Résultat attendu :** une partie de bataille se termine en général en quelques centaines de tours.
- **Résultat obtenu (avant correction) :** 1000, 1000, 784, 1000, 1000, 1000, 1000, 1000, 1000, 757 tours.
- **Pourquoi ça arrivait (hypothèse) :** le choix n°4 (cartes ramassées toujours dans le même ordre). Le journal le disait
  déjà : avec un ordre fixe, les parties qui tournent en boucle sont beaucoup plus fréquentes. On ne pensait pas
  que ça toucherait **la plupart** des parties.
- **Pourquoi on ne l'avait pas vu en jouant :** en jouant à la main, on tape `q` bien avant 1000 tours.
- **Ce qu'on a changé :** on revient sur le choix n°4 et on prend l'**option B** : dans `joueur.py`, la méthode
  `ramasser` **mélange les cartes gagnées** (`random.shuffle`) avant de les mettre sous le tas.
  Une ligne ajoutée, plus `import random` en haut du fichier.
- **Après correction :** test 5 relancé 10 fois → **les 10 parties se terminent** : 440, 240, 606, 216, 270, 654,
  128, 278, 126, 224 tours. Les tests 1 à 4 passent toujours (ils comptent les cartes sans regarder leur ordre).
- **Ce que ça nous a appris :** on avait choisi l'ordre fixe **pour rendre les tests plus faciles**, et c'est justement
  **un test** qui a montré que ce choix cassait le jeu. Un choix fait pour une bonne raison peut avoir
  des conséquences qu'on ne voit qu'en testant.
- **Commit (avant / après) :** https://github.com/Mohamed2632005/jeu-de-la-bataille/commit/ffe0936

## Anomalie n°2 : le test 5 affiche plus de 5 000 lignes

- **Date :** 16/12/2026
- **Découvert par :** test n°5
- **Le problème :** `jouer_tour()` affiche chaque tour avec `print`. Sur une partie de 1000 tours, le test affiche
  **5 099 lignes** : le résultat du test (attendu / obtenu) est noyé tout en bas.
- **Résultat attendu :** un résultat de test court et lisible.
- **Résultat obtenu (avant correction) :** 5 099 lignes.
- **Pourquoi ça arrivait :** la classe `Jeu` fait deux choses à la fois : elle **fait tourner la partie** et elle **l'affiche**.
  Pour jouer, c'est bien ; pour tester, on ne peut pas faire tourner la partie sans tout afficher.
- **Ce qu'on a changé :** dans `jeu.py`, nouvel attribut **`afficher`** (à `True` par défaut, dans `__init__`).
  Chaque `print` de `jouer_tour` et de `manque_de_cartes` est maintenant précédé de `if self.afficher:`.
  Dans le test 5, on écrit `jeu.afficher = False` avant de lancer la partie.
- **Après correction :** les tests affichent **30 lignes** au lieu de 5 099, et les 5 tests passent toujours.
  Le test 4 garde l'affichage (on voit la bataille se dérouler). Le jeu (`main.py`) affiche toujours chaque tour normalement.
- **Ce que ça nous a appris :** une classe qui **calcule** et **affiche** en même temps est plus difficile à tester.
  Une solution plus avancée serait de séparer complètement le calcul et l'affichage ; l'attribut `afficher`
  est une version simple de cette idée.
- **Commit (avant / après) :** https://github.com/Mohamed2632005/jeu-de-la-bataille/commit/1a26c8d

## Anomalie n°3 : en cas de match nul, des cartes restent sur la table sans être affichées

- **Date :** 16/12/2026
- **Découvert par :** test n°8 (partie A : égalité avec 1 carte chacun → match nul)
- **Le problème :** quand le match nul est déclaré (choix n°10), les cartes de la dernière égalité restent
  sur la table. Aucune carte n'est perdue (le total est bon), mais l'écran de fin n'affiche que les cartes des joueurs.
- **Résultat attendu :** l'écran de fin permet de retrouver toutes les cartes.
- **Résultat obtenu (avant correction) :** « Test1 : 1 cartes / Test2 : 1 cartes / Match nul ! » alors que 2 cartes
  sont encore sur la table. Dans une vraie partie, après une longue série de batailles, il pourrait y en avoir
  **jusqu'à 50** : l'écran donnerait l'impression que des cartes ont disparu.
- **Pourquoi ça arrivait :** dans `manque_de_cartes()`, en cas de match nul, personne ne ramasse la table
  (c'est logique : il n'y a pas de gagnant), mais `afficher_gagnant()` ne regardait pas la table.
- **Ce qu'on a changé :** dans `jeu.py`, `afficher_gagnant()` affiche « Cartes restées sur la table : … »,
  **seulement s'il y en a** (`if len(self.table) > 0`). On n'a pas changé la règle du match nul.
- **Après correction :** le test 8 A affiche « Cartes restées sur la table : 2 ». Les 8 tests passent toujours.
- **Commit (avant / après) :** https://github.com/Mohamed2632005/jeu-de-la-bataille/commit/c092632

## Anomalie n°4 : « 1 cartes » au lieu de « 1 carte »

- **Date :** 16/12/2026
- **Découvert par :** test n°8 (partie A, écran de fin de partie)
- **Le problème :** l'écran de fin écrivait toujours « cartes » au pluriel, même pour 0 ou 1 carte.
- **Résultat attendu :** « 1 carte », « 0 carte », « 25 cartes ».
- **Résultat obtenu (avant correction) :** « Test1 : 1 cartes ».
- **Pourquoi ça arrivait :** le mot « cartes » était écrit en dur dans les `print`. On ne l'avait jamais remarqué,
  parce qu'en jouant, on arrête la partie avec beaucoup de cartes de chaque côté.
- **Ce qu'on a changé :** dans `jeu.py`, une petite méthode `texte_cartes(nombre)` renvoie « 1 carte » ou « 5 cartes »
  (singulier pour 0 et 1, comme en français). Elle est utilisée dans `afficher_gagnant()` et dans `lancer()`
  (le compteur affiché après chaque tour). Une méthode plutôt que des `if` partout : la règle est écrite **une seule fois**.
- **Après correction :** le test 8 A affiche « Test1 : 1 carte ». Une vraie partie affiche toujours « 25 cartes ».
  Les 8 tests passent toujours.
- **Commit (avant / après) :** https://github.com/Mohamed2632005/jeu-de-la-bataille/commit/8a742fe

<!--
Modèle à recopier pour chaque correction :

## Correction n°X : (titre court)

- **Date :**
- **Découvert par :** test n°... (ou : en jouant une partie)
- **Le problème :** ce qui ne marchait pas
- **Résultat attendu :**
- **Résultat obtenu (avant correction) :**
- **Pourquoi ça arrivait :** la cause dans le code
- **Ce qu'on a changé :** fichier, méthode, et l'idée de la correction
- **Après correction :** le test relancé donne ...
- **Commit (avant / après) :** lien
-->
