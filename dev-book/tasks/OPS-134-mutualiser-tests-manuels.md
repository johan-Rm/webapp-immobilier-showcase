# OPS-134 — Mutualiser les tests du parcours manuel

- Demande : [DEM-036](../demand/DEM-036-tests-longs.md)
- Session de création : `01a24054-c1b4-73e3-8bdf-0df31de23bd1`
- Couche : devops
- Branche : `demands/DEM-036-tests-longs`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-036-tests-longs`
- État : validée dans la recette globale ; gain comparatif non établi.
- Chemins autorisés : `Makefile`, `infra/make/Makefile.dev`, `webapp/scripts/quality/run.ts`, `webapp/scripts/quality/coverage.ts`, `webapp/scripts/quality/coverage.vitest.ts`, `webapp/scripts/quality/ci-plan.vitest.ts`, `codebase-integrity/commun/check_presentation.py`, `codebase-integrity/domaines/fiabilite-verifications/tests/test_check_presentation.py`, `dev-book/demand/DEM-036-tests-longs.md`, `dev-book/tasks/OPS-134-mutualiser-tests-manuels.md`.
- Dépendances : Aucune.

## Résultat et critères

Ajouter un point d’entrée pour le parcours manuel complet qui exécute une seule fois les suites unitaires et d’intégration Vitest Node avec couverture V8. Conserver le passage Bun et les autres étapes distinctes. Les commandes autonomes, leurs périmètres et les workflows CI ne changent pas.

- Comparer les inventaires de cas et les artefacts avant/après ; identifier les exclusions Node, Bun et navigateur. Prouver l’absence de second passage Node sans masquer de cas ni errer sur les compteurs.
- Vérifier les bilans et rapports attendus, notamment qu’un échec ou un rapport de couverture manquant ne devient pas un succès et que les chiffres de couverture restent informatifs.
- Documenter pour OPS-135 la commande retenue, ses prérequis, ses rapports et ses codes de sortie. Fournir des mesures avant/après à cible, base, ressources et fixtures comparables ; distinguer mesures et limites. Pas de garde temporelle bloquante en CI.
- Utiliser les contrôles ciblés du lanceur et du rapporteur selon les fichiers modifiés. Les comparaisons complètes d’exécution constituent une preuve séparée.

## Réalisation et preuves

La commande manuelle `make internal-tests-with-coverage GD_TARGET=showcase-immobilier` réutilise le plan de couverture : une exécution Vitest Node avec V8 pour chaque famille (unité et intégration), plus le passage unitaire Bun sans instrumentation. Les tests de composants Nuxt et de navigateur restent des parcours distincts ; ni les cibles autonomes ni les workflows GitHub ne sont modifiés.

Le bilan de la commande et son code de sortie figurent sous `webapp/.tmp/quality/console/`. En cas de succès, la couverture fournit `summary.json`, `unit.json` et `integration.json` sous `webapp/.tmp/quality/coverage/<cible>-<identifiant>/`. Les chiffres restent informatifs ; l’échec d’une suite ou l’absence de rapport d’une famille rendent la commande non réussie.

- Tests Vitest ciblés `coverage.vitest.ts` et `ci-plan.vitest.ts` : 73 réussis (9 et 64), après préparation Nuxt dans un conteneur éphémère. Le test simulé vérifie l’exécution unique par famille, le passage Bun autonome, les trois rapports, l’échec Bun et le rapport manquant.
- Tests Python de présentation `test_check_presentation.py` : 17 réussis.
- Prettier ciblé et `git diff --check` : réussis. CI et guide non modifiés par cette carte.
- Inventaires statiques sur Showcase : les sorties `--list` des trois commandes autonomes comparées avec le lanceur du HEAD et le lanceur modifié sont identiques (SHA-256 `92f40a3b912f05d33a5812886af256d56fc6388fe1cc5af929b7222520336290`). Le plan sélectionne 14 fichiers Vitest Node et un fichier Bun pour l’unité, et 25 fichiers Vitest Node pour l’intégration. Cela ne mesure ni les cas réellement exécutés ni la durée.

### Comparaison humaine restante

Depuis la racine du worktree, reconstruire une fois l’image avec `make checks-rebuild`, puis conserver les mêmes ressources, révision, cible et état des fixtures pour les deux parcours. Exécuter séquentiellement, sans inclure la reconstruction dans les temps, les trois cibles de référence `internal-tests-unit`, `internal-tests-integration` et `internal-tests-coverage` avec `GD_TARGET=showcase-immobilier`, puis la cible `internal-tests-with-coverage` avec la même valeur. Relever les bilans, les inventaires par famille et les trois artefacts de couverture. Comparer le temps cumulé des trois cibles au temps de la cible mutualisée ; établir séparément la durée de cette dernière pour le classement dans le guide.

Conformément à la règle AIDE des tests lourds, ces exécutions complètes ne sont pas lancées par l’agent. La parité réelle des tests et rapports, les durées comparables et le gain restent non établis.

## Verdict humain

Verdict explicite : « commit validé ». Empreinte SHA-256 du diff suivi présenté : `4c0484c79bfb696f125d9ba9300f36f988ca35127ab3e3803180d035d11db2af`. Ce verdict ne constitue ni une preuve d’exécution des suites complètes ni une validation finale de DEM-036.

```verdict-json
{
  "decision": "validé",
  "portee": "OPS-134 : autorisation explicite de committer le changement présenté. Parité réelle et durées des suites complètes non vérifiées.",
  "contenu": {
    "type": "sha256",
    "fichier": "webapp/scripts/quality/coverage.ts",
    "valeur": "73fdb8ae1f8b403112f3f702a8214913046bda05356a8567e125919794955969"
  }
}
```

## Commits

- `9d58b8f877495095d39f283ff274a0e31e349bed` (commit local retenu).


## Verdict global de la demande

Validation humaine explicite sur le HEAD testé `9cf150c401e2450995aec0b964f2360f042a2ef9`. Parcours mutualisé réussi en 74,1 s (146 tests Vitest unitaires, 7 Bun, 259 Vitest d’intégration). La parité exhaustive et le gain avant/après ne sont pas établis. Voir la [recette et le verdict structuré](../demand/DEM-036-tests-longs.md#vérification-et-verdict-global).
