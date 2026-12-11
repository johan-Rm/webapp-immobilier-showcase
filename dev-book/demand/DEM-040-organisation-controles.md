# DEM-040 — Séparer les conventions du projet de l’outillage de contrôle

- Type : consolidation
- Session de création : `e5a81b16-c7e2-4968-86fd-103cbebaed8d` (session VS Code ; fil Codex `01a26055-8853-71b3-a49f-268d17db4365`).
- Session intervenante : fil de l’agent consolidation `01a260bb-92ee-7051-9b5f-0d85bcb109ad` (préparation des cartes).
- État : consolidation validée par l’humain ; livraison non engagée
- Branche : `demands/DEM-040-organisation-controles`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-040-organisation-controles`
- Source : discussion « discussion on codebase integrity » et validation explicite du 10 décembre 2026.
- Base observée : `develop` et référence locale `origin/develop` à `c962c73ef5ca3ea55f3f8b239547e81c72f0c726`, sans fetch. Numéro réservé localement après inventaire des demandes, brouillons, références et worktrees connus : dernier numéro observé, DEM-039.

## Besoin et décisions

Le document de conventions historique `docs/10.conventions-techniques/codebase-integrity/README.md`, également accessible via le lien `codebase-integrity/README.md`, mélange des conventions propres au projet, des garanties d’exécution des contrôles et des règles héritées des anciens worktrees par couche. Le [registre](../../codebase-integrity/conventions.json) utilise cinq de ses sections comme sources. L’aide Make ne couvre pas toutes les commandes publiques : elle omet notamment SonarQube et n’expose pas la vue par domaine déjà disponible via `make integrity-domains`.

- Supprimer le lien `codebase-integrity/README.md` **et** sa cible `docs/10.conventions-techniques/codebase-integrity/README.md`. Le dossier d’outillage porte les vérificateurs, leurs paramètres et leurs tests, pas un document de conventions propre au dossier. Rattacher les règles encore utiles au sujet qu’elles régissent ; si une source existe déjà, ne pas la dupliquer.
- Conserver les règles de qualité applicative : signaler pour revue les fonctions de plus de 50 lignes ou de complexité supérieure à 10 ; demander une revue des fragments similaires d’au moins 10 lignes non vides et 200 caractères, sans mutualisation imposée ; bloquer `debugger` sauf exception bornée et signaler les journaux à risque. Préserver les règles d’images et de types, l’indépendance des services vis-à-vis des frameworks et les limites observables du graphe d’imports.
- Conserver les règles utiles aux demandes et contributions : branche dédiée, traçabilité, vérification humaine et isolation des worktrees et des données de demande. Ne pas transférer la réservation d’un worktree par couche ni le contrôle historique de sa base selon la configuration des couches. Ne changer ni le workflow actuel des demandes et tâches ni l’usage des couches pour classer les cartes.
- Préserver les garanties utiles aux contrôles : source, périmètre, prérequis, limites et mode de vérification ; rapports conservés même en cas d’échec ; distinction entre signal à relire, résultat informatif et échec d’exécution. Préserver notamment le blocage des avis `high` et `critical` non exemptés, le confinement Sonar et les protocoles de charge, mutation et Lighthouse. Ne pas réactiver la charge SaaS ni la mutation étendue par ce changement.
- Ajouter `make codebase-integrity` : manuel exhaustif des commandes Make publiques de test et d’analyse, groupées par famille, avec une courte description par commande et les cibles, paramètres, prérequis et statut utiles. Ajouter `make codebase-integrity VIEW=domains` : liste des domaines et des conventions recensées, à partir de la vue existante. Les deux commandes sont purement consultatives. L’aide générale oriente vers ce manuel ; pas de deuxième catalogue à maintenir.
- Conserver [TEST.md](../../TEST.md) comme recette avant livraison, pas comme catalogue de toutes les commandes. Garder intactes les mentions historiques dans les demandes et les cartes du dev-book ; adapter uniquement les références actives nécessaires.

## Critères et cartes

- Les deux chemins README visés disparaissent après migration des règles utiles. Les cinq références du registre, le sommaire de conventions et les autres liens actifs concernés pointent vers des sources valides. Les références documentaires des agents restent utilisables. Aucun changement de seuil, de sévérité, de configuration des worktrees de demande ou de comportement des contrôles n’est demandé.
- Le manuel affiche toutes les commandes publiques canoniques, y compris les analyses facultatives comme SonarQube, sans présenter les alias de compatibilité comme des tests distincts. Il distingue les commandes inactives (aucun test exécuté) et sépare les prérequis de préparation des contrôles eux-mêmes. La liste n’exécute aucun contrôle, ne démarre aucun service et ne lit pas d’environnement privé.
- La vue des domaines réutilise le registre sans deuxième inventaire. Elle indique les domaines sans convention recensée, sans les qualifier de conformes. Les traces historiques du dev-book restent inchangées.

À l’analyse : confirmer la source canonique de chaque règle et traiter les cinq entrées du registre, notamment le rappel documentaire et la politique d’exécution des contrôles. Prendre comme sources de départ les [conventions du socle](../../docs/10.conventions-techniques/base/README.md), des [composants](../../docs/10.conventions-techniques/components/README.md), des [services](../../docs/10.conventions-techniques/services/README.md) et de l’[infrastructure](../../docs/10.conventions-techniques/infra/README.md), les [instructions du projet](../../AGENTS.md), le [guide de validation continue](../../docs/3.application/ci-conventions-validation.md) et le [guide SonarQube](../../docs/3.application/sonarqube-cloud.md). Distinguer les conventions normatives des procédures et descriptions du manuel. Inventorier les cibles publiques réellement exposées, leurs prérequis, les métadonnées réutilisables et les consommateurs des références documentaires, y compris les consignes locales non suivies. Préciser le périmètre de contribution structuré au découpage.

| Carte | Couche | Résultat et preuves attendues | Dépendances |
| --- | --- | --- | --- |
| [OPS-142](../tasks/OPS-142-redistribuer-conventions-controles.md) | devops | Conventions et références migrées ; contrôle documentaire et relecture des règles. | Aucune. |
| [OPS-143](../tasks/OPS-143-rendre-catalogue-controles.md) | devops | Catalogue complet ; tests ciblés d’inventaire et de restitution. | Aucune. |
| [OPS-144](../tasks/OPS-144-exposer-controles-par-make.md) | devops | Vues Make consultatives ; adaptation et tests de la garde runtime. | OPS-143 pour la réalisation ; OPS-142 pour la vérification d’ensemble des domaines. |

## Vérification et livraison

Observations de cadrage : GNU Make affiche sa propre aide avec `--help` et rejette `--domains`. La commande existante `make integrity-domains` a affiché le registre sans lancer de test. L’inventaire simulé sans le lien a donné le même résultat pour le seul contrôle des README (23 documents, 0 écart) ; cette simulation ne valide ni le retrait du document cible ni la migration de ses références.

À l’analyse, le worktree a été ouvert et rattaché ; la demande et ses trois cartes ont été préparées sans test, suppression ni commit.

OPS-142 est validée par l’humain et commitée localement à `7e05c70854264ac0581945f158002a4bd71e98d6` : migration et retrait des documents redondants effectués, contrôle documentaire ciblé réussi (4/4). Les preuves, limites et le périmètre du verdict sont détaillés dans la carte. Ce verdict ne couvre pas OPS-143 ni OPS-144.

OPS-143 est validée par l’humain et clôturée : catalogue consultatif vérifié (34 cibles canoniques, 11 commandes complémentaires) ; 22 tests ciblés réussis. Le verdict et les limites figurent dans la carte.

OPS-144 est validée par l’humain sur le lot présenté : vues Make consultatives, garde runtime et preuves ciblées. Le verdict et son empreinte figurent dans la carte ; il ne constitue pas un verdict final sur la consolidation complète.

### Verdict final

Le 11 décembre 2026, l’humain a confirmé sans réserve le verdict final présenté pour OPS-142, OPS-143 et OPS-144. Le périmètre validé correspond aux commits suivants :

- OPS-142 : `7e05c70854264ac0581945f158002a4bd71e98d6`.
- OPS-143 : `b4035f2499bdfc5bd968fcdf40b828f885a8fbce`.
- OPS-144 : `d95f9798bc0d752938d16f4f5370b2f7f1044735`.

La [recette de livraison](../../TEST.md) a été exécutée par l’humain sur `d95f9798bc0d752938d16f4f5370b2f7f1044735` : image reconstruite, fixtures prêtes sur `http://127.0.0.1:19856`, et 27 contrôles du terminal 2 réussis (code 0), dont les tests des vérificateurs et Lighthouse desktop et mobile. Aucun test reporté à ajouter ; aucun commit de tests.

## Analyse et découpage

### Base et couverture

- Base lue : `develop`, `origin/develop` local et `HEAD` à `c962c73ef5ca3ea55f3f8b239547e81c72f0c726`. Aucun fetch. Le checkout principal conserve les travaux étrangers sur `docs/1.getting-started/dev-book.md` et `.github/instructions/tests.instructions.md` (non suivi) ; l’analyse ne les modifie ni ne les transfère.
- Worktree dédié ouvert par l’orchestrateur : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-040-organisation-controles`, branche `demands/DEM-040-organisation-controles`, même SHA ; index et arbre propres selon sa vérification. La liste Git est lisible depuis le principal, mais la vue de l’agent d’analyse annonce le gitdir inaccessible (`prunable`) ; cette divergence n’établit pas une corruption. Ne rien purger ni réparer ; vérifier de nouveau l’identité et l’état depuis la conversation rattachée.
- Périmètre statique : les 13 rubriques de l’ancien README, les 5 sources du registre qui y pointent, les références actives du checkout et les cibles définies dans le Makefile racine et ses quatre fichiers inclus. Les usages externes, les copies de worktrees, les environnements privés, l’exécution des workflows distants et l’exhaustivité métier des conventions ne sont pas attestés. Les traces historiques du dev-book sont hors migration.

### Sort des 13 rubriques

| Rubrique actuelle | Sort à l’implémentation, à comportement inchangé |
| --- | --- |
| Contributions | Conserver les protections et l’identification déjà portées par `AGENTS.md` et l’usage du dev-book. Les skills de commit et de livraison décrivent la revue et la traçabilité ; le contrôle CI des messages reste distinct. Retirer le guide IA redondant sans réécrire ces procédures ni modifier les verdicts existants. |
| Worktrees et environnements | Rattacher le contrat d’isolation au document d’infrastructure (ports, noms de ressources, données et refus de destinations non sûres). Renvoyer vers le guide des worktrees de demande pour la procédure. Préserver la protection des données de l’API externe et des dépôts de test. Écarter la disponibilité exclusive par couche ; la classification par couche demeure dans le guide du dev-book. |
| Contrôles existants | Rattacher la structure des instructions (unicité, neuf rubriques, 50 lignes) au contrat documentaire. Compléter les sources existantes sur images/types seulement si un point manque. Isoler la qualité applicative transversale (cible + partagé + BFF + services, seuils et sévérités existants, exceptions `debugger`, doublons) dans une source commune qui couvre aussi le non-frontend. Écarter le prérequis historique de base par couche, absent des consommateurs actifs recensés. |
| Rappel documentaire des agents | Mettre les règles et la distinction entre structure validée et lecture effectivement observée dans les conventions documentaires. Les profils d’agents et la configuration portent le fonctionnement du rappel. Ne pas transformer une référence globale non disponible en blocage. |
| Classement des conventions | Rattacher l’unicité des sources, les modes, états et limites au contrat documentaire. Maintenir des ancres distinctes et l’absence de promesse d’exhaustivité ; les résultats ponctuels restent dans les traces, pas dans les conventions. |
| Organisation | Documenter le rangement et la distinction tests applicatifs / vérificateurs / tests des vérificateurs dans le guide de validation et la cartographie existante. Ne pas recréer de README pour le dossier d’outillage ni pour ses domaines ni déplacer les tests. |
| Exécution des contrôles | Porter les garanties communes (familles Make, séparation préparation/exécution, prérequis/cibles, rapports, statuts et résultat fidèle) dans une convention d’exécution des contrôles ; renvoyer procédures et exemples vers le guide de validation ou le manuel. Sonar : compléter le guide existant sans recopier la procédure ; conserver la différence entre copie de prévisualisation et confinement du scanner. Maintenir la charge SaaS inactive et ne pas la présenter comme une recette exécutable. |
| Audit des dépendances | Conserver la politique d’audit des dépendances du produit et de l’outillage : gravités `high`/`critical` non exemptées, exception ciblée et datée, échec quand l’analyse est inexploitable ou incomplète, preuves sans secrets et sans correction automatique. La rattacher à la qualité technique transversale ; placer les exemples d’usage dans le guide. |
| Graphe des dépendances des services | L’indépendance framework est déjà la convention des services. Décrire dans le guide la couverture réelle des imports explicites et de types, les alias, les imports non résolus et les exclusions auto-imports/templates ; ne pas retirer le vérificateur historique ni introduire un interdit de cycles. |
| Mutation ciblée | Rattacher le protocole et ses limites au guide d’exécution : copie temporaire, exécution préalable valide, résultats détaillés, score informatif et arrêt des seuls processus possédés. Identifier la mutation étendue comme inactive, sans la réactiver. La couverture Node n’est pas la mutation et garde sa propre notice. |
| Charge locale bornée | Rattacher le protocole au guide de validation : fixtures, boucle locale, refus redirections/origines/contenus inattendus, bornes, latences informatives et pas de promesse de capacité de production. Maintenir la distinction avec la charge SaaS inactive. |
| Mesures Lighthouse | Rattacher le protocole au guide : pages SSR de test et contenu vérifié, profils et versions fixés, trois observations et médianes, données fictives, rapports bruts et scores informatifs. Ne pas introduire de budget implicite. |
| Rôle et responsabilités (H2) | Maintenir séparément la description de l’outillage dans le README racine et les responsabilités normatives dans les documents propriétaires ; n’en faire ni une quatorzième convention ni une nouvelle politique de l’outillage. |

Le relevé couvre 12 rubriques H3 et le H2 descriptif, soit 13 unités de contenu. Sources canoniques recommandées pour le registre (ancres distinctes dans `## Conventions techniques`) :

| Identifiant stable | Destination recommandée |
| --- | --- |
| `aide-environments` | `docs/10.conventions-techniques/infra/README.md` → « Worktrees et environnements de demande ». |
| `agent-document-references` | `docs/10.conventions-techniques/docs/README.md` → « Rappel documentaire des agents ». |
| `registry-integrity` | `docs/10.conventions-techniques/docs/README.md` → « Registre des conventions ». |
| `application-quality-target` | `docs/10.conventions-techniques/webapp/README.md` → « Qualité applicative par cible » (source du README de `webapp`, qui couvre le frontend, le BFF, les services et le code partagé). |
| `runtime-public-names` | `docs/10.conventions-techniques/infra/README.md` → « Exécution des contrôles du projet » ; garder le guide et le manuel pour la procédure, pas comme sources du registre. |

Le validateur admet uniquement une source sous les conventions techniques, une ancre non dupliquée et incluse dans le chapitre prévu, et des fichiers de vérification réellement présents. Un renvoi générique vers le guide CI ne suffit donc pas. Les consommateurs actifs recensés de la cible à supprimer sont le registre, `AGENTS.md`, `.codex/config.toml`, `README.md` et le sommaire de conventions. La consigne locale `.github/instructions/tests.instructions.md` pointe également vers elle ; ne pas l’importer dans le worktree ni écraser son contenu. Si elle reste non suivie et étrangère à la demande lors de l’implémentation, signaler son renvoi local à mettre à jour séparément ; si elle est intégrée à la nouvelle base, mettre à jour uniquement le renvoi devenu invalide. Pas de changement des autres références globales.

### Inventaire statique Make

Les quatre préfixes publient **34 cibles canoniques** dans la base lue (suffixes ci-dessous) :

| Préfixe | Suffixes recensés |
| --- | --- |
| `third-party-tests-` (6) | `format`, `lint`, `security`, `sonar`, `sonar-preview`, `types`. |
| `conventions-tests-` (15) | `architecture`, `business-logic`, `code-quality`, `contracts`, `docs`, `duplicates`, `frontend`, `functions`, `guards`, `images`, `responsibilities`, `script-setup`, `services`, `solid`, `types-placement`. |
| `internal-tests-` (9) | `components`, `coverage`, `demand-management`, `integration`, `mutation`, `mutation-extended`, `unit`, `verifiers`, `with-coverage`. |
| `runtime-tests-` (4) | `browser`, `lighthouse`, `load`, `saas-api-load`. |

- Cas particuliers : les deux commandes Sonar sont seules absentes des tables de métadonnées et doivent avoir deux descriptions distinctes ; la prévisualisation ne soumet pas d’analyse. `internal-tests-mutation-extended` et `runtime-tests-saas-api-load` affichent « INACTIF », sans exécuter de test ; l’ancien libellé consacré à la mesure étendue dans les métadonnées ne reflète pas sa cible actuelle. Les composants Nuxt ciblent le Dashboard ; les trois contrôles runtime actifs demandent une origine de fixture préparée et `WEBAPP_BASE_URL`; Lighthouse distingue les profils. `GD_TARGET` sélectionne la cible quand la commande la prend en charge ; ne pas laisser supposer qu’elle s’applique aux contrôles transversaux du registre, de la documentation ou de la gestion des demandes.
- Hors préfixes : `dev-playwright` lance un parcours distinct sous Compose, documenté en démarrage local ; le présenter en complément, pas comme alias de la recette isolée. Les sondes `dev-check-ssr`, `dev-check-dashboard-ssr` et les préflights `preprod-check`/`prod-check` relèvent des diagnostics d’exploitation ; les distinguer de la recette de tests. `checks-prepare`, `checks-rebuild`, `test-up` et l’arrêt/démarrage des fixtures sont des préparations ; `dev-playwright-report` est une consultation de rapport. Les alias de compatibilité (`*-check` historiques, `test-*` alias, `aide-check`, `integrity-test`, `check FAMILY=…`) et cibles `_output-*` restent compatibles et ne sont pas de nouveaux tests publics.
- Les descriptions et caractéristiques du bandeau sont le meilleur point de départ pour une source de métadonnées unique. Générer l’aide dans le Makefile et le manuel avec deux listes écrites à la main maintiendrait les écarts ; déduire toute la sémantique du seul préfixe Make perdrait les cas inactifs, Sonar, les prérequis et le parcours Playwright distinct. Préférer une vue consultative alimentée par les métadonnées, avec une vérification déterministe de concordance avec les cibles publiques. Un écart de catalogue est une anomalie documentaire à corriger ; une consultation n’exécute pas la suite de contrôles, même en mode domaines.

### Périmètres et preuves par carte

| Carte | Objet, chemins d’implémentation envisagés et conformité observable | Dépendances |
| --- | --- | --- |
| OPS-142 | **Redistribuer les règles et retirer les documents redondants.** Sources : `docs/10.conventions-techniques/{base,components,docs,infra,webapp}/README.md` ; lien : `webapp/README.md` ; guides : `docs/3.application/{ci-conventions-validation,sonarqube-cloud}.md`. Retirer les deux README Codebase Integrity et `docs/1.getting-started/ai-workflow.md`, puis vérifier le registre, les sommaires, `README.md`, `AGENTS.md` et `.codex/config.toml`. Vérifier les cinq ancres distinctes et l’absence de liens actifs cassés avec `make conventions-tests-docs`, puis relire le maintien des règles et exceptions. Préserver le dev-book historique. | Aucune. |
| OPS-143 | **Créer le rendu du catalogue à partir des métadonnées de contrôle.** Périmètre : `codebase-integrity/commun/check_presentation.py`, données ou module voisin si nécessaire, et tests de présentation dans `codebase-integrity/domaines/fiabilite-verifications/tests/`. Les quatre familles, les 34 noms canoniques, le parcours Playwright distinct, les inactifs et les préparations sont distingués ; les informations de cible/prérequis varient selon la commande. Couvrir un inventaire conforme, une cible canonique oubliée ou dupliquée, un alias présenté comme test, les états Sonar et les cibles inactives. Vérifier les tests ciblés de rendu et les vérificateurs sans audit externe ni lancement de navigateur. | Aucune. |
| OPS-144 | **Exposer le manuel et les domaines via Make sans lancer de test.** Périmètre : `Makefile`, `infra/make/Makefile.ai-development-engineering`, garde et tests `check_runtime_names.py` / `test_runtime_names.py`, guide de validation pour le point d’entrée si nécessaire. Déclarer la cible comme `.PHONY` malgré le dossier homonyme ; réutiliser le mode domaines, conserver l’ancienne cible `integrity-domains`. Remplacer les lignes redondantes de `make help` par le renvoi. La garde runtime exige aujourd’hui les trois noms dans le Makefile racine, donc la faire vérifier sur la source du catalogue plutôt que perdre sa portée sur les noms actifs/obsolètes. Vérifier les deux vues sans Docker, secrets ni démarrage ; rejeter une vue inconnue avec une indication lisible ; vérifier l’ancienne cible, l’aide générale et `make conventions-tests-docs`. `TEST.md` reste la recette ; n’y toucher que si une référence active doit être mise à jour. | OPS-143 pour alimenter le manuel ; OPS-142 pour vérifier la publication complète de la vue des domaines sur les ancres migrées. |

Choix déjà acquis : retrait des deux README, conservation des règles utiles et traces historiques, point d’entrée Make et lecture des domaines sans exécution, pas de changement dans les contrôles métier. Les emplacements ci-dessus déclinent ce choix dans les contraintes du validateur ; ils ne posent pas une nouvelle convention de fond. Pas de contrôle, test, implémentation ou commit exécuté à cette étape. La matérialisation a été faite après rattachement et vérification du worktree.

## Déclaration de contribution

Périmètre établi au découpage ; le rapprocher des fichiers réellement modifiés avant livraison. Les tests et le module candidats n’entrent dans la contribution finale que s’ils sont effectivement nécessaires.

```contribution-json
{
  "version": 1,
  "corrections": [
    {
      "chemins": [
        "codebase-integrity/conventions.json"
      ],
      "convention": "docs/10.conventions-techniques/docs/README.md#registre-des-conventions",
      "controles": [
        "codebase-integrity/domaines/fiabilite-verifications/scripts/check_registry.py"
      ]
    },
    {
      "chemins": [
        "codebase-integrity/commun/check_presentation.py",
        "codebase-integrity/commun/check_catalog.py",
        "codebase-integrity/domaines/fiabilite-verifications/tests/test_check_presentation.py",
        "codebase-integrity/domaines/fiabilite-verifications/tests/test_check_catalog.py",
        "Makefile",
        "infra/make/Makefile.ai-development-engineering",
        "codebase-integrity/domaines/fiabilite-verifications/scripts/check_runtime_names.py",
        "codebase-integrity/domaines/fiabilite-verifications/tests/test_runtime_names.py"
      ],
      "convention": "docs/10.conventions-techniques/infra/README.md#exécution-des-contrôles-du-projet",
      "controles": [
        "codebase-integrity/domaines/fiabilite-verifications/scripts/check_runtime_names.py",
        "codebase-integrity/domaines/fiabilite-verifications/tests/test_check_catalog.py",
        "codebase-integrity/domaines/fiabilite-verifications/tests/test_runtime_names.py"
      ]
    }
  ],
  "accompagnements": [
    {
      "chemins": [
        "AGENTS.md",
        "README.md",
        ".codex/config.toml",
        "codebase-integrity/README.md",
        "docs/10.conventions-techniques/index.md",
        "docs/10.conventions-techniques/base/README.md",
        "docs/10.conventions-techniques/components/README.md",
        "docs/10.conventions-techniques/docs/README.md",
        "docs/10.conventions-techniques/infra/README.md",
        "docs/10.conventions-techniques/webapp/README.md",
        "webapp/README.md",
        "docs/10.conventions-techniques/codebase-integrity/README.md",
        "docs/1.getting-started/ai-workflow.md",
        "docs/1.getting-started/index.md",
        "docs/3.application/ci-conventions-validation.md",
        "docs/3.application/sonarqube-cloud.md"
      ],
      "motif": "Migration des règles et références actives, retrait des deux README et documentation du point d’entrée pour les contrôles, sans changement des règles ni des seuils métier."
    }
  ]
}
```
