# OPS-137 — Cartographier les sources des contrôles

- Demande : [DEM-038](../demand/DEM-038-cartographie-guide-tests.md)
- Session de création : `19045668-780e-4296-9c4d-15b1b9979e5c`
- Couche : devops
- Branche : `demands/DEM-038-cartographie-guide-tests`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-038-cartographie-guide-tests`
- État : cartographie validée pour commit.
- Chemins autorisés : `TEST.md`, `dev-book/demand/DEM-038-cartographie-guide-tests.md`, `dev-book/tasks/OPS-137-cartographier-tests.md`.
- Dépendances : aucune.

## Résultat et critères

Ajouter en fin de recette une arborescence courte pour la cible Showcase. Rattacher les dossiers aux blocs existants en distinguant tests AIDE, tests applicatifs, vérificateurs, tests des vérificateurs, scripts de charge et profils Lighthouse. Les outils tiers ne sont pas des scénarios écrits dans le dépôt. Préciser que Dashboard et Client 2 ne sont pas inventoriés dans cette vue. Préserver toutes les commandes et leur ordre.

Comparer les repères à la recette en vigueur et suivre les cibles Make jusqu’aux scripts ou sélections de tests ; consigner les sources et écarts éventuels. Ne pas modifier le lanceur, les tests ni les contrôles.

## Réalisation et preuves

La cartographie est ajoutée en bas de [TEST.md](../../TEST.md), selon les cinq blocs de la recette locale. Les repères ont été relus à partir des recettes Make, du lanceur et des dossiers de tests. La légende indique la cible Showcase et le sens des numéros. Les outils tiers et profils Lighthouse sont identifiés dans l’arborescence, sans commentaire redondant.

Comparaison du fichier à sa version Git : la recette entière est conservée à l’identique, seul le bloc documentaire est ajouté. Contrôle statique ; aucune suite applicative lancée.

## Verdict humain

Verdict humain : « go », validation du commit de la cartographie corrigée.

```verdict-json
{
  "decision": "validé",
  "portee": "OPS-137 : cartographie corrigée et traces de suivi présentées",
  "contenu": {"type": "sha256", "fichier": "TEST.md", "valeur": "b2a7ed2ffc60e35c7fc061674569af216922e46fe8fd25b228fac31f284a832d"}
}
```

### Vérification d’ensemble

Verdict humain : « c’est validé ». Le [résultat de la suite complète](../demand/DEM-038-cartographie-guide-tests.md#vérification-densemble) porte sur le SHA `664b2329f3ef65efd56ccd6c78ee50b0f8003996`.

```verdict-json
{
  "decision": "validé",
  "portee": "OPS-137, commit b5c3a5276646ae433c4e321c318083ea1451858f, vérification d’ensemble de DEM-038.",
  "contenu": {
    "type": "git",
    "valeur": "664b2329f3ef65efd56ccd6c78ee50b0f8003996"
  }
}
```

## Commits

- `b5c3a5276646ae433c4e321c318083ea1451858f` : commit de tâche.
