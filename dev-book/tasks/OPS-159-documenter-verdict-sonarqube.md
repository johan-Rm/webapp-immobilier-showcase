# OPS-159 — Aligner le guide et le catalogue des contrôles

- Demande : [DEM-045](../demand/DEM-045-verdict-sonarqube.md)
- Type : consolidation
- Session de création : `01a27869-df93-7e03-a1bd-5b9544d64e90`
- Couche : devops
- Branche : `demands/DEM-045-verdict-sonarqube`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-045-verdict-sonarqube`
- Session de réalisation : `01a27866-ab0d-7d00-8a4f-3c0a3e563d35`
- État : validée
- Dépendances : OPS-158 : restitution stabilisée. Commit local `085f821a`.

## Chemins autorisés

- `docs/3.application/sonarqube-cloud.md`
- `codebase-integrity/commun/check_presentation.py`
- `codebase-integrity/domaines/fiabilite-verifications/tests/test_check_catalog.py`
- `TEST.md`

## Résultat et critères

Documenter les états, délais, conditions absentes, limites des droits et distinction entre tests bloquants et verdict informatif. Distinguer aperçu local et analyse distante dans le catalogue. Vérifier les commandes manuelles de TEST.md et ne changer cette recette que si nécessaire.

Exclusions : pas de changement des seuils, des protections GitHub, des règles de fusion ni du périmètre analysé. Ne pas modifier les autres contrôles.

## Réalisation et preuves

Guide et catalogue alignés sur le suivi borné et le verdict informatif. Commandes facultatives commentées dans TEST.md pour éviter un envoi involontaire. Vérification hors réseau réussie (5 tests) : `python3 -m unittest codebase-integrity/domaines/fiabilite-verifications/tests/test_check_catalog.py`. Les régressions de l’outil sont bloquantes, pas le verdict distant.

`make codebase-integrity` relancé hors bac à sable pour accéder aux métadonnées Git : aperçu local et service distant distincts, sans analyse. Délai et verdict cohérents avec le guide. Aucun test distant ni validation GitHub.

Consigner les changements, résultats et limites dans cette carte. Vérifier les commandes de [TEST.md](../../TEST.md) pour tout test modifié ; synchronisation du [guide Sonar](../../docs/3.application/sonarqube-cloud.md) et de la recette portée par OPS-159.

## Verdict humain

Validation humaine explicite : « validé » (15 décembre 2026).

## Commits

Commit initial : `f98c0576`.

## Correctif après vérification — recette

La validation initiale concerne uniquement `f98c0576`. Le nouveau cadrage remplace le choix de commenter les commandes. Dans [TEST.md](../../TEST.md), regrouper les contrôles selon les quatre familles Make, distinguer outils locaux et distants, activer l’analyse sans rendre son verdict bloquant et actualiser les renvois. Vérifier la syntaxe Bash et comparer les commandes actives à la version initiale. Aucun changement des lanceurs.

Contrôles du correctif : deux blocs validés par `bash -n` ; comparaison Python des commandes actives et de leurs préfixes : 28 commandes dans le terminal 2, quatre familles, seule l’analyse distante ajoutée, aucune commande perdue ou doublée. `git diff --check` conforme. Pas de scan réel ni de suite complète. Validation humaine du correctif : « parfait, validé ».

Validation globale du 15 décembre 2026 : « validé, c'est good » pour `f98c0576` et `b035767c`. Voir le [bilan de vérification](../demand/DEM-045-verdict-sonarqube.md#vérification-et-livraison).
