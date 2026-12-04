# OPS-126 — Restaurer les deux profils d’agents

- Demande : [DEM-033](../demand/DEM-033-durabilite-documentaire.md)
- Type : consolidation
- Session de création : `1b8f98a5-ab61-4044-91db-cbf814f56502`
- Couche : devops
- Branche : `demands/DEM-033-durabilite-documentaire`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-033-durabilite-documentaire`
- État : validée par l’humain ; livraison en attente
- Chemins autorisés : `.github/agents/consolidation.agent.md`, `.github/agents/development.agent.md`.
- Dépendances : Aucune

## Résultat et critères

Rétablir exactement les deux blobs de la sauvegarde `2494cb166904ed8fd7e45d2bd422f7de5d793ce8`. Ne pas appliquer l’ensemble du stash ni modifier sa référence. Ne modifier aucun skill. Comparer les deux fichiers à l’objet Git et vérifier le périmètre du diff et la conservation de la sauvegarde.

## Réalisation et preuves

Les deux profils ont été restaurés depuis `2494cb166904ed8fd7e45d2bd422f7de5d793ce8` sans modifier l’index ni la sauvegarde. Le profil de consolidation redevient un profil de revue en lecture seule ; le profil de développement retrouve ses consignes d’analyse et d’implémentation dans le périmètre autorisé.

- `git diff --exit-code <objet> -- <les deux profils>` : aucune différence avec la sauvegarde.
- Blobs vérifiés : `4058a34395f33fd1f7abd04068318564152e34a9` (consolidation) et `82da488c79b5be02322f826f89a5a3a8bb180c7c` (développement).
- `git diff --check` : réussi ; seuls les deux profils diffèrent parmi les fichiers suivis. La demande et les quatre cartes préexistantes sont destinées au premier commit de tâche.
- `git stash list` : sauvegarde toujours présente. Le comportement des profils dans VS Code n’a pas été testé.

## Verdict humain

Validation groupée explicite du 4 décembre 2026 : « ok tout est validé ».

```verdict-json
{
  "decision": "validé",
  "portee": "DEM-033, OPS-126 ; suite complète de livraison non exécutée",
  "contenu": {
    "type": "git",
    "valeur": "5adac7ddf135455097352c1741f9edb66526d288"
  }
}
```

## Commits

- Réalisation examinée : `5adac7ddf135455097352c1741f9edb66526d288`.
