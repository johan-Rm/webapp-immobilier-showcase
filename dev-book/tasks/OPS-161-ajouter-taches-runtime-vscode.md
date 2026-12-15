# OPS-161 — Ajouter quatre tâches VS Code pour les tests runtime

- Demande : [DEM-047](../demand/DEM-047-consolidation-taches-runtime-vscode.md)
- Type : consolidation
- Session de création : `01a27886-3544-71a3-8ccd-b7bb50183cae`
- Couche : devops
- Branche : `demands/DEM-047-consolidation-taches-runtime-vscode`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-047-consolidation-taches-runtime-vscode`
- État : préparée, réalisation en attente de DEM-044
- Chemins autorisés : `.vscode/tasks.json`, `dev-book/demand/DEM-047-consolidation-taches-runtime-vscode.md`, `dev-book/tasks/OPS-161-ajouter-taches-runtime-vscode.md`
- Dépendances : DEM-044 ; relever le SHA intégré dans develop et vérifier la disponibilité du socle sur la branche de demande. Aucun SHA d’intégration confirmé. OPS-160 ne conditionne que la comparaison finale.

## Résultat et critères

Ajouter exactement les quatre tâches indépendantes du tableau de la demande. Conserver les tâches Docker/CI et les entrées de sélection intégrées. Aucun import du prototype local, aucune orchestration du serveur, aucun changement de recette, de script, de test ou de CI.

## Réalisation et preuves

Aucune réalisation à ce stade. Consigner la comparaison du JSON avant/après : quatre libellés uniques ajoutés, arguments Make exacts, profils uniquement pour Lighthouse, aucune dépendance de démarrage ou d’arrêt, aucune perte d’entrée. Refuser tout écart. Comparer ensuite avec le bloc 5 final. Faire vérifier par l’humain les quatre lancements successifs sur le serveur partagé et la remontée d’un échec serveur absent, sans relance automatique. Relever sorties, statuts et limites ; ne pas transformer les scores en seuils.

## Verdict humain

Aucun verdict humain.

## Commits

Aucun commit de tâche.
