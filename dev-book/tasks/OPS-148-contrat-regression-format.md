# OPS-148 — Documenter et verrouiller le contrat de restitution

- Demande : [DEM-041](../demand/DEM-041-consolidation-sorties-tests.md)
- Type : consolidation
- Session de création : `825ad2d2-95f0-4bc0-99da-231b9ab5534e`
- Couche : devops
- Branche : `demands/DEM-041-consolidation-sorties-tests`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-041-consolidation-sorties-tests`
- État : prête
- Dépendances : [OPS-146](OPS-146-sorties-tests-documentaires-aide.md), [OPS-147](OPS-147-diagnostics-conventions-qualite.md)

## Chemins autorisés

- `docs/10.conventions-techniques/infra/README.md`
- `docs/3.application/ci-conventions-validation.md`
- `codebase-integrity/domaines/fiabilite-verifications/tests/test_check_presentation.py`
- `codebase-integrity/domaines/qualite-code/tests/verify-frontend-cli.vitest.ts`
- `codebase-integrity/domaines/qualite-code/tests/verify-solid.vitest.ts`
- `webapp/scripts/quality/architecture.vitest.ts`
- `webapp/scripts/quality/source-quality.vitest.ts`
- `TEST.md`
- `dev-book/demand/DEM-041-consolidation-sorties-tests.md`
- `dev-book/tasks/OPS-148-contrat-regression-format.md`

## Résultat et critères

- Documenter le format à la source des conventions d’exécution des contrôles, avec les exceptions confirmées ; ne pas recréer le README Codebase Integrity supprimé.
- Adapter les tests de régression existants : conforme, avertissement seul, erreur et avertissement simultanés, exemption, total absent et absence de couleur. Un écart de format échoue aux tests, pas un avertissement métier en tant que tel.
- Préserver la parité des rapports et des codes. Vérifier les commandes manuelles existantes et ajuster la recette uniquement si nécessaire.

## Réalisation et preuves

À produire : Résultats des tests ciblés de présentation et de producteurs ; recette `VERBOSE=1` et verdict humain distincts.

## Verdict humain

Aucun verdict humain.

## Commits

Aucun commit.
