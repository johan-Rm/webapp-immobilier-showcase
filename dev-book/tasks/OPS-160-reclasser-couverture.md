# OPS-160 — Reclasser la couverture parmi les tests internes

- Demande : [DEM-047](../demand/DEM-047-consolidation-taches-runtime-vscode.md)
- Type : consolidation
- Session de création : `01a27886-3544-71a3-8ccd-b7bb50183cae`
- Couche : devops
- Branche : `demands/DEM-047-consolidation-taches-runtime-vscode`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-047-consolidation-taches-runtime-vscode`
- État : validée par l’humain le 16 décembre 2026.
- Chemins autorisés : `TEST.md`, `dev-book/demand/DEM-047-consolidation-taches-runtime-vscode.md`, `dev-book/tasks/OPS-160-reclasser-couverture.md`
- Dépendances : aucune.

## Résultat et critères

Déplacer la commande de couverture inchangée dans le bloc 4 du terminal 2. Conserver le terminal 1, les autres tests internes et les quatre appels du tableau de la demande en bloc 5. Ne modifier ni Make, ni le serveur, ni les tâches VS Code.

## Réalisation et preuves

Dans le terminal 2, déplacement de la ligne suivante du bloc 5 (après Load) au bloc 4 (après mutation), avec suppression de la ligne vide qui la précédait :

```diff
+make internal-tests-with-coverage GD_TARGET=showcase-immobilier
```

- Comparaison avec la recette lue avant édition et assertions Python sur les commandes exactes : succès. Bloc 4 : 2 → 3 ; bloc 5 : 5 → 4 (Browser, Load, Lighthouse desktop et mobile). Une seule occurrence de la couverture.
- Appel direct de `check_recipe` sur la recette : aucune erreur, code 0.
- `make conventions-tests-docs` : code 2, 3/4 étapes réussies. Documentation et conventions interrompue : `git ls-files` retourne 128, métadonnées du worktree inaccessibles dans le bac à sable. Relance avec accès Git : 4/4 étapes réussies, code 0. Diff contre HEAD : seule la couverture est déplacée et une ligne vide supprimée.

## Verdict humain

Validation explicite du reclassement le 15 décembre 2026, condition de réussite documentaire satisfaite.

## Commits

Commit initial identifié par le scope OPS-160.

## Verdict final du 16 décembre 2026

Validation globale explicite de DEM-047, incluant cette carte (218de9b1) et les tests c8ad4d56. Preuves et limites dans la demande.
