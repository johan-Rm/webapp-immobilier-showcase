# OPS-148 — Documenter et verrouiller le contrat de restitution

- Demande : [DEM-041](../demand/DEM-041-consolidation-sorties-tests.md)
- Type : consolidation
- Session de création : `825ad2d2-95f0-4bc0-99da-231b9ab5534e`
- Couche : devops
- Branche : `demands/DEM-041-consolidation-sorties-tests`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-041-consolidation-sorties-tests`
- État : validée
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

- Contrat et exceptions centralisés dans les conventions infra ; renvoi dans la référence CI et variante `VERBOSE=1` dans la recette existante.
- Présentation Python : 18/18 (dont totaux natifs, absence de total, succès, avertissement seul, erreur et avertissement, exemption, sortie sans ANSI).
- Vitest : 17/17 sur les CLI frontend et SOLID ; 3/3 sur Source Quality ; les 9 cas Architecture existants réussissent et le nouveau cas ciblé réussit après normalisation dans le test seulement du chemin temporaire du tsconfig. Les tests comparent les codes et rapports hors affichage. Les suites Webapp ciblées utilisent les dépendances disponibles localement et le cache Bun ; projet Nuxt non exécuté.
- `make conventions-tests-docs VERBOSE=1` : 4/4 ; deux références globales préexistantes non disponibles restent signalées à titre informatif.
- Recette manuelle Docker/navigateur et CI/CD complète non exécutées. Le verdict humain reste distinct des contrôles automatisés.

## Verdict humain

Diff OPS-148 explicitement validé par l’humain le 12 décembre 2026 ; accord recueilli avant le commit local.

Verdict d’ensemble du 12 décembre 2026 : « validé ». OPS-148 est couverte par la validation de DEM-041 sur `cc8012c201c053981ce12213a79ac297b90ab2ea`, au commit de réalisation `7b2656f0a2be4fe4ebf6557c37fdebb21f898237` (message corrigé uniquement, arbre identique au SHA validé). Les preuves par version figurent dans la demande.

## Commits

Commit initial : celui qui documente et verrouille le contrat validé (`test(OPS-148)`).
