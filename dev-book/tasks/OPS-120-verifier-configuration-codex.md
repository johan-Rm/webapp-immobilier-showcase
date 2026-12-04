# OPS-120 — Vérifier la configuration Codex du projet

- Demande : DEM-032
- Type : consolidation
- Couche : devops
- Session de création : `01a22d27-4c97-7b00-8804-fcf4c6af1b40`
- Branche : `demands/DEM-032-legacy-conventions`
- Worktree : `.`
- État : examen partiel ; suppression non justifiée, vérification humaine en attente.
- Chemins autorisés : .codex/config.toml ; documentation et tests associés si nécessaires.
- Dépendances : Aucune.

## Résultat et critères

Inventorier les usages du fichier, dont le comportement de la fenêtre des agents, et consigner les preuves. Supprimer le fichier seulement si l’absence de dépendance est démontrée ; sinon le conserver et documenter la limite. Ne pas considérer une absence de résultat comme preuve.

Exécuter les contrôles rapides adaptés dans le worktree et vérifier `TEST.md` si un test change. Les tests lourds et les services sont à lancer par l’humain. Consigner les preuves et limites avant présentation du changement.

## Réalisation et preuves

Le fichier du projet déclare une inclusion de contexte ; la recherche textuelle locale n’a pas identifié d’autre lecteur dans le dépôt. La session d’interview a constaté le chargement des instructions en CLI après retrait temporaire du fichier, sans établir le comportement de la fenêtre des agents ni celui d’éventuels outils externes.

La [référence officielle de configuration](https://learn.chatgpt.com/docs/config-file/config-reference) décrit la configuration Codex, mais la recherche effectuée ne démontre pas l’effet de cette inclusion dans la fenêtre des agents. Le fichier est donc conservé, conformément au cadrage : un usage inconnu ne prouve pas l’absence de dépendance. Aucune suppression ni validation fonctionnelle de l’interface n’est annoncée.

## Verdict humain

Aucun verdict humain.

## Commits

Aucun commit de tâche.
