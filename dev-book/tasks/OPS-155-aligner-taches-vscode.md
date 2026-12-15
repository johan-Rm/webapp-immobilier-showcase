# OPS-155 — Aligner les quatre tâches VS Code

- Demande : [DEM-046](../demand/DEM-046-previsualisations-locales.md)
- Session de création : `faa09fab-3e51-4771-a6b4-2f424daad6ff`
- Couche : devops
- Branche : `demands/DEM-046-previsualisations-locales`
- État : prête à implémenter
- Dépendances : [OPS-154](OPS-154-demarrer-previsualisations.md).

Prototype de référence : worktree local DEM-043 (`DEM-043-harmoniser-libelles-prerequis`). Consulter en lecture seule les quatre entrées VS Code et leurs commandes ; ne pas copier ses changements non commités.

## Résultat et critères

- Périmètre : `.vscode/tasks.json` et section VS Code du guide des demandes.
- Exposer depuis le dossier ouvert : Showcase sans SSR, Showcase en SSR, dashboard sans SSR via son Compose séparé et CI locale inchangée.
- Retirer Client 2 du menu sans supprimer ses commandes Make. Ne pas modifier le moteur de CI ni la réutilisation des terminaux.
- Preuves attendues : quatre commandes résolues et répertoires vérifiés, recette VS Code des trois démarrages, URLs et modes constatés, commande CI inchangée.

## Réalisation et preuves

Non démarrée ; contrôles à consigner aux étapes suivantes.
