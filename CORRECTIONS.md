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
- **Ce qu'on a changé :** *(décision en cours)*
- **Après correction :** *(à venir)*
- **Commit (avant / après) :** *(à venir)*

## Anomalie n°2 : le test 5 affiche plus de 5 000 lignes

- **Date :** 16/12/2026
- **Découvert par :** test n°5
- **Le problème :** `jouer_tour()` affiche chaque tour avec `print`. Sur une partie de 1000 tours, le test affiche
  **5 099 lignes** : le résultat du test (attendu / obtenu) est noyé tout en bas.
- **Résultat attendu :** un résultat de test court et lisible.
- **Résultat obtenu (avant correction) :** 5 099 lignes.
- **Pourquoi ça arrivait :** la classe `Jeu` fait deux choses à la fois : elle **fait tourner la partie** et elle **l'affiche**.
  Pour jouer, c'est bien ; pour tester, on ne peut pas faire tourner la partie sans tout afficher.
- **Ce qu'on a changé :** *(décision en cours)*
- **Après correction :** *(à venir)*
- **Commit (avant / après) :** *(à venir)*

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
