# OPS-157 — Afficher les actions restantes dans le chat

- Demande : [DEM-046](../demand/DEM-046-previsualisations-locales.md)
- Couche : devops
- Branche : `demands/DEM-046-previsualisations-locales`
- État : implémentée et validée pour le commit local.
- Dépendances : aucune.

## Résultat et critères

Le [hook UserPromptSubmit](../../.codex/hooks.json) conserve la consigne de lecture des références et identifie la demande depuis la branche et sa fiche. Il demande d’ouvrir la réponse par une à trois actions restantes, entre deux lignes de 24 tirets longs espacés. Sans fiche de demande ou action restante, aucun récapitulatif n’est attendu.

## Réalisation et preuves

Sortie du hook vérifiée sur la branche DEM-046 et sur une branche hors demande. Le format a été validé dans le chat sur un exemple fictif ; le rendu automatique après rechargement du hook reste à vérifier.
