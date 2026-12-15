# OPS-157 — Afficher toutes les tâches de la demande dans le chat

- Demande : [DEM-046](../demand/DEM-046-previsualisations-locales.md)
- Couche : devops
- Branche : `demands/DEM-046-previsualisations-locales`
- État : implémentée et validée pour le commit local.
- Dépendances : aucune.

## Résultat et critères

Le [hook UserPromptSubmit](../../.codex/hooks.json) conserve la consigne de lecture des références et identifie la demande à partir de la branche ou, si Git est inaccessible, du nom du worktree. Il vérifie que la fiche correspondante existe. Il demande d’ouvrir la réponse par un seul bloc de texte contenant le titre de la demande juste au-dessus du premier séparateur, puis toutes ses tâches dans l’ordre de la matrice, y compris celles déjà terminées, sans limite de nombre.

Chaque tâche est présentée sur une puce, avec un intitulé en français courant, un verbe d’action et un résultat concret. La liste est placée entre deux lignes de 24 tirets longs espacés. Elle n’affiche ni SHA, ni identifiant de carte, ni préfixe Git et n’ajoute aucune tâche hors de la matrice. Sans fiche de demande ou si la matrice ne contient aucune tâche, aucun récapitulatif n’est attendu.

## Réalisation et preuves

En environnement restreint, le hook reconnaît DEM-046 depuis la racine et un sous-dossier, sans afficher de récapitulatif hors dépôt. Sortie du hook vérifiée sur la branche DEM-046 et sur une branche hors demande. Le format a été validé dans le chat sur un exemple fictif ; le rendu automatique après rechargement du hook reste à vérifier.
