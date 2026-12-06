# OPS-141 — Nettoyer les anciens worktrees et le cache de la racine

- Demande : [DEM-039](../demand/DEM-039-racine-legacy.md)
- Session de création : 766a425e-43b7-40aa-b9ec-da3c9878062c
- Couche : devops
- Branche : demands/DEM-039-racine-legacy
- Worktree : /home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-039-racine-legacy
- État : réalisée et validée
- Chemins autorisés : `worktree/DEM-010-sections-script-setup-dashboard`, `worktree/DEM-012-responsabilites-composables`, `worktree/DEM-025-lisibilite-tests-verificateurs`, leur répertoire parent `worktree/` devenu vide et le seul cache Vite sous `node_modules/` du dépôt principal
- Dépendances : [OPS-140](./OPS-140-retirer-workspace-vscode-obsolete.md) ; présenter d’abord le changement versionné, puis vérifier le SHA réel lors de la reprise.

## Résultat et critères

- Revalider l’identité et l’inoccupation des trois worktrees ciblés avant tout retrait. Examiner état, fichiers ignorés et ressources locales sans exposer de secrets. L’analyse a relevé des éléments ignorés dans DEM-010 et DEM-025 ; un état Git propre ne prouve pas l’inoccupation.
- Au moment autorisé pour le nettoyage local, retirer les trois worktrees par Git, sans sauvegarde de leur contenu local, puis retirer le répertoire parent uniquement s’il est vide. En présence d’un chemin inattendu ou d’une activité non résolue, suspendre le retrait correspondant.
- Vérifier que le `node_modules/` du dépôt principal ne contient toujours que le cache Vite identifié avant de le retirer. Ne pas toucher aux dépendances de `webapp/` ou `codebase-integrity/`, ni à `.aws`.
- Consigner les comparaisons avant/après des chemins et inscriptions Git ciblés. Préserver les branches et les worktrees hors périmètre, ainsi que les traces historiques. Pas de purge Git globale ; les inscriptions historiques signalées `prunable` ne sont pas un motif de purge des autres espaces.
- Préparer et tracer cette opération locale séparément du changement livrable. Aucun commit vide pour le nettoyage ; pas de nouveau contrôle CI.

## Réalisation et preuves

Exécutée après le commit OPS-140 (`a4312b9bae319814af4df6ef24aa0f645458ff39`).

- Avant : identités Git vérifiées, aucun changement non ignoré ni processus détecté par `lsof`, aucun conteneur actif lié aux trois chemins. Le contenu ignoré a été supprimé sans sauvegarde conformément au cadrage.
- Retrait ciblé par `git worktree remove --force` des trois espaces, puis suppression du répertoire vide et du seul cache Vite de la racine.
- Après : dossier et cache absents ; liste des autres inscriptions Git, références de branches et état Git du dépôt principal comparés à l’identique. Pas de purge globale, aucune intervention sur `.aws` ou les dépendances des sous-projets.

Contrôles locaux ponctuels uniquement ; aucun test applicatif ni nouveau contrôle CI.

## Verdict humain

Verdict humain explicite : « validé », dans la vérification d’ensemble de DEM-039. Porte sur le nettoyage local et les contrôles avant/après ci-dessus ; aucun commit d’implémentation pour cette opération locale.

## Commits

Aucun.
