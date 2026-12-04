# OPS-128 — Simplifier la recette et retirer les guides des contrôles

- Demande : [DEM-033](../demand/DEM-033-durabilite-documentaire.md)
- Type : consolidation
- Session de création : `1b8f98a5-ab61-4044-91db-cbf814f56502`
- Couche : devops
- Branche : `demands/DEM-033-durabilite-documentaire`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-033-durabilite-documentaire`
- État : validée par l’humain ; livraison en attente
- Chemins autorisés : `TEST.md`, `docs/controles/`, `docs/index.md`, `docs/1.getting-started/worktrees.md` (renommé en `demandes-et-taches.md`) et ses renvois actifs, `docs/3.application/ci-conventions-validation.md`, `codebase-integrity/domaines/fiabilite-verifications/scripts/check_runtime_names.py` et son test ciblé si nécessaire.
- Dépendances : Aucune

## Résultat et critères

Supprimer les pages sans reprendre leur contenu et corriger les références actives. Conserver le contrôle runtime en le faisant lire TEST.md. Livrer dans TEST.md une courte mention et un bloc unique réutilisant les commandes Make et les profils de la recette, sans nouvelle cible. Ce cadrage initial a été remplacé par la recette à deux terminaux décrite dans la réalisation finale. Vérifier la syntaxe shell, le contrôle runtime et les liens ; vérifier réussite, port occupé, échec de démarrage, échec de commande et interruption avec des tests ciblés ou de simulation. Le passage réel de la suite lourde relève de la validation de livraison.

## Réalisation et preuves

Les cinq pages ont été supprimées sans reprise de leur contenu. Les renvois actifs ont été corrigés ; le contrôle des noms runtime vise désormais TEST.md. La recette finale conserve les 29 commandes de contrôle en groupes commentés dans le second terminal. Dans le premier terminal : relever le SHA, reconstruire l’image, démarrer les fixtures, puis les arrêter avec Ctrl+C à la fin. Aucun script d’orchestration ni commande facultative.

- Syntaxe `bash -n` réussie ; 29 commandes comparées à la recette initiale.
- Sur la version antérieure, ensuite abandonnée : simulation avec Make et Docker substitués : réussite, port occupé, échec de démarrage, échec d’un contrôle avec poursuite et interruption SIGTERM ; verdict et nettoyage vérifiés.
- Test ciblé `test_runtime_names.py` : 1 test réussi. `make conventions-tests-docs` : 3 étapes réussies.
- Docker, Nuxt, les scénarios runtime réels et SonarQube n’ont pas été lancés. Les résultats simulés ne valident pas ces intégrations.

Le guide des demandes et des tâches a été renommé en [demandes-et-taches.md](../../docs/1.getting-started/demandes-et-taches.md). Les renvois actifs ont été actualisés ; ses commandes et son contenu restent inchangés.

## Verdict humain

Validation groupée explicite du 4 décembre 2026 : « ok tout est validé ».

```verdict-json
{
  "decision": "validé",
  "portee": "DEM-033, OPS-128 ; suite complète de livraison non exécutée",
  "contenu": {
    "type": "git",
    "valeur": "380ef451155d79f9898b8d350b16aad74f6185df"
  }
}
```

## Commits

- Réalisation examinée : `380ef451155d79f9898b8d350b16aad74f6185df`.
