# OPS-146 — Rendre lisibles les sorties des tests documentaires et AIDE

- Demande : [DEM-041](../demand/DEM-041-consolidation-sorties-tests.md)
- Type : consolidation
- Session de création : `825ad2d2-95f0-4bc0-99da-231b9ab5534e`
- Couche : devops
- Branche : `demands/DEM-041-consolidation-sorties-tests`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-041-consolidation-sorties-tests`
- État : prête
- Dépendances : [OPS-145](OPS-145-presentation-commune.md)

## Chemins autorisés

- `infra/make/Makefile.ai-development-engineering`
- `infra/tests/`
- `codebase-integrity/domaines/fiabilite-verifications/scripts/check_docs.py`
- `codebase-integrity/domaines/fiabilite-verifications/tests/test_docs.py`
- `dev-book/demand/DEM-041-consolidation-sorties-tests.md`
- `dev-book/tasks/OPS-146-sorties-tests-documentaires-aide.md`

## Résultat et critères

- Raccorder les tests de gestion des demandes et les conventions documentaires au contrat de présentation : groupes lisibles et totaux réels lorsqu’ils sont fournis, notamment par Python, Vitest ou Bun.
- Ne pas assimiler un script à un cas unitaire, compter les exemptions comme avertissements, ni changer les règles documentaires. Reconstituer les effets attendus du pilote, dont le contenu exact n’a pas pu être lu.

## Réalisation et preuves

À produire : Sorties verbeuses des cibles AIDE et `make conventions-tests-docs` ; comparer les totaux fournis et les statuts à ceux des suites sous-jacentes.

## Verdict humain

Aucun verdict humain.

## Commits

Aucun commit.
