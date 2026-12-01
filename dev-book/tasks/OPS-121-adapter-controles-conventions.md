# OPS-121 — Adapter les contrôles avant la migration des conventions

- Demande : DEM-032
- Type : consolidation
- Couche : devops
- Session de création : `01a22d27-4c97-7b00-8804-fcf4c6af1b40`
- Branche : `demands/DEM-032-legacy-conventions`
- Worktree : `.`
- État : proposée, vérification humaine en attente.
- Chemins autorisés : codebase-integrity/domaines/construction-livraison/scripts/check_contributions.py ; codebase-integrity/domaines/construction-livraison/tests/test_contributions.py ; docs/controles/controle-contributions.md ; TEST.md si nécessaire.
- Dépendances : Aucune.

## Résultat et critères

Avant la migration, adapter le contrôle de contribution et tester la reconnaissance des anciennes et nouvelles sources de conventions, leurs ancres et les chemins sûrs ; refuser les sources absentes et références invalides. Étudier et démontrer une solution de vérification finale compatible avec la politique de base et une seule livraison ; ne pas contourner silencieusement le contrôle. Présenter le changement à l’humain avant son commit. L’adaptation des contrôles documentaires, du registre et de leurs tests au déplacement appartient à OPS-122, avec la migration.

Exécuter les contrôles rapides adaptés dans le worktree et vérifier `TEST.md` si un test change. Les tests lourds et les services sont à lancer par l’humain. Consigner les preuves et limites avant présentation du changement.

## Réalisation et preuves

Non commencée.

## Verdict humain

Aucun verdict humain.

## Commits

Aucun commit de tâche.
