# OPS-114 — Aligner les agents et conserver les configurations

- Demande : DEM-031
- Type : consolidation
- Couche : devops
- Session de création : `01a22835-4260-78f2-a803-64addb9a632c`
- Branche : `demands/DEM-031-instructions-agents`
- Worktree : `.`
- État : changement validé par l’humain et commité.
- Chemins autorisés : `.github/agents/development.agent.md`, `.github/agents/consolidation.agent.md`, `.codex/hooks.json`, `.codex/instructions/readme-test.instructions.md`.
- Dépendances : aucune.

## Résultat et critères

Aligner les deux agents sur les skills et les validations de leur boucle, sans passage automatique d’étape. Conserver le hook et l’instruction conditionnelle identifiés dans la demande. Établir leurs conditions d’activation et les capacités effectives de l’environnement ; fournir des vérifications reproductibles et signaler toute limite. Présenter chaque changement à l’humain avant son commit.

Les quatre fichiers identifiés ont été repris du dépôt principal après vérification de leurs empreintes et approbation de l’opération ; les originaux sont conservés. Aucun stash n’a été créé. Les définitions d’agents ont ensuite été adaptées ; le hook et l’instruction de test restent identiques.

## Réalisation et preuves

Le JSON du hook est lisible et sa commande exécutée localement retourne la phrase attendue. Les en-têtes des deux définitions sont présents. `make conventions-tests-docs` réussit : 4 étapes sur 4. Ces contrôles ne prouvent pas que le hook est activé au démarrage, que l’instruction conditionnelle est chargée, ni que les agents sont effectivement sélectionnables dans chaque environnement : vérification humaine en conditions réelles nécessaire.

## Verdict humain

Le 30 novembre 2026, l’humain valide également DEM-031 complète sur `eea64dc6395d09fb6846dbbd4ee3d61d498ef34b`, avec les limites consignées dans la demande.

```verdict-json
{
  "decision": "validé",
  "portee": "Changement OPS-114 présenté avant son commit ; validation globale de DEM-031 en attente",
  "contenu": {
    "type": "git",
    "valeur": "735444b0a4a41a91d3e039d613bb1817910afeef"
  }
}
```

Le 30 novembre 2026, l’humain indique « validé » pour OPS-114. Empreintes SHA-256 des fichiers présentés : hook `87cbb9b1e0cfabc93fc569ffae5b5b1dc380521ad98e77cebc9ffcaa702bb209`, instruction `be085749f5f94ae546bbaefa2d6caca68005882a568fa79a2f1808bf0f8679e3`, consolidation `d7bc0e68489fcf164e2ed01ec3b7f854125b38d29ffb9b1558d946c3dbabebf7`, développement `517315ca992555ed76dbc494aeb02073cd6dcff2775fa35e3ea7096b893c7f21`.

## Commits

Commit de tâche : `735444b0a4a41a91d3e039d613bb1817910afeef`.
