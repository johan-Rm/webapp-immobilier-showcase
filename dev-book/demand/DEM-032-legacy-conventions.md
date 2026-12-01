# DEM-032 — Retirer le legacy des couches et centraliser les conventions

- Type : consolidation
- Session de création : 01a22cef-9d7a-77d3-8ab5-c063d10f3f23
- Date : 2026-11-30
- Session intervenante : 01a22d27-4c97-7b00-8804-fcf4c6af1b40
- État : découpage en préparation ; vérification humaine en attente.

## Constat et objectif

Le projet utilise désormais un worktree par demande. Des scripts et commandes de l’ancien processus par couche subsistent. La configuration des couches contient à la fois leurs responsabilités et des paramètres de cet ancien processus. Les conventions sont actuellement réparties dans les README du projet. La configuration Codex du projet déclare une inclusion de contexte dont l’effet reste à vérifier, notamment dans l’Agent Window.

## Décisions et critères attendus

- Inventorier les usages et retirer le code mort de création des anciens worktrees de couche, de préparation de leurs environnements et de pilotage des lanes. Préserver les fonctions encore nécessaires au processus actuel.
- Conserver la notion de couches et leurs noms, rôles, préfixes et chemins dans un fichier structuré utilisable par les scripts. Choisir son emplacement pendant l’analyse, selon les usages identifiés.
- Vérifier les usages de `.codex/config.toml`, notamment dans l’Agent Window ; le supprimer si aucun outil n’en dépend. Un résultat inconnu ne démontre pas l’absence d’usage.
- Migrer tous les README du projet, y compris celui du dev-book, sauf le README racine, vers `docs/10.conventions-techniques/`. Nommer chaque fichier d’après son dossier parent et utiliser des sous-dossiers si nécessaire pour éviter les collisions.
- Conserver le contenu complet des README, y compris rôles et responsabilités, et adapter les règles devenues fausses, les liens et les contrôles à la nouvelle organisation. Le nouveau dossier est la source de référence des conventions.
- Préserver les worktrees existants et leurs données. Les traces historiques sont à préserver conformément aux conventions du projet.

## Périmètre et questions pour l’analyse

Identifier les dépendances effectives, les lecteurs de la configuration des couches et les fonctions partagées avant toute suppression. Examiner notamment `worktrees.py`, `environment.py`, `lanes.py`, leurs commandes, tests et références. Déterminer les éléments encore nécessaires et les limites des vérifications.

Établir l’inventaire et la correspondance de chaque README vers sa destination, les collisions, les liens, les règles documentaires et les contrôles affectés. Définir les vérifications de conservation du contenu et de validité des références, ainsi que les tests adaptés aux contrôles modifiés. Actualiser les commandes documentées si des tests changent.

La session a confirmé le chargement des instructions du projet par un diagnostic CLI Codex 0.163.0 après retrait temporaire de `config.toml` ; le comportement propre à l’Agent Window et les consommateurs externes ne sont pas établis. Le fichier a été rétabli sur `develop`.

L’analyse, le découpage et la réalisation ne sont pas engagés par cette interview. Aucun worktree ni donnée existants ne doivent être supprimés pour cette consolidation.

## Analyse préliminaire — 30 novembre 2026
Base examinée : `develop` à `01bd6f5bc5bacaee4762e5cccc01fab201212235`. Les deux fichiers `.github/agents/` modifiés localement sont préservés. Analyse statique incomplète ; aucun test lancé. Les copies de worktrees sont exclues de l’inventaire des contenus.
### README suivis et destinations proposées
Le README racine reste en place. Les 23 autres noms de dossiers parents sont uniques dans cet inventaire Git ; les destinations ci-dessous sont des propositions à vérifier contre les fichiers non suivis non ignorés, les liens et les règles de navigation.
| Source | Destination proposée |
| --- | --- |
| `codebase-integrity/README.md` | `docs/10.conventions-techniques/codebase-integrity.md` |
| `dev-book/README.md` | `docs/10.conventions-techniques/dev-book.md` |
| `docs/README.md` | `docs/10.conventions-techniques/docs.md` |
| `infra/README.md` | `docs/10.conventions-techniques/infra.md` |
| `webapp/base/README.md` | `docs/10.conventions-techniques/base.md` |
| `webapp/base/assets/README.md` | `docs/10.conventions-techniques/assets.md` |
| `webapp/base/components/README.md` | `docs/10.conventions-techniques/components.md` |
| `webapp/base/composables/README.md` | `docs/10.conventions-techniques/composables.md` |
| `webapp/base/layouts/README.md` | `docs/10.conventions-techniques/layouts.md` |
| `webapp/base/middleware/README.md` | `docs/10.conventions-techniques/middleware.md` |
| `webapp/base/pages/README.md` | `docs/10.conventions-techniques/pages.md` |
| `webapp/base/plugins/README.md` | `docs/10.conventions-techniques/plugins.md` |
| `webapp/base/real-estate/README.md` | `docs/10.conventions-techniques/real-estate.md` |
| `webapp/base/stores/README.md` | `docs/10.conventions-techniques/stores.md` |
| `webapp/base/utils/README.md` | `docs/10.conventions-techniques/utils.md` |
| `webapp/dashboard/README.md` | `docs/10.conventions-techniques/dashboard.md` |
| `webapp/schemas/README.md` | `docs/10.conventions-techniques/schemas.md` |
| `webapp/server/README.md` | `docs/10.conventions-techniques/server.md` |
| `webapp/services/README.md` | `docs/10.conventions-techniques/services.md` |
| `webapp/shared/README.md` | `docs/10.conventions-techniques/shared.md` |
| `webapp/sites/README.md` | `docs/10.conventions-techniques/sites.md` |
| `webapp/sites/client2-immobilier/README.md` | `docs/10.conventions-techniques/client2-immobilier.md` |
| `webapp/sites/showcase-immobilier/README.md` | `docs/10.conventions-techniques/showcase-immobilier.md` |

### Dépendances observées
- `demand_worktree.py` importe `git` de `worktrees.py` ; `demand_status.py` y importe `context`. `demand_environment.py` importe `inside` de `environment.py` et `prepare_test_container` de `lanes.py`. Ces fonctions doivent rester disponibles ou être déplacées avec leurs consommateurs et tests.
- `infra/config/layers.json` mélange les responsabilités des couches, des branches, identifiants de ports et paramètres de services ; les scripts historiques et Make le lisent. Les consommateurs complets restent à confirmer avant choix de son emplacement.
- `check_registry.py` et `check_contributions.py` exigent actuellement une source nommée `README.md` ; `check_docs.py` et `check_readmes.py` imposent des règles propres aux README. Le registre, les contrôles, leurs tests et les références documentaires doivent évoluer ensemble. Les traces historiques ne doivent pas être réécrites automatiquement.
- `docs/1.getting-started/worktrees.md` décrit à la fois des commandes historiques de couches et les commandes de demande. Les vues `demands` et `tasks` et les commandes `demand-*` nécessitent un examen distinct avant retrait des commandes `lane-*`.
- `.codex/config.toml` existe et déclare une inclusion de contexte. Aucun autre usage local n’a été trouvé par recherche textuelle ciblée ; cela ne démontre pas l’absence de consommateur externe ou de dépendance de l’Agent Window. Sa suppression reste conditionnée au cadrage confirmé.

### Analyse restant à mener
Examiner tous les usages, tests et scénarios des scripts partagés et du routage ; inventorier les README non ignorés, liens et ancres, y compris les références historiques ; préciser la conservation de contenu et les contrôles bloquants ou informatifs ; évaluer les options et leurs coûts. Les observations ci-dessus ne constituent pas un découpage prêt ni une preuve d’exhaustivité. Les tests lourds restent à exécuter par l’humain selon les règles AIDE.

### Point de vigilance sur la publication

Le vérificateur de contribution extrait depuis la base exige une convention référencée dans un fichier nommé `README.md`, et vérifie son ancre dans l’arbre final. La migration de tous les README non racine et l’usage de nouvelles sources `.md` peuvent donc rendre la propre consolidation non publiable avec le contrôle de base. Étudier la déclaration et une transition compatible avec le contrôle indépendant de base avant de découper ; aucune solution ni exception n’est encore validée.

### Contrôle de base et ordre des tâches

`contribution.py` extrait les vérificateurs du commit `BASE` et contrôle la plage complète jusqu’au `HEAD`. La déclaration de consolidation est lue dans l’arbre final. Pour chaque correction, le contrôle actuel exige une ancre de convention située sous `## Conventions techniques` dans un fichier nommé `README.md` présent dans l’arbre final, ainsi qu’un contrôle ajouté ou modifié. Le README racine conservé ne contient pas cette rubrique. Le cas `sans_correction` existe pour une consolidation sans correction de code ; qualifier ainsi une modification de code de DEM-032 serait inexact. Ces points sont établis statiquement ; aucune reproduction d’une contribution complète n’a été exécutée.

Une carte d’adaptation des contrôles avant la carte de migration est cohérente pour leur réalisation, mais son commit sur la branche de demande ne remplace pas la politique de la base lors du contrôle final. Une solution compatible avec la politique de base et le cadrage, sans fausse déclaration ni copie artificielle de convention, reste à examiner dans une seule livraison.

### Tests et consommateurs supplémentaires

L’inventaire Git des fichiers suivis et non ignorés donne 24 README, racine comprise. `test_layer_routing.py` vérifie le préfixe le plus spécifique, le fallback DevOps, les identifiants, branches et paramètres runtime ; distinguer les invariants de routage conservés des paramètres historiques à retirer. `test_demand_environment.py` couvre les réservations, les environnements, les ports et les commandes de fixtures ; conserver ces scénarios lors de l’extraction des fonctions partagées. Les tests `test_worktrees.py`, `test_environment.py` et `test_lanes.py` couvrent les anciens flux, leurs protections et leurs interactions ; trier les scénarios selon les fonctions maintenues avant suppression. Les scripts `check_runtime.py` et `check-dashboard-lane.py` utilisent les anciens worktrees et services et doivent être examinés ainsi que leurs appels.

### Décision humaine sur la transition

Le 30 novembre 2026, après avoir initialement choisi deux livraisons, l’humain a explicitement corrigé sa décision : « le controle que tu veux faire sera un simple commit de tache avant de faire la migration pas besoin de faire 2 livraisons ». DEM-032 comprend donc une tâche de contrôle préalable à la migration et une seule livraison. La compatibilité du contrôle final avec la politique de base reste à résoudre dans ce cadre.

Une reproduction dans un dépôt temporaire, avec le vérificateur actuel et une déclaration de correction, refuse une source `docs/conventions.md#contrat` (« convention attendue dans un README avec ancre »), puis refuse `README.md#contrat` sans rubrique de convention (« ancre de convention absente »). Cette reproduction illustre les deux refus : elle ne constitue pas une validation d’une contribution complète DEM-032.

### Découpage fonctionnel provisoire

- Tâche préalable dans DEM-032 : faire évoluer le contrôle indépendant de contribution pour accepter les futures sources de conventions tout en continuant de contrôler les anciennes, les ancres, les chemins sûrs et les contrôles associés ; tester cas valides, source absente, chemin extérieur, ancre absente et fausse déclaration. La cible exacte, la déclaration de contribution et les autres contrôles à adapter sont à vérifier pendant son analyse.
- DEM-032, scripts et environnement : préserver `git`, `context`, `inside` et la sécurité de `prepare_test_container` avant de retirer les fonctionnalités de couches abandonnées ; conserver `demands`, `tasks`, `demand-*`, les fixtures et leurs protections. Couvrir les scénarios des tests actuels utiles, et actualiser les commandes de tests si elles changent.
- DEM-032, configuration : conserver noms, rôles, préfixes et chemins de couches et le comportement de routage par plus long préfixe ; supprimer les seuls paramètres devenus inutiles après inventaire des consommateurs. Proposition : conserver l’emplacement actuel pour limiter les références à changer ; choix non encore confirmé.
- DEM-032, documentation et vérificateurs : migrer les 23 README non racine, leurs liens et ancres ; adapter registre, contrôles, navigation et tests ; préserver les traces historiques et comparer les contenus avant/après, avec revue humaine des adaptations. La documentation suivie contient 35 lignes mentionnant `README.md`, et le registre en contient 22 ; ces nombres ne prouvent ni l’exhaustivité des références ni la validité des liens.
- `.codex/config.toml` : conserver tant que les usages externes et l’Agent Window ne sont pas établis ; le cadrage ne permet pas de conclure à l’absence de dépendance sur la seule recherche locale.

Ces groupes sont un découpage à préciser, pas des cartes créées. La tâche de contrôle est une dépendance interne préalable à la migration. Les contrôles automatiques proposés sont bloquants sur les chemins et ancres attendus, les fichiers absents, les collisions et les comportements préservés ; la conservation sémantique et les traces historiques nécessitent une revue humaine. L’analyse des appels indirects, exceptions et périmètres de contrôles reste à compléter.

### Périmètre rappelé par l’humain

Le 30 novembre 2026, l’humain confirme six axes : anciens worktrees de couche ; anciens environnements de couche ; pilotage des anciennes lanes ; migration de la configuration des couches ; examen de la configuration Codex ; migration de tous les README sauf celui de la racine. Une tâche de contrôle précède la migration, avec un commit propre et une livraison unique. Les groupes précédents ne remplacent pas ce périmètre.

### Vérifications de publication distinguées

Le workflow GitHub `ai-development-engineering.yml` extrait le contrôle des commits depuis la base pour vérifier la plage de PR ; ce workflow ne lance pas `contribution.py`. Le contrôle local `make contribution-check` est distinct et charge le vérificateur de contribution depuis la base cible. L’adaptation dans un commit de DEM-032 ne modifie pas cette base : il faut préparer une solution de contrôle final explicitement vérifiable, sans présenter le seul succès du workflow GitHub comme une preuve du contrôle local. Aucune exception n’est décidée et aucune deuxième livraison n’est prévue.

## Cartes proposées et dépendances

- [OPS-116 — Retirer la création des anciens worktrees de couche](../tasks/OPS-116-preserver-contexte-worktrees.md) : Aucune.
- [OPS-117 — Retirer la préparation des anciens environnements de couche](../tasks/OPS-117-retirer-environnements-couche.md) : OPS-116, commit validé.
- [OPS-118 — Retirer le pilotage des anciennes lanes](../tasks/OPS-118-retirer-pilotage-lanes.md) : OPS-116 et OPS-117, commits validés.
- [OPS-119 — Conserver la configuration utile des couches](../tasks/OPS-119-migrer-configuration-couches.md) : OPS-116, OPS-117 et OPS-118, commits validés.
- [OPS-120 — Vérifier la configuration Codex du projet](../tasks/OPS-120-verifier-configuration-codex.md) : Aucune.
- [OPS-121 — Adapter les contrôles avant la migration des conventions](../tasks/OPS-121-adapter-controles-conventions.md) : Aucune.
- [OPS-122 — Migrer les README vers les conventions techniques](../tasks/OPS-122-migrer-readme-conventions.md) : OPS-121, commit validé.

Les cartes couvrent les six axes confirmés. OPS-121 précède OPS-122 et appartient à la même livraison. La compatibilité du contrôle final avec la base doit être démontrée ; elle n’est pas acquise. Les dépendances indiquées sont des tâches à valider, sans SHA inventé. La migration de la configuration conserve l’emplacement comme option à examiner, sans décision imposée. Aucun travail d’implémentation, verdict ou commit n’a été effectué.

Précision humaine : le déplacement des README et l’adaptation des contrôles documentaires, du registre, des liens et de leurs tests sont consignés dans la même tâche OPS-122. OPS-121 reste la tâche préalable de contrôle de contribution demandée avant la migration.

## Déclaration de contribution

```contribution-json
{
  "version": 1,
  "corrections": [
    {
      "chemins": [
        "Makefile",
        "codebase-integrity/domaines/construction-livraison/scripts/check_runtime.py",
        "codebase-integrity/domaines/construction-livraison/scripts/environment.py",
        "codebase-integrity/domaines/construction-livraison/scripts/worktrees.py",
        "codebase-integrity/domaines/construction-livraison/tests/test_environment.py",
        "codebase-integrity/domaines/construction-livraison/tests/test_layer_routing.py",
        "codebase-integrity/domaines/construction-livraison/tests/test_worktrees.py",
        "infra/config/layer-routing.json",
        "infra/config/layers.json",
        "infra/make/Makefile.ai-development-engineering",
        "infra/make/Makefile.dev",
        "infra/scripts/check-dashboard-lane.py",
        "infra/scripts/demand_environment.py",
        "infra/scripts/fixture_container.py",
        "infra/scripts/lanes.py",
        "infra/tests/test_lanes.py"
      ],
      "convention": "codebase-integrity/README.md#worktrees-et-environnements",
      "controles": [
        "codebase-integrity/domaines/construction-livraison/tests/test_worktrees.py",
        "infra/tests/test_lanes.py"
      ]
    },
    {
      "chemins": [
        "codebase-integrity/domaines/construction-livraison/scripts/check_contributions.py",
        "codebase-integrity/domaines/construction-livraison/scripts/contribution.py",
        "codebase-integrity/domaines/construction-livraison/tests/test_contributions.py"
      ],
      "convention": "codebase-integrity/README.md#contributions",
      "controles": [
        "codebase-integrity/domaines/construction-livraison/tests/test_contributions.py"
      ]
    }
  ],
  "accompagnements": [
    {
      "chemins": [
        "dev-book/tasks/OPS-120-verifier-configuration-codex.md",
        "dev-book/tasks/OPS-122-migrer-readme-conventions.md",
        "AGENTS.md",
        "codebase-integrity/README.md",
        "codebase-integrity/conventions.json",
        "docs/1.getting-started/worktrees.md",
        "docs/2.architecture/14.site-layers.md",
        "docs/controles/controle-contributions.md",
        "docs/controles/executer-controles.md",
        "docs/controles/perimetre-controles-frontend.md"
      ],
      "motif": "Actualiser les conventions, le registre et les guides pour les changements de la demande"
    }
  ],
  "sans_correction": ""
}
```
