# OPS-149 — Cibler les corpus et préserver les lignes originales

- Demande : [DEM-042](../demand/DEM-042-duplication-webapp.md)
- Type : consolidation
- Session de création : `8a587759-f0ff-4f58-a773-d2e8236c83cb`
- Couche : devops
- Branche : `demands/DEM-042-duplication-webapp`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-042-duplication-webapp`
- État : changement validé pour le commit initial
- Dépendances : aucune.

## Chemins autorisés

- `codebase-integrity/commun/application-scope.ts`
- `codebase-integrity/domaines/qualite-code/scripts/verify-duplicates.ts`
- `codebase-integrity/domaines/qualite-code/tests/verify-duplicates.vitest.ts`
- `webapp/scripts/quality/source-quality.ts`
- `webapp/scripts/quality/source-quality.vitest.ts`
- `webapp/scripts/quality/run.ts`
- `dev-book/demand/DEM-042-duplication-webapp.md`
- `dev-book/tasks/OPS-149-cibler-corpus-duplication.md`

## Résultat et critères

- Exposer trois modes internes sans partition par cible, limités aux sources applicatives de `webapp/{base,server,services,shared,dashboard,sites}`. Composables : fichiers JS/TS des dossiers composables ; logique : ajouter les services JS/TS et le bloc de premier niveau `<script setup>` des composants, avec comparaisons entre catégories ; templates : blocs SFC `<template>` uniquement.
- Réutiliser la classification existante pour exclure tests, déclarations de types et générés. Ignorer styles, scripts Vue sans `setup` et autres sources. Ne pas traiter des balises imbriquées comme de nouveaux blocs et ne pas fusionner des zones disjointes.
- Comparer le texte normalisé au seuil confirmé : 10 lignes non vides et au moins 200 caractères cumulés. Préserver les deux chemins et leurs numéros de ligne d'origine, y compris pour un bloc Vue. Les duplications sont informatives ; les erreurs d'exécution restent distinctes.
- Préserver les modes historiques Bun `duplicates --target` et `functions-debug`, ainsi que les workflows CI et le comportement applicatif.

## Réalisation et preuves attendues

- Étendre les tests ciblés du comparateur et du lanceur : seuil juste en dessous/au seuil pour les deux dimensions, comparaisons croisées, isolation des trois corpus, exclusions, lignes Vue d'origine, tri stable et résultat non bloquant.
- Consigner les résultats et les limites dans la carte ; aucune exécution à l'analyse.

### Contrôles effectués

- `git diff --check` : réussi. Formatage TypeScript avec les options du projet ; le plugin Tailwind n’est pas utilisé pour ces fichiers sans styles.
- `bun --no-env-file run verify -- duplicates-{composables,logic,templates}` : trois exécutions distinctes, codes 0 avec `GD_TARGET=invalid`, respectivement 0, 63 et 91 signalements, aucun blocage. Dépendances existantes du checkout principal chargées via `NODE_PATH` ; installation et image Docker non modifiées.
- Plan `duplicates-logic --list` : périmètre `webapp`, aucune cible passée au processus ; `duplicates-logic --target dashboard` est rejeté avec code 1. Rapports JSON relus : lignes renseignées dans les fichiers réels et détection croisée JS/TS–Vue dans le mode logique.
- Modes historiques `duplicates --target showcase-immobilier` et `functions-debug --target showcase-immobilier` : codes 0, respectivement 161 et 114 signalements, aucun blocage, avant l’ajustement du libellé et du plan des nouveaux modes uniquement.
- Tests automatisés nouveaux ou modifiés reportés à la vérification/arbitrage pour cette carte d’implémentation. Recette Make et sortie console détaillée dans OPS-150.

## Verdict et commits

Verdict humain « validé » sur le lot OPS-149 présenté, autorisant son commit initial uniquement ; ne vaut pas validation finale de DEM-042.

Après présentation du rebase, l’humain a demandé explicitement « envoi la pr » pour la version `cd5446e18f32a5d028eca55fdd9095bf93e77701` (OPS-149 `ca430609`, OPS-150 `cd5446e1`). Cette décision autorise la publication vers `develop` ; elle ne constitue pas une attestation d’exécution humaine de la recette.
