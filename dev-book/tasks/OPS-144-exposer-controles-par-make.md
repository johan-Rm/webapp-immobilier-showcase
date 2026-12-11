# OPS-144 — Exposer le manuel et les domaines via Make sans lancer de test

- Demande : [DEM-040](../demand/DEM-040-organisation-controles.md)
- Type : consolidation
- Session de création : `e5a81b16-c7e2-4968-86fd-103cbebaed8d`
- Couche : devops
- Branche : `demands/DEM-040-organisation-controles`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-040-organisation-controles`
- État : prête
- Dépendances : [OPS-143](OPS-143-rendre-catalogue-controles.md) : catalogue disponible après le commit validé. [OPS-142](OPS-142-redistribuer-conventions-controles.md) : nécessaire à la vérification d’ensemble des domaines après migration des ancres.

## Chemins autorisés

- `Makefile`
- `infra/make/Makefile.ai-development-engineering`
- `codebase-integrity/domaines/fiabilite-verifications/scripts/check_runtime_names.py`
- `codebase-integrity/domaines/fiabilite-verifications/tests/test_runtime_names.py`
- `docs/3.application/ci-conventions-validation.md`
- `dev-book/demand/DEM-040-organisation-controles.md`
- `dev-book/tasks/OPS-144-exposer-controles-par-make.md`

## Résultat et critères

- Ajouter une cible `.PHONY` `codebase-integrity` : afficher le catalogue sans `VIEW` ; avec `VIEW=domains`, réutiliser l’inventaire existant et ses domaines sans convention. Conserver `make integrity-domains`. Signaler une valeur inconnue et sortir en échec.
- Faire renvoyer `make help` vers le manuel sans recopier la liste ni supprimer les aides d’exploitation distinctes. Les vues ne lancent ni suite, ni service, ni analyse Sonar et ne lisent pas les environnements privés.
- Adapter la garde runtime et écrire ou mettre à jour ses tests ciblés : un renvoi correct vers le catalogue passe ; un nom actif manquant ou un nom obsolète présent dans une référence active échoue. Maintenir les fichiers obligatoires et l’exclusion des historiques ; ne pas affaiblir la garde pour permettre le retrait de la liste imprimée.
- Conserver `TEST.md` comme recette avant livraison, sans en faire le manuel exhaustif.

## Réalisation et preuves

À produire : sorties et statuts de `make codebase-integrity`, `make codebase-integrity VIEW=domains`, `make codebase-integrity VIEW=inconnue`, `make integrity-domains` et `make help`. Vérifier la parité avec le registre et avec le catalogue, les tests ciblés de `test_runtime_names.py` et `make conventions-tests-docs`. Distinguer ces preuves de l’exécution des suites que le manuel recense.

Aucun contrôle ni changement d’implémentation à ce stade.

## Verdict humain

Aucun verdict humain.

## Commits

Aucun commit.
