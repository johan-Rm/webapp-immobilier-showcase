# DEM-030 — Rendre indicatif le seuil de propriétés retournées par un composable

- Type : consolidation
- Identifiant réservé localement : DEM-030 ; références Git locales, brouillons et worktrees accessibles examinés sans fetch le 2026-11-28.
- Session de création : 01a22261-ff6c-7923-bbca-50d0dac5f777.
- État : demande complète validée humainement ; livraison non engagée.
- Confirmation humaine : « confirmé », après restitution du périmètre et des critères.

## Constat

Le contrôle SOLID bloque actuellement les dépassements certains de huit propriétés retournées. Ce nombre est un signal de revue : il ne démontre pas à lui seul un défaut de conception. Le cas déclencheur est `useDashboardSave`, avec neuf propriétés liées à la sauvegarde. Quatre dépassements bénéficient d'exceptions temporaires dans les paramètres du contrôle.

## Résultat attendu

Conserver le comptage et le seuil de huit propriétés. Au-delà, produire un avertissement non bloquant visible dans les résultats ; la cohésion des responsabilités, la lisibilité de l'API et les usages réels sont à examiner humainement. Le seul nombre ne doit imposer ni découpage ni suppression.

Supprimer les quatre exceptions propres à cette règle et leur mécanisme devenu inutile ; les quatre cas sont signalés comme les autres dépassements. Adapter la convention, le contrôle, ses tests et sa documentation. Préserver le contrat existant des erreurs techniques du contrôle.

## Limites et critères à examiner

- Huit propriétés certaines ne déclenchent pas ce signal ; neuf ou plus produisent un avertissement sans échec causé par ce dépassement.
- Les dépassements restent visibles dans les résultats du contrôle, y compris pour les quatre cas précédemment exemptés ; vérifier les formats et sorties concernés.
- Une erreur technique conserve son caractère bloquant ; un comptage incertain reste explicitement signalé selon son contrat existant.
- Les tests couvrent le seuil, la visibilité et le code de sortie, ainsi que la suppression des exceptions ; la documentation correspond au comportement observé.
- Le cadrage de DEM-012, qui prévoyait la résolution des quatre dépassements sous le seuil bloquant, sera réexaminé séparément. Les défauts fonctionnels de `useDashboardSave` sont hors périmètre.

## Questions pour l'analyse

Identifier les sources de convention, les sorties et consommateurs du contrôle, les tests et les conséquences exactes du retrait des exceptions. Déterminer les changements nécessaires sans modifier les traces historiques ni anticiper l'arbitrage distinct sur DEM-012. Définir les cartes et dépendances à l'étape d'analyse.

## Analyse initiale — 2026-11-28

Base locale examinée : `53ef9d662fa0bce1a9b7a604721b3956036678a0` ; session intervenante : `01a22261-ff6c-7923-bbca-50d0dac5f777`. La référence locale `origin/develop` a deux commits supplémentaires, dont DEM-029 sur les worktrees et DEM-025 sur les tests des vérificateurs ; son état distant réel n'a pas été interrogé. Le script SOLID est identique entre ces deux références. Aucune exécution de contrôle n'a été réalisée.

- Convention applicative : `webapp/base/composables/README.md`, rubrique Taille de l'API. Le registre `codebase-integrity/conventions.json` décrit la règle ; `docs/controles/controle-conventions-frontend.md` explique son résultat et ses limites.
- Contrôle et paramètres : `codebase-integrity/domaines/qualite-code/scripts/verify-solid.ts` et `regles.yaml`. Le comptage AST couvre les fichiers frontend `use*.ts` découverts par les utilitaires communs. Les retours dynamiques ou incertains sont signalés ; une lecture ou analyse impossible reste une erreur. Un minimum connu supérieur au seuil est actuellement une erreur même si le comptage est incomplet.
- Exceptions : quatre entrées spécifiques, bornées par empreinte, nombre, fonction et échéance ; leur validation et leur présentation sont propres au contrôle SOLID. Leur retrait doit préserver les erreurs de lecture et de syntaxe et les autres diagnostics SOLID.
- Sorties : `webapp/.tmp/quality/solid.json` contient tous les diagnostics et leurs sévérités. Le terminal limite les diagnostics affichés et affiche les erreurs en priorité ; si des erreurs existent, les warnings individuels ne sont pas affichés. La documentation décrit cette limitation. Le lanceur Make et sa présentation relaient le résultat ; aucun autre consommateur de `solid.json` n'a été trouvé dans les sources suivies examinées.
- Tests : `codebase-integrity/domaines/qualite-code/tests/verify-solid.vitest.ts` couvre le comptage, le code de sortie et les exceptions ; compléter les scénarios de classification, seuil et restitution réelle. La commande publique et ses attentes dans `TEST.md` sont à examiner si le contrat des tests CI/CD change.
- Couverture : recherche textuelle dans les sources du dépôt principal hors worktrees, journal et brouillons historiques ; les noms indirects ou consommateurs externes de rapport ne sont pas démontrés absents. Les quatre dépassements proviennent des exceptions configurées, sans nouvelle exécution indépendante.

### Options et point de présentation à arbitrer

La solution proposée conserve le comptage et remplace les erreurs de dépassement par des warnings, retire le mécanisme spécifique d'exception, adapte convention, registre, tests et documentation. Le contrôle doit rester bloquant pour les erreurs techniques. Une carte coordonnée Web/DevOps paraît éviter un état intermédiaire où convention et contrôle divergent ; son découpage reste à confirmer.

Pour la visibilité, conserver la synthèse actuelle du terminal et garantir tous les warnings dans le rapport JSON a un coût limité et respecte la limitation déjà documentée. Afficher systématiquement chaque dépassement dans le terminal, même en présence d'erreurs, change aussi le contrat de présentation et peut augmenter fortement la sortie ; décision humaine nécessaire.

Décision humaine du 2026-11-28 : « ok validé » après présentation du fonctionnement existant et recommandation de conserver la synthèse au terminal et tous les diagnostics dans le JSON. La présentation actuelle, ses limites et la priorité des erreurs sont conservées.

## Carte et affectation

Extension demandée par l'humain le 28 novembre 2026 : ajouter la convention selon laquelle les commandes publiques de test sont exposées par Make. Les trois commandes Python de TEST.md sont regroupées sous une commande Make ; les invocations internes ne sont pas régies par cette formulation. Un contrôle général de toutes les commandes publiques reste à définir.

| Carte | Couche | Résultat | Dépendance |
| --- | --- | --- | --- |
| [OPS-112](../tasks/OPS-112-rendre-indicatif-seuil-composables.md) | devops, avec convention Web | Convention, contrôle, tests et documentation alignés | Aucune |

Branche : `demands/DEM-030-seuil-composables`. Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-030-seuil-composables`. Base : `538931a1cdb8c72b5184e42b49064c9691adfce0`. Le périmètre de la carte inclut explicitement le README de responsabilité Web afin de conserver convention et contrôle cohérents dans une même tâche.

## Vérification humaine

Le 29 novembre 2026, l’humain valide la demande complète et OPS-112 sur `df63c23cdea719eceb2f870fc43c90f6dae1fc06`. Le verdict structuré et ses limites figurent dans la carte. Sur ce SHA, l’humain a exécuté `make internal-tests-demand-management` : code 0, trois suites de 9, 16 et 11 tests réussies ; le journal local a pour SHA-256 `62b75f51193147f08e0a1fd33ef490c16497c8e2773ab4207019584afd519328`. L'agent a relu ce journal ; l'association au SHA et le code de sortie proviennent de la sortie transmise par l'humain.

## Déclaration de contribution

```contribution-json
{
  "version": 1,
  "corrections": [
    {
      "chemins": [
        "webapp/base/composables/README.md",
        "codebase-integrity/README.md",
        "codebase-integrity/conventions.json",
        "codebase-integrity/domaines/qualite-code/regles.yaml",
        "codebase-integrity/domaines/qualite-code/scripts/verify-solid.ts",
        "codebase-integrity/domaines/qualite-code/tests/verify-solid.vitest.ts"
      ],
      "convention": "webapp/base/composables/README.md#taille-de-lapi",
      "controles": [
        "codebase-integrity/domaines/qualite-code/scripts/verify-solid.ts",
        "codebase-integrity/domaines/qualite-code/tests/verify-solid.vitest.ts"
      ]
    },
    {
      "chemins": [
        "Makefile",
        "infra/make/Makefile.dev",
        "codebase-integrity/commun/check_presentation.py",
        "codebase-integrity/domaines/fiabilite-verifications/tests/test_check_presentation.py"
      ],
      "convention": "codebase-integrity/README.md#exécution-des-contrôles",
      "controles": [
        "codebase-integrity/domaines/fiabilite-verifications/tests/test_check_presentation.py"
      ]
    }
  ],
  "accompagnements": [
    {
      "chemins": [
        "docs/controles/controle-conventions-frontend.md",
        "TEST.md",
        "AGENTS.md",
        "docs/controles/executer-controles.md"
      ],
      "motif": "Clarifier les instructions sur TEST.md, actualiser les guides et présenter la commande Make des tests de gestion des demandes."
    }
  ],
  "sans_correction": ""
}
```
