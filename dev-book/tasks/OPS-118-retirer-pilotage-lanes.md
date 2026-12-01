# OPS-118 — Retirer le pilotage des anciennes lanes

- Demande : DEM-032
- Type : consolidation
- Couche : devops
- Session de création : `01a22d27-4c97-7b00-8804-fcf4c6af1b40`
- Branche : `demands/DEM-032-legacy-conventions`
- Worktree : `.`
- État : implémentée, vérification humaine en attente.
- Chemins autorisés : infra/scripts/lanes.py ; infra/tests/test_lanes.py ; infra/scripts/demand_environment.py ; infra/tests/test_demand_environment.py ; infra/scripts/check-dashboard-lane.py ; codebase-integrity/domaines/construction-livraison/scripts/check_runtime.py ; infra/make/Makefile.ai-development-engineering ; infra/make/Makefile.dev ; Makefile ; docs/1.getting-started/worktrees.md ; TEST.md si nécessaire.
- Dépendances : OPS-116 `52256951be0003f25198bba80e9a7df8d33a0dee` et OPS-117 `9eb19af0e8370a73cdba19061c5f94379c3199b3` ; vérification humaine reportée en fin de demande.

## Résultat et critères

Retirer les commandes lane obsolètes et leurs tests devenus caducs. Préserver les vues demands/tasks, les commandes de demande, les fixtures de test et la vérification du conteneur réutilisée par les demandes. Examiner les appels indirects et ajuster ou retirer les contrôles devenus sans objet. Ne démarrer aucun service.

Exécuter les contrôles rapides adaptés dans le worktree et vérifier `TEST.md` si un test change. Les tests lourds et les services sont à lancer par l’humain. Consigner les preuves et limites avant présentation du changement.

## Réalisation et preuves

Les commandes de pilotage et les deux contrôles propres aux anciennes lanes sont retirés. Les commandes de consultation et les fixtures de demande restent présentes ; les tests de protection des conteneurs sont conservés. Le registre et les guides concernés sont adaptés.

Tests ciblés : `test_lanes.py`, 3 réussites ; `test_demand_status.py`, 11 réussites hors sandbox ; registre des conventions cohérent, 15 domaines et 22 conventions. `git diff --check` ne signale aucun écart. Tests de services et suite complète non exécutés.

## Verdict humain

Aucun verdict humain.

## Commits

Aucun commit de tâche.
