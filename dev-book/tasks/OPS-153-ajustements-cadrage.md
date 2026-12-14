# OPS-153 — Reprendre séparément les ajustements de cadrage

- Demande : [DEM-044](../demand/DEM-044-consolidation-taches-vscode.md)
- Session de création : `945ee6dd-4fd8-4da0-9333-49977603c552`
- Conversation : `30ba8428-e939-42e9-8a3f-c3afe09c03d8`
- Couche : devops
- Branche : `demands/DEM-044-consolidation-taches-vscode`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-044-consolidation-taches-vscode`
- État : vérifiée et validée humainement
- Chemins autorisés : `.codex/config.toml`, `docs/1.getting-started/dev-book.md`
- Dépendances : aucune.

## Résultat et critères

- Reprendre uniquement les deux diffs préexistants convenus, dans un commit distinct des tâches VS Code et du script CI.
- Comparer le diff final au périmètre convenu ; vérifier la structure de la configuration, les références restantes et la cohérence du guide. Relever les résultats et toute référence absente.
- Hors périmètre : généralisation des consignes, modification des vérificateurs et reprise des fichiers du prototype.

## Réalisation et preuves

Reprise à l’identique des deux diffs du checkout principal, laissé intact :
retrait de la section `[context]` et indication de l’emplacement exact
des deux modèles dans le guide.

- Diff comparé aux deux diffs sources : aucune divergence ; `git diff --check` réussi.
- TOML valide : seul le bloc `context` a été retiré ; les références sont inchangées.
  Les 74 références projet et les deux modèles annoncés existent.
- `make conventions-tests-docs` : 4/4 étapes réussies, code 0.
  Deux références personnelles préexistantes restent absentes :
  `~/.codex/skills/references/agents-md.md` et
  `~/.codex/skills/references/tests-lourds.md`. Elles sont signalées à titre
  informatif par le contrôle et ne sont pas modifiées hors périmètre.

## Verdict humain

Validation interactive explicite du contenu OPS-153 : « Valider le dernier commit ». La vérification finale de DEM-044 reste distincte.

Verdict final explicite : « Valider », dans la [vérification de DEM-044](../demand/DEM-044-consolidation-taches-vscode.md#vérification-et-verdict-final). Le périmètre documentaire et TOML présenté est inchangé. Les deux références personnelles manquantes déjà signalées restent informatives.

## Commits

Commit examiné : `7ca4f5866665e0b6d378f686ff5a3738adf70696`.
