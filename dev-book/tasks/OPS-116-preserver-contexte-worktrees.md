# OPS-116 — Retirer la création des anciens worktrees de couche

- Demande : DEM-032
- Type : consolidation
- Couche : devops
- Session de création : `01a22d27-4c97-7b00-8804-fcf4c6af1b40`
- Branche : `demands/DEM-032-legacy-conventions`
- Worktree : `.`
- État : changement présenté, verdict humain en attente.
- Chemins autorisés : codebase-integrity/domaines/construction-livraison/scripts/worktrees.py ; codebase-integrity/domaines/construction-livraison/tests/test_worktrees.py ; codebase-integrity/domaines/construction-livraison/tests/test_environment.py ; infra/scripts/demand_worktree.py ; infra/scripts/demand_status.py ; infra/make/Makefile.ai-development-engineering ; Makefile ; docs/1.getting-started/worktrees.md ; TEST.md si nécessaire.
- Dépendances : Aucune.

## Résultat et critères

Retirer les seules fonctions et commandes de création/listage propres aux couches après inventaire. Préserver les fonctions Git et de contexte utilisées par les demandes, leur comportement et leurs tests. Préserver tous les worktrees et données. Tester les fonctions conservées et les refus de chemins dangereux dans des dépôts temporaires.

Exécuter les contrôles rapides adaptés dans le worktree et vérifier `TEST.md` si un test change. Les tests lourds et les services sont à lancer par l’humain. Consigner les preuves et limites avant présentation du changement.

## Réalisation et preuves

Le créateur et la liste des anciens worktrees de couche et leurs cibles Make sont retirés. Les fonctions de lecture Git et de contexte restent utilisées par les demandes. Le test d’environnement crée désormais ses dépôts temporaires avec Git : il reste exécutable sans l’ancien créateur. Le guide indique que les anciens worktrees sont conservés. Aucun worktree ou donnée existant n’a été supprimé.

Tests ciblés : `test_worktrees.py` 2 réussites, `test_environment.py` 9 réussites, `test_demand_worktree.py` 9 réussites. `TEST.md` référence toujours `make internal-tests-verifiers` ; les commandes publiques de tests ne changent pas. La suite complète et les tests avec services ne sont pas exécutés.

`test_demand_status.py` : 11 réussites hors sandbox. Le premier lancement dans la sandbox échouait car les métadonnées Git du dépôt principal n’y étaient pas accessibles. `git diff --check` ne signale aucun écart sur les fichiers suivis ; les cartes non suivies ne sont pas couvertes par ce contrôle.

Limite intermédiaire : `check_runtime.py` et `check-dashboard-lane.py` utilisent encore le créateur retiré ; leur traitement est prévu par OPS-118. Ces deux contrôles historiques ne sont pas considérés comme fonctionnels à ce stade. Le diagnostic de lane indiquant l’ancienne commande sera également adapté par OPS-118.

## Verdict humain

Aucun verdict humain.

## Commits

Aucun commit de tâche.
