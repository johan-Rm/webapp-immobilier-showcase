# OPS-117 — Retirer la préparation des anciens environnements de couche

- Demande : DEM-032
- Type : consolidation
- Couche : devops
- Session de création : `01a22d27-4c97-7b00-8804-fcf4c6af1b40`
- Branche : `demands/DEM-032-legacy-conventions`
- Worktree : `.`
- État : proposée, vérification humaine en attente.
- Chemins autorisés : codebase-integrity/domaines/construction-livraison/scripts/environment.py ; codebase-integrity/domaines/construction-livraison/tests/test_environment.py ; infra/scripts/demand_environment.py ; infra/tests/test_demand_environment.py ; infra/make/Makefile.ai-development-engineering ; docs/1.getting-started/worktrees.md ; TEST.md si nécessaire.
- Dépendances : OPS-116, commit validé.

## Résultat et critères

Retirer uniquement la préparation et validation des environnements de couche après inventaire. Préserver la vérification des destinations, les environnements de demande, leurs ports, leurs secrets et les protections contre les liens symboliques ; actualiser les tests pertinents. Ne démarrer aucun service et ne supprimer aucune donnée.

Exécuter les contrôles rapides adaptés dans le worktree et vérifier `TEST.md` si un test change. Les tests lourds et les services sont à lancer par l’humain. Consigner les preuves et limites avant présentation du changement.

## Réalisation et preuves

Non commencée.

## Verdict humain

Aucun verdict humain.

## Commits

Aucun commit de tâche.
