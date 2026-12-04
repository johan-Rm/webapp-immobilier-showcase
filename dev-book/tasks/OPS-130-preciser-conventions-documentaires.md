# OPS-130 — Préciser les conventions documentaires

- Demande : [DEM-034](../demand/DEM-034-structure-dev-book.md)
- Session de création : `46f3f656-c9b8-439b-ae4a-78eecae829a7` (Agent Host)
- Couche : devops
- Branche : demands/DEM-034-structure-dev-book
- Worktree : /home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-034-structure-dev-book
- État : réalisée et validée par l’humain
- Dépendances : aucune

## Chemins autorisés

- `docs/10.conventions-techniques/docs/README.md`
- `docs/10.conventions-techniques/dev-book/README.md`

## Résultat et critères

- Appliquer les deux textes validés : aucune journalisation dans le README documentaire ; quatre sous-dossiers, seul lien README autorisé et un runbook par livraison dans le README du dev-book.
- Conserver les liens symboliques, les deux H2 prescrits dans chaque fichier et l’interdiction des tests sur les fichiers du dev-book. Ne modifier ni l’arborescence ni les contrôles.
- Prouver par diff et relecture la conformité du texte ; utiliser le contrôle documentaire existant pour la forme et les liens, sans lui attribuer de verdict sur la durabilité.

## Réalisation et preuves

- Les deux textes validés au cadrage sont appliqués aux cibles des liens symboliques, sans modification de ces liens ni des contrôles.
- Relecture : deux H2 prescrits dans chaque README ; absence de journalisation explicitée ; structure stricte et périmètre des runbooks documentés.
- `make conventions-tests-docs` : 3 étapes réussies sur 3 (registre, documentation et conventions, noms runtime), code 0.
- `git diff --check` : aucun écart signalé dans le diff suivi. Les documents non suivis ont été relus séparément.
- Le contrôle ne valide ni le sens des textes ni le rangement du dev-book ; le rangement relève d’OPS-131.

## Verdict humain

Verdict humain explicite « validé » sur le diff présenté des deux README (objets Git `571ea721` et `e9df00c3`). Ne couvre pas OPS-131.

Le [verdict final de DEM-034](../demand/DEM-034-structure-dev-book.md#verdict-final) couvre également cette carte.

## Commits

- Implémentation : `0574ee5360bdc8e80823caa435ed5d58663cf9fd`.
