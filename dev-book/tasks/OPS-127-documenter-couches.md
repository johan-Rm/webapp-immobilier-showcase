# OPS-127 — Documenter les couches et retirer le routage déclaratif

- Demande : [DEM-033](../demand/DEM-033-durabilite-documentaire.md)
- Type : consolidation
- Session de création : `1b8f98a5-ab61-4044-91db-cbf814f56502`
- Couche : devops
- Branche : `demands/DEM-033-durabilite-documentaire`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-033-durabilite-documentaire`
- État : validée par l’humain ; livraison en attente
- Chemins autorisés : `docs/1.getting-started/dev-book.md`, `AGENTS.md`, `docs/10.conventions-techniques/codebase-integrity/README.md`, `infra/config/layer-routing.json`, `codebase-integrity/domaines/construction-livraison/tests/test_layer_routing.py`.
- Dépendances : Aucune

## Résultat et critères

Reporter les cinq couches, leurs rôles, identifiants, préfixes, chemins, exceptions dashboard et repli devops dans le guide existant. Mettre à jour le renvoi des instructions. Retirer le JSON et son test sans contrôle de remplacement. Comparer le guide au JSON de la base, rechercher les consommateurs actifs et exécuter le contrôle documentaire adapté. Conserver les références historiques du journal.

## Réalisation et preuves

Les cinq couches et le repli DevOps figurent dans le guide dev-book. Les instructions et la convention d’affectation renvoient à une source documentaire ; le JSON et son test ont été supprimés sans remplacement.

- Comparaison avec le JSON de base : cinq identifiants, préfixes, rôles, listes de chemins et repli conservés.
- Recherche des anciens chemins hors journal : aucune référence active restante dans les fichiers suivis examinés. Les consommateurs externes éventuels ne sont pas couverts.
- `make conventions-tests-docs` : 3 étapes réussies sur l’arbre intégrant aussi OPS-128 et OPS-129.

## Verdict humain

Validation groupée explicite du 4 décembre 2026 : « ok tout est validé ».

```verdict-json
{
  "decision": "validé",
  "portee": "DEM-033, OPS-127 ; suite complète de livraison non exécutée",
  "contenu": {
    "type": "git",
    "valeur": "34d186aa17007236f386375516bc50f97687d3d5"
  }
}
```

## Commits

- Réalisation examinée : `34d186aa17007236f386375516bc50f97687d3d5`.
