# OPS-129 — Retirer les traces et les textes temporaires de la documentation

- Demande : [DEM-033](../demand/DEM-033-durabilite-documentaire.md)
- Type : consolidation
- Session de création : `1b8f98a5-ab61-4044-91db-cbf814f56502`
- Couche : devops
- Branche : `demands/DEM-033-durabilite-documentaire`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-033-durabilite-documentaire`
- État : validée par l’humain ; livraison en attente
- Chemins autorisés : `docs/` restant après OPS-128 ; `dev-book/` uniquement pour tracer cette carte et ses preuves.
- Dépendances : OPS-127 et OPS-128 ; aucun SHA de réalisation à ce stade

## Résultat et critères

Recenser et relire chaque fichier restant, y compris YAML, exemples, commentaires et ressources textuelles ; dédupliquer la cible du README symbolique. Éliminer récits de travail, résultats datés, notes provisoires et états d’avancement. Reformuler les informations utiles en règles durables sans supprimer les exemples datés légitimes ni les procédures opérationnelles. Consigner inventaire, corrections, exceptions et limites dans les preuves de la carte. Vérifier séparément structure et liens, puis soumettre le sens des textes à la relecture humaine. Aucun nouveau contrôle lexical, aucun changement des skills.

## Réalisation et preuves

Le corpus final comporte 78 fichiers réguliers (70 Markdown, 8 YAML de navigation) et un README symbolique vers un Markdown déjà compté. Le repérage a couvert l’ensemble du corpus, y compris les exemples, commentaires et fichiers de navigation. Les passages candidats ont été relus en contexte.

- Retrait des comptes rendus datés de migration et de préproduction, des traces d’assemblage SaaS, de l’inventaire chiffré des auto-imports, des pistes SEO non réalisées et du carnet graphique vide.
- Conservation des procédures durables, des dates utilisées comme données d’exemple et des états métier brouillon/publié.
- `make conventions-tests-docs` : 3 étapes réussies. Le passage ne démontre ni l’absence de toute formulation temporaire non repérée, ni l’exactitude opérationnelle de chaque procédure. La relecture humaine du sens reste à faire.
- Les références AIDE communes ne sont pas accessibles au chemin indiqué ; aucun changement des skills.

## Verdict humain

Validation groupée explicite du 4 décembre 2026 : « ok tout est validé ».

```verdict-json
{
  "decision": "validé",
  "portee": "DEM-033, OPS-129 ; suite complète de livraison non exécutée",
  "contenu": {
    "type": "git",
    "valeur": "c33f3080381173ff0d9c5b18fbba507cc4de6d99"
  }
}
```

## Commits

- Réalisation examinée : `c33f3080381173ff0d9c5b18fbba507cc4de6d99`.
