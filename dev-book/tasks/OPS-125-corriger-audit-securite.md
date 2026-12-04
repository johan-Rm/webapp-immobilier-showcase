# OPS-125 — Corriger l'audit de sécurité des dépendances

- Demande : DEM-032
- Type : consolidation
- Couche : devops
- Branche : `demands/DEM-032-legacy-conventions`
- Worktree : `.`
- État : validée par l'humain ; commit local à créer.

## Résultat attendu

Rétablir le contrôle de sécurité des dépendances constaté en échec lors de la vérification de DEM-032, sans affaiblir son seuil. Préserver les usages des dépendances et la reproductibilité des images. Ne pas contrôler automatiquement le contenu ou la présence du dev-book.

## Réalisation et preuves

Une première solution utilisant un correctif local d'une dépendance a été retirée à la demande de l'humain. Ses résultats de tests ne s'appliquent plus à l'état actuel. La correction de sécurité reste à déterminer ; le formatage de `ci-plan.vitest.ts` reste corrigé.

L'exception expirée de l'avis Picomatch retiré a été supprimée. `cross-spawn` est passé de 7.0.6 à 7.1.2 dans les deux fichiers de verrouillage. Après `make checks-rebuild`, l'audit ne signale plus d'avis bloquant dans Codebase Integrity ; il reste 19 avis élevés pour `tar` dans l'application. Aucun correctif local n'a été réintroduit. La version officielle actuelle de `@mapbox/node-pre-gyp` demande encore `tar` 7 ; une solution compatible sans correctif local reste à identifier.

Décision humaine ultérieure : appliquer le correctif local de compatibilité `node-pre-gyp` avec `tar` 8.0.2 et documenter sa suppression future dans `webapp/patches/maintenance.md`. L'installation figée, le test local d'emballage et d'extraction sous Node 22, la reconstruction de l'image des contrôles et l'audit de sécurité réussissent ; les téléchargements HTTP et S3 n'ont pas été vérifiés. Les autres résultats de cette section décrivent les états antérieurs, remplacés par celui-ci.

Les contrôles `third-party-tests-lint` et `third-party-tests-format` réussissent également après reconstruction. La suite complète et le verdict humain restent à réaliser.

## Verdict humain

Validation explicite de la tâche OPS-125 par l'humain le 4 décembre 2026, après présentation de la correction et des résultats des contrôles.

## Commits

Aucun commit de tâche.
