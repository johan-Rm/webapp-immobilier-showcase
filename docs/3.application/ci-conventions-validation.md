# Conventions et validation continue

> Relier les règles documentées, leurs contrôles et leurs limites de vérification.

## Sources de référence

Les [conventions du socle](../10.conventions-techniques/base/README.md) portent les règles communes de Nuxt. Les [conventions de l’application web](../10.conventions-techniques/webapp/README.md) portent la qualité du code au-delà du frontend et l’audit des dépendances. Les [conventions d’exécution des contrôles](../10.conventions-techniques/infra/README.md#exécution-des-contrôles-du-projet) définissent les familles, les prérequis et les garanties de restitution. Le [contrat documentaire](../10.conventions-techniques/docs/README.md) décrit la structure des sources.

Pour examiner les détails d’un contrôle enveloppé par Make, passer `VERBOSE=1`. Les garanties et les exceptions relèvent des conventions d’exécution ci-dessus.

La documentation explique les règles sans les recopier. La [recette de livraison](../../TEST.md) regroupe les commandes de vérification.

Consulter le manuel des contrôles avec `make codebase-integrity`, ou l’inventaire par domaine avec `make codebase-integrity VIEW=domains`. Ces deux vues n’exécutent aucun contrôle. `make integrity-domains` reste disponible pour consulter le même inventaire ; un domaine sans convention recensée n’est pas évalué par cette vue.

## Règles et contrôles

Le [registre des conventions](../10.conventions-techniques/docs/README.md#registre-des-conventions) relie chaque convention à sa source et à ses contrôles. Les paramètres déclaratifs appartiennent aux règles YAML quand le moteur les utilise. Chaque règle possède un identifiant stable et un niveau de sévérité ; `requiresManualReview` distingue les détections à relire des écarts déterministes bloquants.

L’évolution d’une convention met à jour sa source, les paramètres et les tests du vérificateur dans la même consolidation. Les cas conformes, erreurs, exceptions et limites doivent être vérifiés ; une heuristique ne prouve pas l’adéquation métier.

Les vérificateurs, leurs paramètres et leurs tests sont rangés par domaine. Un domaine existe pour porter des contrôles, pas pour héberger sa propre documentation. Les utilitaires communs restent séparés ; les tests applicatifs restent dans leur couche, comme l’indique la [cartographie des contrôles](../../TEST.md#où-sont-écrits-les-tests-et-les-contrôles-).

### Graphe des dépendances

Le graphe illustre la règle d’[indépendance des services vis-à-vis des frameworks](../10.conventions-techniques/services/README.md#zéro-dépendance-framework). Il analyse les imports explicites et de types, avec résolution des alias partagés connus, et rapporte les modules, dépendances et imports non résolus. Un graphe vide ou une analyse interrompue ne constitue pas un résultat.

Le graphe ne couvre ni les auto-imports ni les imports issus des templates. Il n’introduit aucun interdit général de cycles ou de dépendances entre couches. Le vérificateur historique reste nécessaire tant que son remplacement n’est pas éprouvé sur le périmètre déclaré.

## Automatisation

Les workflows PR couvrent les trois cibles, avec installations verrouillées, tests applicatifs, conventions, contrats et builds SSR. Les contrôles de sécurité restent bloquants. La mutation pilote, la charge locale et Lighthouse se lancent à la demande ; leurs erreurs d’exécution bloquent et les mesures restent informatives tant que les budgets ne sont pas approuvés.

Sans URL, Make réutilise le serveur prêt du worktree et de la cible ou reconstruit l’image, démarre les fixtures puis les arrête après le contrôle. Un contrôle concurrent ou un port occupé provoque un refus. Avec `WEBAPP_BASE_URL` explicite, le demandeur fournit l’image et le serveur ; Make ne gère pas leur cycle de vie. Voir [les commandes des fixtures](../1.getting-started/demandes-et-taches.md#utiliser-les-fixtures-de-test).

Les fixtures simulent les dépendances distantes ; elles ne prouvent ni le fonctionnement d’une API réelle ni la qualité du déploiement de production. Un workflow configuré n’est réputé exécuté qu’après observation de son résultat distant.

## Rejouer la CI localement

Depuis la racine du checkout ouvert, lancer la tâche **Lancer la CI locale (Docker)**
dans VS Code ou Agents, ou exécuter `bash infra/scripts/run-local-ci.sh`.
Prévoir Docker Compose, Bash, Python 3, curl, flock et setsid. Le script reconstruit
l’image de contrôles, puis utilise des fixtures SSR isolées sans lancer la pile
de développement ni charger un fichier d’environnement privé.

| Workflow | Commandes Make rejouées | Portée |
| --- | --- | --- |
| Qualité | `third-party-tests-lint`, `third-party-tests-format`, `third-party-tests-types` | Trois cibles |
| Qualité, contrôles transversaux | `conventions-tests-architecture`, `third-party-tests-security` | Dépôt |
| Conventions | Contrôles `conventions-tests-*` du frontend, des types, images, composants, scripts, responsabilités, qualité, SOLID, gardes et services | Dépôt, sans matrice |
| Conventions, qualité du code source | `conventions-tests-functions` | Trois cibles |
| Conventions, duplication | `conventions-tests-webapp-code-duplication-composables`, `conventions-tests-webapp-code-duplication-logic`, `conventions-tests-webapp-code-duplication-templates` | Webapp, une fois hors matrice |
| Tests internes | `internal-tests-unit`, `internal-tests-integration`, `conventions-tests-contracts`, `internal-tests-coverage` ; `internal-tests-components` pour le dashboard | Trois cibles, sauf composants |
| Runtime | Serveur SSR isolé (build local), `runtime-tests-browser` (Chromium), `runtime-tests-load` (k6) | Trois cibles |
| AIDE | `conventions-tests-docs`, `internal-tests-verifiers` | Dépôt |

`internal-tests-demand-management` complète localement les contrôles du dépôt.
Les règles de PR, dont le contrôle des messages avec la politique de la base,
la publication des artefacts GitHub et SonarQube distant ne sont pas rejoués.

Chaque lancement annonce un dossier unique sous `webapp/.tmp/quality/`, avec
`run.log`, les journaux de démarrage et les rapports navigateur et charge
produits. Deux lancements dans le même dossier ne partagent pas les rapports :
le second est refusé avec un journal distinct. Le code de sortie affiché
distingue réussite, échec et interruption. Les latences k6 restent informatives ;
une erreur fonctionnelle, une fixture absente ou un échec navigateur bloque.

## Mesures à la demande

- **Mutation pilote** : muter une fonction pure dans une copie temporaire isolée, avec ses tests directs. Les tests et les contrats générés ne sont pas mutés. Refuser des tests initiaux en échec et toute mesure vide, incomplète ou interrompue. Le rapport donne les mutants détectés, survivants et non couverts, les erreurs, la durée et les fichiers non mesurables. Préserver les sources, arrêter uniquement les processus du contrôle et garder le score informatif tant qu’aucun budget n’a été approuvé. La mutation étendue est inactive.
- **Couverture Vitest Node** : le rapport informatif distingue les fichiers mesurés, non couverts et non mesurables. Un environnement non instrumenté n’est pas compté comme couvert.
- **Charge locale** : utiliser une origine de boucle locale explicite et des fixtures isolées, sans écriture sur un backend réel. Refuser les redirections, les origines étrangères et les contenus inattendus. Borner utilisateurs, itérations, durée et processus ; arrêter uniquement les conteneurs du contrôle. Les erreurs fonctionnelles ou d’exécution bloquent. Les latences et le matériel sont documentés sans engagement de capacité de production ; tout budget nécessite une revue humaine.
- **Charge SaaS** : la commande est inactive et ne lance aucune mesure. Le protocole est manuel, limité aux lectures métier sélectionnées via un BFF local, avec session protégée et rapports sans secrets ni contenus privés. Les temps ne distinguent pas Symfony du réseau et du BFF.
- **Lighthouse** : vérifier l’URL finale et le contenu des pages SSR du serveur de test, avec des sessions fictives isolées pour les pages privées. Verrouiller les versions de Lighthouse et du navigateur. Refuser toute erreur d’exécution et toute catégorie ou mesure absente. Effectuer trois observations par route et profil, conserver les rapports bruts et présenter leurs médianes et conditions de mesure. Les scores restent informatifs tant qu’aucun budget n’a été approuvé ; arrêter uniquement les processus du contrôle.

## Protection de l’intégrité

`make internal-tests-integrity-protection` compare les commits de la branche courante depuis sa divergence avec `develop` local, sans filtre de site. Les changements non commités sont exclus. Un renommage compte comme suppression et ajout.

Si la contribution touche `codebase-integrity/`, `AGENTS.md` à la racine ou `.github/agents/`, la branche `demands/DEM-NNN-sujet` doit correspondre à une seule demande de même identifiant dans la révision source. Déclarer dans cette demande la branche exacte et `Type : consolidation`. Sinon, le contrôle indique le motif et les chemins refusés. Sans changement protégé, il ne lit aucune demande.

Pour les PR vers `develop`, le workflow AIDE utilise les SHA de la PR et le vérificateur de la base. Seule la PR interne d’introduction DEM-049 est dispensée si la base ne contient pas encore le script. Les autres erreurs Git bloquent le contrôle. Ce dispositif prévient les erreurs de périmètre, pas une fausse déclaration volontaire.

Avec `VERBOSE=1`, la commande affiche les branches, le nombre de commits et de fichiers modifiés, les chemins protégés et le motif du verdict. Elle précise pourquoi la demande est ignorée ou indique son identifiant et son type lorsqu’ils sont disponibles.
