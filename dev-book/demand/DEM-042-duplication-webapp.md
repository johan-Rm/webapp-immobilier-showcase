# DEM-042 — Cibler la détection de duplication dans la webapp

- Type : consolidation
- État : analyse et découpage prêts ; implémentation non engagée
- Session de création : `722b457e-1371-4221-9fc3-38757341bfbd`
- Session intervenante : `8a587759-f0ff-4f58-a773-d2e8236c83cb` ; fil Codex consolidation `01a26976-4243-7402-a6e9-21981ab79650`
- Branche : `demands/DEM-042-duplication-webapp`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-042-duplication-webapp`
- Source : interview humaine du 11 décembre 2026 ; prolonge la détection de fragments similaires de DEM-013.
- Demande liée : DEM-041 pour le modèle de sortie.

## Constat et résultat attendu

L’ancienne commande comparait des fragments sans distinguer le rôle des sources. Distinguer trois recherches, sans commande globale ni alias de l’ancien Make, sur les sources applicatives dans `webapp/{base,server,services,shared,dashboard,sites}`, sans `GD_TARGET`.

## Critères observables

- `make conventions-tests-webapp-code-duplication-composables VERBOSE=1` : composables JS/TS uniquement.
- `make conventions-tests-webapp-code-duplication-logic VERBOSE=1` : composables, services JS/TS et blocs Vue `<script setup>` des composants, avec comparaisons entre ces catégories.
- `make conventions-tests-webapp-code-duplication-templates VERBOSE=1` : blocs Vue `<template>` uniquement.
- Chaque signalement reste non bloquant et affiche les deux fichiers avec leurs lignes. Documenter les commandes dans la recette et le manuel Make issu de la PR #38.

## Essai et questions pour l’analyse

Pilote non commité dans le worktree frère `ok-tu-peux-aussi-modifier-les-tests-en`. Les trois modes ont été vérifiés sur des données synthétiques ; l’humain lance leur recette sur les vraies sources. Le seuil pilote (10 lignes normalisées non vides et 200 caractères) a depuis été confirmé. La comparaison textuelle ne prouve pas une équivalence fonctionnelle. Aucun changement de CI ni refactorisation applicative dans cette demande.


## Analyse du périmètre et des écarts

Base examinée : `develop` à `f0148b1d`. Inventaire statique des fichiers suivis et non ignorés présents, avec exclusions cohérentes avec `classifySource` (tests, déclarations de types et générés). JS/TS désigne ici les extensions `.js` et `.ts` ; classement proposé par segment de dossier `composables` ou `services`. Pour Vue, le tableau compte les fichiers avec balises candidates, sans prétendre mesurer les fragments ni remplacer l’analyse SFC.

| Racine | Composables | Services | Vue | Avec script setup | Avec template |
| --- | ---: | ---: | ---: | ---: | ---: |
| base | 0 | 0 | 16 | 16 | 16 |
| server | 0 | 0 | 0 | 0 | 0 |
| services | 0 | 13 | 0 | 0 | 0 |
| shared | 0 | 0 | 0 | 0 | 0 |
| dashboard | 7 | 0 | 21 | 21 | 21 |
| sites | 38 | 0 | 109 | 108 | 109 |

Les trois recherches portent respectivement sur 45, 166 et 146 fichiers candidats observés. Les racines sans candidats restent éligibles à l’avenir. Hors périmètre : autres racines, sources JS/TS hors catégories, styles, scripts Vue sans `setup`, tests et générés au sens du classificateur existant ; aucune refactorisation des doublons détectés. Le worktree du pilote est déclaré `prunable` et son chemin est absent : pilote et recette réelle non revus. Les copies de worktrees ne sont pas incluses dans l’inventaire.

### Entrées, sorties et contrôles existants

- [Sélecteur applicatif](../../codebase-integrity/commun/application-scope.ts) : partition par cible ; réutiliser sa classification sans appliquer la partition aux trois nouveaux modes.
- [Comparateur](../../codebase-integrity/domaines/qualite-code/scripts/verify-duplicates.ts) : fenêtres exactes de 10 lignes normalisées, au moins 200 caractères cumulés, fusion des fenêtres contiguës, rejet des fenêtres qui se chevauchent dans un même fichier. Aucun AST ni rapprochement de variantes renommées. La normalisation et le filtrage des commentaires sont heuristiques ; ne pas assimiler un signalement à une équivalence fonctionnelle.
- [Exécution et rapport](../../webapp/scripts/quality/source-quality.ts), [dispatch](../../webapp/scripts/quality/run.ts) et [présentation](../../codebase-integrity/commun/check_presentation.py) : l’entrée historique agrège le texte complet et expose les détails dans le JSON, mais pas les deux emplacements dans la console. Extraire les blocs SFC de premier niveau, conserver l’origine et la ligne réelle, ne pas concaténer des blocs distincts.
- [Make](../../infra/make/Makefile.dev), [recette](../../TEST.md), [registre](../../codebase-integrity/conventions.json) : l’ancien nom public est encore référencé. Supprimer l’ancienne cible Make et ses entrées, sans alias ni agrégat ; conserver la commande Bun historique et son contrat pour la [CI inchangée](../../.github/workflows/conventions.yml), ainsi que le test de plan CI. Aligner la présentation sur DEM-041 sans dépendance de code présumée ; vérifier le statut avant implémentation.
- Manuel Make de la PR #38 : référence fonctionnelle du cadrage, provenance et emplacement à vérifier ; le guide local renvoie à `make codebase-integrity`, mais ne suffit pas à identifier le contenu exact de la PR.

### Seuil et options examinées

L’humain a confirmé de retenir **10 lignes normalisées et 200 caractères**, valeur déjà employée par le comparateur, comme référence des trois modes ; revoir le bruit via la recette humaine sans rendre les signalements bloquants. Abaisser le seuil détecte des fragments plus courts mais accroît le bruit ; le relever réduit le bruit mais augmente les omissions. Des seuils propres à chaque mode exigeraient davantage de calibration et de tests ; aucune mesure réelle ne le justifie à ce stade. Ne pas modifier le seuil du mode Bun historique en CI.

### Matrice des cartes

| Carte | Couche | Résultat et preuves attendues | Dépendances |
| --- | --- | --- | --- |
| [OPS-149](../tasks/OPS-149-cibler-corpus-duplication.md) | devops | Corpus, extraction SFC, lignes d’origine, tests ciblés ; CI historique inchangée. | Aucune. |
| [OPS-150](../tasks/OPS-150-exposer-commandes-duplication.md) | devops | Trois entrées Make, sortie détaillée, manuel, registre et recette ; contrôles de catalogue et de format. | OPS-149 pour la réalisation. DEM-041 est une référence de présentation, pas une intégration présumée. |

L’exécution sur les vraies sources relève de la recette humaine d’ensemble. Aucun test ni contrôle exécuté à cette étape. Aucun changement de code, de documentation de référence ni de CI.

### Décision humaine

Réponse « oui » à la confirmation du seuil pour les trois modes : **10 lignes normalisées non vides et au moins 200 caractères**. Les détections demeurent informatives.

## Contribution prévue

```contribution-json
{
  "version": 1,
  "corrections": [
    {
      "chemins": [
        "codebase-integrity/commun/application-scope.ts",
        "codebase-integrity/domaines/qualite-code/scripts/verify-duplicates.ts",
        "codebase-integrity/domaines/qualite-code/tests/verify-duplicates.vitest.ts",
        "webapp/scripts/quality/source-quality.ts",
        "webapp/scripts/quality/source-quality.vitest.ts",
        "webapp/scripts/quality/run.ts",
        "docs/10.conventions-techniques/webapp/README.md"
      ],
      "convention": "docs/10.conventions-techniques/webapp/README.md#duplication-de-code-applicatif",
      "controles": [
        "codebase-integrity/domaines/qualite-code/tests/verify-duplicates.vitest.ts",
        "webapp/scripts/quality/source-quality.vitest.ts"
      ]
    },
    {
      "chemins": [
        "infra/make/Makefile.dev",
        "codebase-integrity/commun/check_presentation.py",
        "codebase-integrity/commun/check_catalog.py",
        "codebase-integrity/domaines/fiabilite-verifications/tests/test_check_presentation.py",
        "codebase-integrity/domaines/fiabilite-verifications/tests/test_check_catalog.py",
        "codebase-integrity/domaines/fiabilite-verifications/scripts/check_runtime_names.py",
        "codebase-integrity/domaines/fiabilite-verifications/tests/test_runtime_names.py"
      ],
      "convention": "docs/10.conventions-techniques/infra/README.md#exécution-des-contrôles-du-projet",
      "controles": [
        "codebase-integrity/domaines/fiabilite-verifications/tests/test_check_presentation.py",
        "codebase-integrity/domaines/fiabilite-verifications/tests/test_check_catalog.py",
        "codebase-integrity/domaines/fiabilite-verifications/tests/test_runtime_names.py"
      ]
    },
    {
      "chemins": [
        "codebase-integrity/conventions.json"
      ],
      "convention": "docs/10.conventions-techniques/docs/README.md#registre-des-conventions",
      "controles": [
        "codebase-integrity/domaines/fiabilite-verifications/scripts/check_registry.py"
      ]
    }
  ],
  "accompagnements": [
    {
      "chemins": [
        "TEST.md"
      ],
      "motif": "Recette humaine des trois modes ciblés et retrait de la commande Make obsolète."
    }
  ]
}
```

## Décision de publication

Après présentation du rebase, l’humain a demandé explicitement « envoi la pr » pour la version `cd5446e18f32a5d028eca55fdd9095bf93e77701` (OPS-149 `ca430609`, OPS-150 `cd5446e1`). Cette décision autorise la publication vers `develop` ; elle ne constitue pas une attestation d’exécution humaine de la recette.
