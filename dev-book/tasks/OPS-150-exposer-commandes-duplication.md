# OPS-150 — Exposer et documenter les trois commandes Make

- Demande : [DEM-042](../demand/DEM-042-duplication-webapp.md)
- Type : consolidation
- Session de création : `8a587759-f0ff-4f58-a773-d2e8236c83cb`
- Couche : devops
- Branche : `demands/DEM-042-duplication-webapp`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-042-duplication-webapp`
- État : implémentée, accord humain sur le diff
- Dépendances : [OPS-149](OPS-149-cibler-corpus-duplication.md) — modes et résultats disponibles avant intégration Make.

## Chemins autorisés

- `infra/make/Makefile.dev`
- `webapp/scripts/quality/source-quality.ts` (rendu des signalements ciblés uniquement)
- `codebase-integrity/commun/check_presentation.py`
- `codebase-integrity/commun/check_catalog.py`
- `codebase-integrity/domaines/fiabilite-verifications/tests/test_check_presentation.py`
- `codebase-integrity/domaines/fiabilite-verifications/tests/test_check_catalog.py`
- `codebase-integrity/domaines/fiabilite-verifications/scripts/check_runtime_names.py`
- `codebase-integrity/domaines/fiabilite-verifications/tests/test_runtime_names.py`
- `codebase-integrity/conventions.json`
- `TEST.md`
- `docs/10.conventions-techniques/webapp/README.md`
- `dev-book/demand/DEM-042-duplication-webapp.md`
- `dev-book/tasks/OPS-150-exposer-commandes-duplication.md`

## Résultat et critères

- Publier exactement les trois cibles Make confirmées, sans `GD_TARGET`, sans commande globale et sans alias pour `conventions-tests-duplicates`.
- Avec `VERBOSE=1`, afficher chaque paire avec ses deux chemins et lignes ; conserver le rapport machine et la présentation commune. Ne rendre aucun signalement bloquant. Reprendre le contrat de DEM-041 si déjà disponible, sans étendre cette demande à sa réintégration.
- Aligner le manuel consultatif `make codebase-integrity`, les références actives du registre, la convention de revue des duplications et la recette de `TEST.md`. Préserver l'explication du mode historique CI, les historiques et les workflows.

## Réalisation et preuves attendues

- Vérifier les tests ciblés du catalogue, de la garde des noms et de la présentation ; vérifier que le manuel liste les trois entrées sans lancer de test et que l'ancien nom ne figure plus parmi les entrées actives.
- Consigner la preuve des sorties console et du rapport. Faire vérifier par l'humain les trois commandes avec `VERBOSE=1` sur les vraies sources ; ne pas assimiler cette recette à un résultat acquis.

## Réalisation et preuves observées

- Trois cibles publiques Make et trois entrées du catalogue ; ancienne cible refusée par Make, sans alias ni agrégat. Les entrées ciblées ignorent cible et profil ; workflows CI et commande Bun historique inchangés.
- Image de vérification propre au worktree construite avec `make checks-prepare VERBOSE=1`. Trois exécutions réelles avec `VERBOSE=1 GD_TARGET=invalid PROFILE=mobile` : codes 0, respectivement 0, 63 et 91 signalements, aucun bloquant. Les sorties détaillées comportent 63 et 91 lignes de paires ; les trois `summary.json` concordent (composables `ZCJI8H`, logique `eSJRcA`, templates `KW2cJ0`).
- Tests Python de catalogue et présentation : 30 succès ; garde des noms : 7 succès. Vérification du registre et `make conventions-tests-docs` réussis ; deux références globales de skills absentes signalées à titre informatif. `git diff --check` réussi.
- Ni recette humaine ni CI GitHub exécutées à ce stade. Le manuel local a été vérifié ; le contenu exact de la PR #38 n’a pas été vérifié.

## Verdict et commits

Verdict humain « validé » sur le lot OPS-150 présenté, autorisant son commit initial uniquement ; ne vaut pas validation finale de DEM-042.

Après présentation du rebase, l’humain a demandé explicitement « envoi la pr » pour la version `cd5446e18f32a5d028eca55fdd9095bf93e77701` (OPS-149 `ca430609`, OPS-150 `cd5446e1`). Cette décision autorise la publication vers `develop` ; elle ne constitue pas une attestation d’exécution humaine de la recette.
