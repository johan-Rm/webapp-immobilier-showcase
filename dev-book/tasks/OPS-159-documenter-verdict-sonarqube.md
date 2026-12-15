# OPS-159 — Aligner le guide et le catalogue des contrôles

- Demande : [DEM-045](../demand/DEM-045-verdict-sonarqube.md)
- Type : consolidation
- Session de création : `01a27869-df93-7e03-a1bd-5b9544d64e90`
- Couche : devops
- Branche : `demands/DEM-045-verdict-sonarqube`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-045-verdict-sonarqube`
- État : prête
- Dépendances : OPS-158 : restitution stabilisée. Aucun SHA de réalisation à ce stade.

## Chemins autorisés

- `docs/3.application/sonarqube-cloud.md`
- `codebase-integrity/commun/check_presentation.py`
- `codebase-integrity/domaines/fiabilite-verifications/tests/test_check_catalog.py`
- `TEST.md`

## Résultat et critères

Documenter les états, délais, conditions absentes, limites des droits et distinction entre tests bloquants et verdict informatif. Distinguer aperçu local et analyse distante dans le catalogue. Vérifier les commandes manuelles de TEST.md et ne changer cette recette que si nécessaire.

Exclusions : pas de changement des seuils, des protections GitHub, des règles de fusion ni du périmètre analysé. Ne pas modifier les autres contrôles.

## Réalisation et preuves

Non réalisée. Vérification hors réseau prévue : `python3 -m unittest codebase-integrity/domaines/fiabilite-verifications/tests/test_check_catalog.py`. Les régressions de l’outil sont bloquantes, pas le verdict distant.

Comparer le guide et la sortie de make codebase-integrity ; vérifier que le catalogue ne lance aucune analyse, et conserver les résultats du test de catalogue.

Consigner les changements, résultats et limites dans cette carte. Vérifier les commandes de [TEST.md](../../TEST.md) pour tout test modifié ; synchronisation du [guide Sonar](../../docs/3.application/sonarqube-cloud.md) et de la recette portée par OPS-159.

## Verdict humain

Aucun verdict humain.

## Commits

Aucun commit de tâche.
