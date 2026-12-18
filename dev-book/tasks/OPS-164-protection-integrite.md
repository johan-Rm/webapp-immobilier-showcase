# OPS-164 — Réserver les chemins protégés aux consolidations

- Demande : [DEM-049](../demand/DEM-049-protection-integrite.md)
- Type : consolidation
- Session de création : `01a287ca-d58d-75e3-8ec7-e963d170bbbd`
- Couche : devops
- Branche : `demands/DEM-049-protection-integrite`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-049-protection-integrite`
- Dépendances : aucune
- État : diff approuvé par l’humain le 18 décembre 2026, commit `0deccb0576aae40588ad03ff9c7430eff5eb1ae0`. CI GitHub en attente.

## Résultat et critères

Appliquer les [critères de la demande](../demand/DEM-049-protection-integrite.md#critères-observables) dans construction-livraison, Make et le workflow AIDE. Documenter la commande dans TEST.md, le guide CI et la convention du dev-book. Hors périmètre : application, promotions et protections GitHub distantes.

## Contrôles et preuves

- Base synchronisée à fbd59b63, aucun écart initial. Git, Python 3 et Make disponibles ; aucun service applicatif nécessaire.
- En CI, internal-tests-verifiers découvre test_integrity_protection.py : dépôts temporaires, chemins protégés ou voisins, métadonnées et erreurs Git.
- Vérifier sur la PR le message d’amorçage puis, après intégration, le verdict de la base. La déclaration reste modifiable par la contribution.
- Suite automatisée non exécutée localement. Essai isolé DEM-050 : changement ordinaire autorisé (code 0), ajout protégé refusé pour une demande de développement (code 1).
- Essai manuel rapporté avant enrichissement de la sortie : code 0, aucun chemin protégé dans les commits. Ce résultat ne vérifie pas les autorisations.
- Amélioration validée : détailler la comparaison et justifier le verdict avec VERBOSE=1. Scénarios ajoutés pour diff vide, autorisation, refus et mode concis ; sortie observée lors de l’essai isolé.
