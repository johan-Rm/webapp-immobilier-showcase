# DEM-038 — Cartographier les tests et guider leur écriture dans Showcase

- Type : consolidation
- Session de création : `19045668-780e-4296-9c4d-15b1b9979e5c`
- État : implémentation en cours ; OPS-137 validée pour commit
- Branche : `demands/DEM-038-cartographie-guide-tests`
- Base : `79fbb75093e920446979bd0e93ddea0a836e5b50`
- Worktree : `.` (worktree de la demande)

## Besoin et décisions

La [recette manuelle](../../TEST.md) explique comment lancer les contrôles, mais ne permet pas de trouver rapidement leurs sources. L’humain confirme une arborescence courte en fin de recette et demande, dans la même consolidation, un guide applicatif avec trois exemples concrets, accessible depuis le [sommaire Application](../../docs/3.application/index.md).

L’humain confirme l’ajout d’une règle de rédaction aux conventions documentaires du projet : décrire ce que fait l’élément et ce que le lecteur doit en faire. Ne préciser ce qu’il ne fait pas que si cette limite évite une erreur concrète d’usage ou d’interprétation. Appliquer ce principe aux livrables de la demande et le signaler dans le renvoi existant d’[AGENTS.md](../../AGENTS.md), sans y dupliquer la règle.

Ne modifier ni commandes, ni tests, ni autres conventions techniques, ni skills. La décision d’actualiser la recette au moment où un test en modifie la procédure relève du workflow et ne fait pas partie des livrables.

## Analyse

La recette locale a cinq familles. Les cibles des [recettes Make](../../infra/make/Makefile.dev) et du [lanceur](../../webapp/scripts/quality/run.ts) distinguent scénarios et contrôles : les conventions sont appliquées au dépôt, alors que les suites internes éprouvent les vérificateurs et le produit. La préparation des fixtures n’est pas une suite. Mutation et couverture réutilisent des tests ; les profils Lighthouse n’en sont pas.

La référence locale `origin/develop` à `8b8eb12a`, non rafraîchie, contient DEM-036 : la recette utilise `internal-tests-with-coverage` et garde les audits Lighthouse en fin de bloc. Adapter les repères au fichier en vigueur lors de la rédaction ; aucune intégration de branche n’a été effectuée. Les exemples retenus sont détaillés dans la seconde carte.

## Critères et cartes

| Carte | Couche | Résultat | Dépendance de réalisation |
| --- | --- | --- | --- |
| [OPS-137](../tasks/OPS-137-cartographier-tests.md) | devops | Cartographier les sources des contrôles | Aucune |
| [OPS-139](../tasks/OPS-139-privilegier-descriptions-utiles.md) | devops | Préciser la règle de rédaction documentaire | Aucune |
| [OPS-138](../tasks/OPS-138-documenter-tests-application.md) | devops | Guider l’écriture des tests applicatifs | Aucune |

Vérification d’ensemble : cohérence avec la recette, exactitude des exemples et de leurs limites, liens valides, aucune modification des commandes. Utiliser le contrôle documentaire existant ; aucun nouveau contrôle déterministe n’est nécessaire.

## Déclaration de contribution

```contribution-json
{
  "version": 1,
  "corrections": [],
  "accompagnements": [
    {
      "chemins": [
        "TEST.md",
        "docs/3.application/tester-application.md",
        "docs/3.application/index.md",
        "docs/10.conventions-techniques/docs/README.md",
        "AGENTS.md"
      ],
      "motif": "Cartographie de la recette et guide d’écriture, avec une règle de rédaction ciblée, sans modifier les contrôles."
    }
  ],
  "sans_correction": "Périmètre exclusivement documentaire."
}
```

## Vérification et livraison

OPS-137 : cartographie corrigée et validée pour commit. OPS-138 et OPS-139 : rédaction non commencée. Aucune suite complète ni livraison.
