# OPS-131 — Mettre en conformité la racine du dev-book

- Demande : [DEM-034](../demand/DEM-034-structure-dev-book.md)
- Session de création : `46f3f656-c9b8-439b-ae4a-78eecae829a7` (Agent Host)
- Couche : devops
- Branche : demands/DEM-034-structure-dev-book
- Worktree : /home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-034-structure-dev-book
- État : prête
- Dépendances : aucune

## Chemins autorisés

- `dev-book/reports/` : suppression des rapports suivis.
- `dev-book/templates/carte.md`, `dev-book/templates/demande.md` et leurs destinations sous `dev-book/resources/templates/`.
- `docs/9.performance/index.md` et `docs/1.getting-started/dev-book.md` : liens actifs et description du rôle des rapports.
- `dev-book/demand/` et `dev-book/tasks/` : uniquement les liens actifs vers les fichiers concernés, sans réécriture des verdicts ni des mentions historiques.

## Résultat et critères

- Supprimer les 20 rapports suivis sans réécrire Git ; déplacer les deux modèles à l’identique, sans alias de compatibilité.
- Corriger ou retirer les liens actifs obsolètes. Quand un lien historique est nécessaire pour retrouver une preuve, viser sa révision Git plutôt que réécrire la décision.
- Vérifier manuellement la racine finale, la conservation des deux modèles, le lien README inchangé et les références actives. Consigner le diff et les limites ; ne créer ni exécuter de test du contenu ou de la présence des fichiers du dev-book.

## Réalisation et preuves

À renseigner à l’implémentation : changements, vérifications et limites.

## Verdict humain

Aucun verdict humain.

## Commits

Aucun commit de tâche.
