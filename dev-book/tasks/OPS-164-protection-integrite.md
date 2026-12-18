# OPS-164 — Réserver les chemins protégés aux consolidations

- Demande : [DEM-049](../demand/DEM-049-protection-integrite.md)
- Type : consolidation
- Session de création : `01a287ca-d58d-75e3-8ec7-e963d170bbbd`
- Couche : devops
- Branche : `demands/DEM-049-protection-integrite`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-049-protection-integrite`
- Dépendances : aucune
- État : en attente de revue humaine du diff.

## Résultat et critères

Appliquer les [critères de la demande](../demand/DEM-049-protection-integrite.md#critères-observables) dans construction-livraison, Make et le workflow AIDE. Documenter la commande dans TEST.md, le guide CI et la convention du dev-book. Hors périmètre : application, promotions et protections GitHub distantes.

## Contrôles et preuves

- Base synchronisée à fbd59b63, aucun écart initial. Git, Python 3 et Make disponibles ; aucun service applicatif nécessaire.
- En CI, internal-tests-verifiers découvre test_integrity_protection.py : dépôts temporaires, chemins protégés ou voisins, métadonnées et erreurs Git.
- Vérifier sur la PR le message d’amorçage puis, après intégration, le verdict de la base. La déclaration reste modifiable par la contribution.
- Aucun test automatisé exécuté localement. CI et verdict humain en attente.
- Essai manuel rapporté avant enrichissement de la sortie : code 0, aucun chemin protégé dans les commits. Ce résultat ne vérifie pas les autorisations.
- Amélioration validée : détailler la comparaison et justifier le verdict avec VERBOSE=1. Scénarios ajoutés pour diff vide, autorisation, refus et mode concis ; nouvelle sortie à vérifier.
