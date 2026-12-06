# DEM-038 — Cartographier les tests et guider leur écriture dans Showcase

- Type : consolidation
- Session de création : `19045668-780e-4296-9c4d-15b1b9979e5c`
- État : livrables validés pour commit ; vérification d’ensemble à engager
- Branche : `demands/DEM-038-cartographie-guide-tests`
- Base : `79fbb75093e920446979bd0e93ddea0a836e5b50`
- Worktree : `.` (worktree de la demande)

## Besoin et décisions

La [recette manuelle](../../TEST.md) explique comment lancer les contrôles, mais ne permet pas de trouver rapidement leurs sources. L’humain confirme une arborescence courte en fin de recette et demande, dans la même consolidation, un guide applicatif avec trois exemples concrets, accessible depuis le [sommaire Application](../../docs/3.application/index.md).

L’ajout d’une règle de rédaction (OPS-139) a été abandonné sur décision humaine. Ne modifier ni commandes, ni tests, ni conventions techniques, ni skills. La décision d’actualiser la recette au moment où un test en modifie la procédure relève du workflow et ne fait pas partie des livrables.

## Analyse

La recette locale a cinq familles. Les cibles des [recettes Make](../../infra/make/Makefile.dev) et du [lanceur](../../webapp/scripts/quality/run.ts) distinguent scénarios et contrôles : les conventions sont appliquées au dépôt, alors que les suites internes éprouvent les vérificateurs et le produit. La préparation des fixtures n’est pas une suite. Mutation et couverture réutilisent des tests ; les profils Lighthouse n’en sont pas.

La référence locale `origin/develop` à `8b8eb12a`, non rafraîchie, contient DEM-036 : la recette utilise `internal-tests-with-coverage` et garde les audits Lighthouse en fin de bloc. Adapter les repères au fichier en vigueur lors de la rédaction ; aucune intégration de branche n’a été effectuée. Les exemples retenus sont détaillés dans la seconde carte.

## Critères et cartes

| Carte | Couche | Résultat | Dépendance de réalisation |
| --- | --- | --- | --- |
| [OPS-137](../tasks/OPS-137-cartographier-tests.md) | devops | Cartographier les sources des contrôles | Aucune |
| [OPS-139](../tasks/OPS-139-privilegier-descriptions-utiles.md) | devops | Abandonnée : règle de rédaction documentaire | Aucune |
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
        "docs/3.application/index.md"
      ],
      "motif": "Cartographie de la recette et guide d’écriture, sans modifier les conventions ni leurs contrôles."
    }
  ],
  "sans_correction": "Périmètre exclusivement documentaire."
}
```

## Vérification et livraison

OPS-137 : cartographie validée et commitée (`b5c3a527`). OPS-138 : guide validé pour commit. OPS-139 : abandonnée, modification locale retirée. Aucune suite complète ni livraison.
