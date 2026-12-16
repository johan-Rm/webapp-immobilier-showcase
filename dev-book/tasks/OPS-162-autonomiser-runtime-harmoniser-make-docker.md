# OPS-162 — Rendre les tests runtime autonomes et harmoniser Make et Docker

- Demande : [DEM-047](../demand/DEM-047-consolidation-taches-runtime-vscode.md)
- Type : consolidation
- Session de création : `01a27886-3544-71a3-8ccd-b7bb50183cae`
- Couche : devops
- Branche : `demands/DEM-047-consolidation-taches-runtime-vscode`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-047-consolidation-taches-runtime-vscode`
- État : validée par l’humain le 16 décembre 2026.
- Dépendances : OPS-161 fournit les quatre tâches ; OPS-160 est vérifiée dans la recette finale.
- Chemins autorisés : cette carte et sa demande, TEST.md, .vscode/tasks.json, Makefile, infra/{make,scripts,docker,tests}, documentation et consommateurs concernés dans docs, webapp/scripts/quality, codebase-integrity et .github/workflows.

## Résultat et critères

Appliquer le recadrage de la demande en une seule intervention. Les tâches VS Code délèguent à Make. Ne pas modifier les seuils, les scénarios métier ni étendre Client 2 sans arbitrage.

## Contrôles et preuves à fournir

- Tester les quatre lancements à froid et à chaud, les erreurs, interruptions, appels concurrents, URL explicites et ports occupés. Vérifier le code de sortie et les conteneurs avant et après.
- Vérifier les commandes et noms par cible, la découverte, la migration des anciens noms et la protection des autres demandes et clones. Contrôler les références restantes dans la CI, les scripts, les tâches et la documentation.
- Actualiser TEST.md et les guides. Exécuter les tests infra et contrôles documentaires concernés. Faire confirmer les quatre parcours VS Code par l’humain.

## Preuves du 16 décembre 2026

- Les quatre commandes de [TEST.md](../../TEST.md) correspondent exactement aux arguments des [tâches](../../.vscode/tasks.json). Sur Showcase, Playwright, k6 et Lighthouse mobile et ordinateur : 4/4 à froid et 4/4 sur le même conteneur manuel (port 22019). Cycle Make demand-test-up/status/down vérifié ; après correction du double nettoyage, arrêt manuel réussi (code 0).
- Refus du port occupé et du second contrôle concurrent. URL explicite inaccessible : échec sans démarrage. Interruption SIGINT au démarrage et profil Lighthouse invalide (Make 2) : aucun conteneur runtime restant.
- Configuration Compose vérifiée pour Showcase et Dashboard ; découverte des anciens et nouveaux noms, coexistence et refus de clone simulés, sans démarrage réel des prévisualisations. TARGET=site refusé ; Client 2 vérifié à sec sur internal-tests-unit, sans extension des prévisualisations ni de VS Code.
- make codebase-integrity, check_runtime_names.py, check_docs.py (23 documents), syntaxe Bash et git diff --check réussis.
- Unittest : test_demand*.py 32/34, test_docs.py 26/27, test_check_catalog.py 4/5. Les quatre échecs portent sur les anciens contrats site, test-up, recette manuelle et checks-prepare. Étape 04 : adapter ces tests et les références de ci-plan.vitest.ts, puis les exécuter. Suite complète et CI/CD non lancées ; validation humaine des quatre tâches VS Code en attente.
- À examiner en livraison : recette, guide des demandes, convention infra et guide de validation CI.

## Verdict humain

Le 16 décembre 2026, l’humain valide le changement présenté pour commit. La vérification finale reste distincte.

## Verdict final du 16 décembre 2026

Validation globale explicite de DEM-047, incluant cette carte (e95eba90) et les tests c8ad4d56. Preuves et limites dans la demande.

## Correctif après ouverture de la PR 44

GitHub : échec du test de compatibilité de quality-verify pour Client 2 et Dashboard. Ajouter check et quality-verify au traitement de TARGET pour que la valeur explicite prime sur GD_TARGET hérité, sans modifier les tests.
Contrôle local dans Docker : vitest run scripts/quality/ci-plan.vitest.ts avec GD_TARGET successivement à client2-immobilier, dashboard et showcase-immobilier : 67/67 pour chaque cible. Make à sec avec FAMILY=contracts sur les deux commandes : trois cibles reconnues, valeur héritée conservée sans TARGET, site refusé. Correctif validé par l’humain pour publication sur la PR 44 ; nouvelle CI en attente.
