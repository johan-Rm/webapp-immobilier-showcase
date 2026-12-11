# OPS-143 — Rendre le catalogue des contrôles à partir de métadonnées uniques

- Demande : [DEM-040](../demand/DEM-040-organisation-controles.md)
- Type : consolidation
- Session de création : `e5a81b16-c7e2-4968-86fd-103cbebaed8d`
- Couche : devops
- Branche : `demands/DEM-040-organisation-controles`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-040-organisation-controles`
- État : prête
- Dépendances : Aucune.

## Chemins autorisés

- `codebase-integrity/commun/check_presentation.py`
- `codebase-integrity/commun/check_catalog.py`
- `codebase-integrity/domaines/fiabilite-verifications/tests/test_check_presentation.py`
- `codebase-integrity/domaines/fiabilite-verifications/tests/test_check_catalog.py`
- `dev-book/demand/DEM-040-organisation-controles.md`
- `dev-book/tasks/OPS-143-rendre-catalogue-controles.md`

## Résultat et critères

- Produire une vue consultative alimentée par les métadonnées réutilisées par le bandeau. Afficher les familles, une courte description par commande, les cibles et prérequis applicables, et le statut du contrôle.
- Afficher une seule fois les 34 commandes canoniques et présenter `dev-playwright` distinctement. Identifier les diagnostics et préparations à part ; ne pas présenter les alias ou cibles privées comme des tests. Distinguer Sonar de sa prévisualisation, et signaler que la mutation étendue et la charge SaaS n’exécutent aucun test.
- Rendre le catalogue sans lancer de test ou de conteneur, sans réseau ni lecture d’environnement privé. Ne changer ni les recettes ni le comportement des contrôles existants. Un module de rendu séparé est possible sans dupliquer les métadonnées.
- Écrire les tests du catalogue et adapter ceux du bandeau si nécessaire : inventaire conforme, cible canonique manquante ou dupliquée, alias présenté à tort, distinction Sonar/prévisualisation et statut inactif. Les scénarios du catalogue ne doivent pas exécuter les suites qu’ils décrivent.

## Réalisation et preuves

À produire : exemple de rendu, concordance avec les déclarations Make et résultats ciblés des tests Python du catalogue et de la présentation. Le manuel décrit les contrôles ; il ne valide pas leur exécution.

Aucun contrôle ni changement d’implémentation à ce stade.

## Verdict humain

Aucun verdict humain.

## Commits

Aucun commit.
