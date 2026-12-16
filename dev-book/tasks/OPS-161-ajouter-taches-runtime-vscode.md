# OPS-161 — Ajouter quatre tâches VS Code pour les tests runtime

- Demande : [DEM-047](../demand/DEM-047-consolidation-taches-runtime-vscode.md)
- Type : consolidation
- Session de création : `01a27886-3544-71a3-8ccd-b7bb50183cae`
- Couche : devops
- Branche : `demands/DEM-047-consolidation-taches-runtime-vscode`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-047-consolidation-taches-runtime-vscode`
- État : validée par l’humain le 16 décembre 2026.
- Chemins autorisés : `.vscode/tasks.json`, `dev-book/demand/DEM-047-consolidation-taches-runtime-vscode.md`, `dev-book/tasks/OPS-161-ajouter-taches-runtime-vscode.md`
- Dépendances : DEM-044 ; relever le SHA intégré dans develop et vérifier la disponibilité du socle sur la branche de demande. SHA d95f5ecc06682afbf3e62bea45705e8003e47e56 confirmé dans HEAD après rebase sur bd2cafe4. OPS-160 ne conditionne que la comparaison finale.

## Résultat et critères

Ajouter exactement les quatre tâches indépendantes du tableau de la demande. Conserver les tâches Docker/CI et les entrées de sélection intégrées. Aucun import du prototype local, aucune orchestration du serveur, aucun changement de recette, de script, de test ou de CI.

## Réalisation et preuves

Ajout de quatre processus Make indépendants à la racine ouverte, chacun dans un nouveau terminal. Comparaison Python du JSON à HEAD et à la recette : succès. Quatre tâches initiales et entrées inchangées, quatre libellés uniques conformes, commandes exactes, profils Lighthouse uniquement, aucun dependsOn. Recette identique à develop : couverture en section 3 et quatre appels runtime en section 4. Diff Git sans erreur d’espacement.

À vérifier dans VS Code : quatre lancements après un seul démarrage avec make test-up, puis échec visible serveur absent sans relance automatique. Aucun lancement runtime effectué.

## Verdict humain

Validation explicite de la configuration pour commit, hors essais runtime et verdict final. Contrôle documentaire réussi (code 0).

## Commits

Commit initial identifié par le scope OPS-161.

## Verdict final du 16 décembre 2026

Validation globale explicite de DEM-047, incluant cette carte (e18d2068) et les tests c8ad4d56. Preuves et limites dans la demande.
