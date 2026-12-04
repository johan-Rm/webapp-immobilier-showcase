# OPS-131 — Mettre en conformité la racine du dev-book

- Demande : [DEM-034](../demand/DEM-034-structure-dev-book.md)
- Session de création : `46f3f656-c9b8-439b-ae4a-78eecae829a7` (Agent Host)
- Couche : devops
- Branche : demands/DEM-034-structure-dev-book
- Worktree : /home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-034-structure-dev-book
- État : réalisée et validée par l’humain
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

- Retrait des 20 rapports suivis ; déplacement à l’identique des deux modèles. Relecture de la racine : quatre dossiers et le lien README existant, aucun alias.
- Retrait du lien vers le relevé HAR dans le sommaire de performance ; mise à jour du guide. Dans les traces, seules les cibles de liens changent : elles pointent vers la révision Git de référence, sans modifier les verdicts.
- `make conventions-tests-docs` : 3/3 étapes réussies, code 0. `git diff --check` : aucun écart signalé. Comparaison des deux modèles avec leur version Git initiale : identiques.
- Les objets Git des références historiques sont disponibles localement. Accès distant et consommateurs externes non vérifiés ; aucun contrôle automatisé du dev-book ajouté.

## Verdict humain

Verdict humain explicite « oui » sur le diff OPS-131 présenté après suppression des rapports, déplacement des modèles et correction des liens. Ce verdict porte sur la tâche, pas sur la vérification finale de DEM-034.

Le [verdict final de DEM-034](../demand/DEM-034-structure-dev-book.md#verdict-final) couvre également cette carte.

## Commits

- Implémentation : `17bd772979e320f4047272b626d64e34e6b94a03`.
