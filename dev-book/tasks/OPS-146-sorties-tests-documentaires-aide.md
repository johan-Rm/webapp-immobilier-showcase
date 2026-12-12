# OPS-146 — Rendre lisibles les sorties des tests documentaires et AIDE

- Demande : [DEM-041](../demand/DEM-041-consolidation-sorties-tests.md)
- Type : consolidation
- Session de création : `825ad2d2-95f0-4bc0-99da-231b9ab5534e`
- Couche : devops
- Branche : `demands/DEM-041-consolidation-sorties-tests`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-041-consolidation-sorties-tests`
- État : validée
- Dépendances : [OPS-145](OPS-145-presentation-commune.md)

## Chemins autorisés

- `infra/make/Makefile.ai-development-engineering`
- `infra/make/Makefile.dev`
- `codebase-integrity/commun/run_aide_checks.py`
- `codebase-integrity/commun/run_check_output.py`
- `codebase-integrity/commun/check_presentation.py` (reconnaissance des totaux natifs)
- `dev-book/demand/DEM-041-consolidation-sorties-tests.md`
- `dev-book/tasks/OPS-146-sorties-tests-documentaires-aide.md`

## Résultat et critères

- Raccorder les tests de gestion des demandes et les conventions documentaires au contrat de présentation : groupes lisibles et totaux réels lorsqu’ils sont fournis, notamment par Python, Vitest ou Bun.
- Ne pas assimiler un script à un cas unitaire, compter les exemptions comme avertissements, ni changer les règles documentaires. Reconstituer les effets attendus du pilote, dont le contenu exact n’a pas pu être lu.

## Réalisation et preuves

- Les recettes des tests de gestion des demandes nomment les trois suites et activent le détail natif de Python en mode verbeux. Les conventions documentaires nomment chaque étape et affichent ses diagnostics complets en mode verbeux.
- Le lanceur des vérificateurs nomme les groupes Python, Vitest et Bun. Le présentateur reconnaît les totaux des lignes natives de Vitest et de Bun sans les remplacer. Les commandes sous-jacentes, les exemptions et les règles documentaires sont inchangées.
- `make internal-tests-demand-management VERBOSE=1` : réussi ; Python annonce 9, 14 et 11 tests dans les trois groupes.
- `make conventions-tests-docs VERBOSE=1` : réussi ; 4 étapes sur 4, aucun total de cas unitaires attribué aux scripts documentaires.
- `GITHUB_ACTIONS=true make internal-tests-verifiers VERBOSE=1` : le bilan du présentateur enregistre le code 0 ; Python (138), Vitest (85) et Bun (37) annoncent leurs totaux natifs. Contrôle local via la voie CI, avec les dépendances verrouillées disponibles localement ; voie Docker non contrôlée.
- Tests existants de la présentation : 17 réussis ; `git diff --check` sans anomalie.

## Verdict humain

Diff OPS-146 explicitement validé par l’humain le 11 décembre 2026 ; accord recueilli avant le commit local.

Verdict d’ensemble du 12 décembre 2026 : « validé ». OPS-146 est couverte par la validation de DEM-041 sur `cc8012c201c053981ce12213a79ac297b90ab2ea`, au commit de réalisation `459667d7108b51d39dc5a0b61205e43534afaba4`. Les preuves par version figurent dans la demande.

## Commits

Commit initial : celui qui introduit les sorties documentaires et AIDE validées (`refactor(OPS-146)`).
