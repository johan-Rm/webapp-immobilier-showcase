# OPS-158 — Restituer le résultat dans le terminal et le résumé GitHub

- Demande : [DEM-045](../demand/DEM-045-verdict-sonarqube.md)
- Type : consolidation
- Session de création : `01a27869-df93-7e03-a1bd-5b9544d64e90`
- Couche : devops
- Branche : `demands/DEM-045-verdict-sonarqube`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-045-verdict-sonarqube`
- État : prête
- Dépendances : OPS-157 : contrat du résultat distant. Aucun SHA de réalisation à ce stade.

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

Non réalisée. Vérification hors réseau prévue : `python3 -m unittest discover -s codebase-integrity/domaines/fiabilite-verifications/tests -p 'test_sonar*.py'`. Les régressions de l’outil sont bloquantes, pas le verdict distant.

Comparer terminal et résumé GitHub simulé pour succès, refus, données manquantes, délai et PR exclue. Vérifier les codes de sortie, le traitement de texte sensible et les liens ; conserver des exemples expurgés.

Consigner les changements, résultats et limites dans cette carte. Vérifier les commandes de [TEST.md](../../TEST.md) pour tout test modifié ; synchronisation du [guide Sonar](../../docs/3.application/sonarqube-cloud.md) et de la recette portée par OPS-159.

## Verdict humain

Aucun verdict humain.

## Commits

Aucun commit de tâche.
