# OPS-158 — Restituer le résultat dans le terminal et le résumé GitHub

- Demande : [DEM-045](../demand/DEM-045-verdict-sonarqube.md)
- Type : consolidation
- Session de création : `01a27869-df93-7e03-a1bd-5b9544d64e90`
- Couche : devops
- Branche : `demands/DEM-045-verdict-sonarqube`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-045-verdict-sonarqube`
- Session de réalisation : `01a27866-ab0d-7d00-8a4f-3c0a3e563d35`
- État : validée
- Dépendances : OPS-157 : contrat du résultat distant. Commit local `b5213bc1`.

## Chemins autorisés

- `webapp/scripts/quality/sonar_run.py`
- `webapp/scripts/quality/sonar_summary.py`
- `.github/workflows/sonarqube.yml`
- `codebase-integrity/domaines/fiabilite-verifications/tests/test_sonar_run.py`
- `codebase-integrity/domaines/fiabilite-verifications/tests/test_sonar_summary.py`

## Résultat et critères

Rendre les trois états (soumission, traitement, Gate), les trois notes du nouveau code, le taux de points sensibles examinés, les catégories d’avertissement et le lien adapté à la branche ou PR. Distinguer absence de mesure et valeur nulle. Résumer aussi les exclusions et indisponibilités sans journal brut, secret ni contenu actif injecté. Préserver les erreurs locales avant soumission, le caractère informatif du résultat distant, les déclencheurs et les restrictions forks et Dependabot.

Exclusions : pas de changement des seuils, des protections GitHub, des règles de fusion ni du périmètre analysé. Ne pas modifier les autres contrôles.

## Réalisation et preuves

Le lanceur sépare le statut de soumission du texte et partage un rendu terminal et GitHub. Les avertissements sont comptés sans publier leur contenu. Le workflow résume aussi les six cas sans analyse, sans changer les permissions.

Vérification hors réseau réussie (37 tests, dont Bubblewrap) : `python3 -m unittest discover -s codebase-integrity/domaines/fiabilite-verifications/tests -p 'test_sonar*.py'`. Les régressions de l’outil sont bloquantes, pas le verdict distant.

Parité simulée pour succès, refus du Gate, accès refusé, échec et délai. Exemples expurgés : « Quality Gate : ERROR (informatif) », « Points sensibles examinés : 0 % », « Fiabilité : indisponible ». Liens branche et PR distincts. YAML chargé avec PyYAML, blocs vérifiés par `bash -n`, bloc PR exclue exécuté avec résumé temporaire. Pas de service réel ni de rendu GitHub vérifié. TEST.md consulté : recette prévue dans OPS-159.

Consigner les changements, résultats et limites dans cette carte. Vérifier les commandes de [TEST.md](../../TEST.md) pour tout test modifié ; synchronisation du [guide Sonar](../../docs/3.application/sonarqube-cloud.md) et de la recette portée par OPS-159.

## Verdict humain

Validation humaine explicite : « validé » (15 décembre 2026).

## Commits

Commit local autorisé ; référence dans la demande.

Validation globale du 15 décembre 2026 : « validé, c'est good » pour `085f821a`. Voir le [bilan de vérification](../demand/DEM-045-verdict-sonarqube.md#vérification-et-livraison).
