# OPS-117 — Retirer la préparation des anciens environnements de couche

- Demande : DEM-032
- Type : consolidation
- Couche : devops
- Session de création : `01a22d27-4c97-7b00-8804-fcf4c6af1b40`
- Branche : `demands/DEM-032-legacy-conventions`
- Worktree : `.`
- État : implémentée, vérification humaine en attente.
- Chemins autorisés : codebase-integrity/domaines/construction-livraison/scripts/environment.py ; codebase-integrity/domaines/construction-livraison/tests/test_environment.py ; infra/scripts/demand_environment.py ; infra/scripts/fixture_container.py ; infra/scripts/lanes.py ; infra/tests/test_demand_environment.py ; infra/make/Makefile.ai-development-engineering ; docs/1.getting-started/worktrees.md ; TEST.md si nécessaire.
- Dépendances : OPS-116, commit `52256951be0003f25198bba80e9a7df8d33a0dee` ; validation humaine reportée à la fin sur instruction explicite.

## Résultat et critères

Retirer uniquement la préparation et validation des environnements de couche après inventaire. Préserver la vérification des destinations, les environnements de demande, leurs ports, leurs secrets et les protections contre les liens symboliques ; actualiser les tests pertinents. Ne démarrer aucun service et ne supprimer aucune donnée.

Exécuter les contrôles rapides adaptés dans le worktree et vérifier `TEST.md` si un test change. Les tests lourds et les services sont à lancer par l’humain. Consigner les preuves et limites avant présentation du changement.

## Réalisation et preuves

Les commandes de préparation des environnements de couche sont retirées. La protection des chemins demeure dans `inside` ; la protection du conteneur de fixtures est déplacée dans un module commun pour que les demandes puissent encore démarrer leurs tests. La mise à jour des références restantes des lanes relève d’OPS-118.

Tests ciblés : `test_environment.py`, 2 réussites ; `test_demand_environment.py`, 11 réussites hors sandbox. Le premier lancement de ce dernier dans la sandbox a échoué sur la création d’un socket et, avant extraction de la fonction partagée, sur son import ; le lancement après correction réussit. `git diff --check` ne signale aucun écart sur les fichiers suivis ; le fichier nouveau non suivi n’est pas couvert. `TEST.md` conserve la commande publique des vérificateurs.

## Verdict humain

Aucun verdict humain.

## Commits

Aucun commit de tâche.
