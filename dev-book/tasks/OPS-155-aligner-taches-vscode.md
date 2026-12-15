# OPS-155 — Aligner les quatre tâches VS Code

- Demande : [DEM-046](../demand/DEM-046-previsualisations-locales.md)
- Session de création : `faa09fab-3e51-4771-a6b4-2f424daad6ff`
- Couche : devops
- Branche : `demands/DEM-046-previsualisations-locales`
- État : implémentée et validée par l’humain
- Dépendances : [OPS-154](OPS-154-demarrer-previsualisations.md).

Prototype de référence : worktree local DEM-043 (`DEM-043-harmoniser-libelles-prerequis`). Consulter en lecture seule les quatre entrées VS Code et leurs commandes ; ne pas copier ses changements non commités.

## Résultat et critères

- Périmètre : `.vscode/tasks.json` et section VS Code du guide des demandes.
- Exposer depuis le dossier ouvert : Showcase sans SSR, Showcase en SSR, dashboard sans SSR via son Compose séparé et CI locale inchangée.
- Retirer Client 2 du menu sans supprimer ses commandes Make. Ne pas modifier le moteur de CI ni la réutilisation des terminaux.
- Preuves attendues : quatre commandes résolues et répertoires vérifiés, recette VS Code des trois démarrages, URLs et modes constatés, commande CI inchangée.

## Réalisation et preuves

Les trois tâches de prévisualisation appellent directement les commandes Make
de demande depuis `${workspaceFolder}`. Le Compose de développement séparé
du dashboard active le mode client via le réglage Nuxt existant
`NUXT_DEV_CLIENT_RENDERING` ; aucun Make n’a changé. Les prévisualisations
depuis le checkout principal restent disponibles via les commandes
historiques en terminal, documentées dans le guide.

La tâche CI locale, les paramètres d’intégration Agents, le dossier de
travail et la gestion des terminaux sont inchangés. La CI n’est pas relancée
pour ce contrôle de configuration. La recette exécute les commandes résolues
du JSON dans le worktree ; elle ne déclenche pas l’interface VS Code elle-même.

| Commande résolue dans le worktree DEM-046 | Adresse annoncée et vérifiée |
| --- | --- |
| `make demand-up TARGET=site` | `http://showcase-immobilier.dem-046.localhost:22011/fr` — HTTP 200, `data-ssr=false` |
| `make demand-up TARGET=site MODE=ssr` | Même adresse — HTTP 200, `data-ssr=true` après arrêt du mode client |
| `make demand-up TARGET=dashboard` | `http://dashboard.dem-046.localhost:22013/connexion` — HTTP 200, `data-ssr=false` |
| `bash infra/scripts/run-local-ci.sh` | Définition identique à la version précédente |

Verdict humain : validé avec les limites de recette ci-dessus.
