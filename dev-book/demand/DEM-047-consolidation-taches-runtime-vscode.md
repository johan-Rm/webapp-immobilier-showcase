# DEM-047 — Rendre les tests runtime autonomes et harmoniser les commandes Make et les noms Docker

- Type : consolidation
- Session de création : `01a27886-3544-71a3-8ccd-b7bb50183cae`
- Branche : `demands/DEM-047-consolidation-taches-runtime-vscode`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-047-consolidation-taches-runtime-vscode`
- Session hôte : `4fd29728-a787-401f-82a3-b18d83b06036`
- État : validée par l’humain le 16 décembre 2026, prête pour livraison.

## Périmètre initial — historique avant recadrage

Dans [TEST.md](../../TEST.md), déplacer une seule fois `make internal-tests-with-coverage GD_TARGET=showcase-immobilier` du bloc runtime au bloc interne. Le [lanceur de couverture](../../webapp/scripts/quality/coverage.ts) utilise les plans internes sans application démarrée. La [convention infra](../../docs/10.conventions-techniques/infra/README.md#exécution-des-contrôles-du-projet) réserve le runtime aux contrôles sur application démarrée.

Depuis VS Code, lancer chaque contrôle séparément depuis la racine ouverte. Ajouter à chaque commande ci-dessous `GD_TARGET=showcase-immobilier WEBAPP_BASE_URL=http://127.0.0.1:19856`. L’utilisateur lance une seule fois `make test-up` et attend « Environnement de test prêt ». Les tâches ne démarrent ni n’arrêtent le serveur et rendent visibles résultats et erreurs dans le terminal.

| Libellé exact | Commande hors paramètres communs |
| --- | --- |
| Tests runtime : Audit mobile (Lighthouse) | `make runtime-tests-lighthouse PROFILE=mobile` |
| Tests runtime : Audit ordinateur (Lighthouse) | `make runtime-tests-lighthouse PROFILE=desktop` |
| Tests runtime : Montée en charge (k6) | `make runtime-tests-load` |
| Tests runtime : Parcours utilisateur (Playwright) | `make runtime-tests-browser` |

## Analyse et arbitrage

Base develop : `f0148b1d9f90cfb0814d73230061973f547bdd3b`. Recherche statique des cibles et des références à la configuration VS Code hors historique et copies de travail. La seule recette active concernée contient déjà les quatre appels attendus. Le [Makefile](../../infra/make/Makefile.dev) fournit les cibles et le port par défaut. Le [contrôle documentaire](../../codebase-integrity/domaines/fiabilite-verifications/scripts/check_docs.py) vérifie notamment syntaxe, cibles, démarrage unique et origine des appels présents, pas leur classement ni leur exhaustivité. Les contrôles de noms, de présentation et du [plan CI](../../webapp/scripts/quality/ci-plan.vitest.ts) ne garantissent pas la parité avec VS Code.

La base initiale ne contient pas encore la configuration de tâches de DEM-044. Sa branche observée à `cefd8e9c` ajoute quatre tâches Docker/CI et modifie aussi la recette. Ce repère ne prouve pas l’intégration. Décision humaine : attendre le socle intégré pour la seconde carte plutôt que créer deux versions concurrentes. Ne pas importer le prototype non suivi du dépôt principal. Préserver les tâches et entrées existantes, hors paramètres imposés aux quatre ajouts.

Les décisions suivantes remplacent le démarrage manuel obligatoire, le port fixe et les exclusions incompatibles du périmètre initial.

## Recadrage du 16 décembre 2026 — autonomie des tests

Conserver le reclassement de la couverture parmi les tests internes et les quatre tâches Showcase Immobilier (Lighthouse mobile et ordinateur, k6, Playwright). Remplacer le prérequis manuel et l’échec attendu sans serveur : chaque contrôle doit fonctionner seul en terminal comme en un clic dans VS Code.

Piloter le cycle dans Make via les mécanismes existants. Utiliser le port réservé au worktree plutôt que 19856 en dur. Réutiliser uniquement un serveur prêt de la bonne demande et cible, sans le reconstruire ni l’arrêter. Sinon reconstruire l’image, démarrer le serveur et attendre sa disponibilité. Signaler un échec de démarrage ou un port occupé par un tiers sans perturber celui-ci. Nettoyer uniquement le serveur créé pour le contrôle, y compris en cas d’erreur ou d’interruption.

Vérifier les quatre lancements à froid et sur serveur partagé, la conservation du résultat du test, le nettoyage et l’isolation entre demandes. À analyser : concurrence, URL explicite et compatibilité hors worktree. Adapter la recette et les preuves de validation. Les résultats précédents ne valident pas ce nouveau comportement.

### Harmonisation Make et Docker

Les alias quality et checks se doublonnent. Les serveurs lancés par test-up et demand-test-up ne suivent pas la même convention de nommage. TARGET=site et GD_TARGET=showcase-immobilier désignent le même site.

Retenir checks-image-prepare et checks-image-rebuild pour l’image, demand-up/down pour les prévisualisations et demand-test-up/down/status pour les tests. Mutualiser les mécanismes existants, sans troisième famille de serveurs. Migrer les usages avant suppression des doublons, y compris documentation, VS Code, contrôles et CI/CD. Préserver les usages hors worktree.

### Critères observables

- Un paramètre public TARGET avec les identifiants showcase-immobilier, client2-immobilier et dashboard pour les opérations compatibles. GD_TARGET reste interne si nécessaire. Une cible non prise en charge échoue explicitement.
- Exemples : gd-dem-046-showcase-immobilier-nginx-1 et gd-dem-046-dashboard-runtime-server. Conserver les suffixes natifs Compose, sans empreinte visible ni titre du worktree.
- Démarrage, découverte des URL, état et arrêt identifient la bonne demande et la bonne cible. Détecter un autre clone avant toute réutilisation ou suppression. Prévoir la transition des anciens noms et vérifier la coexistence des demandes.

### Point ouvert

Client 2 : conserver ses usages techniques existants ou étendre la prévisualisation et VS Code ? Aucune extension implicite avant arbitrage.

## Critères et cartes

| Carte | Couche | Résultat et preuve bloquante | Dépendance de réalisation |
| --- | --- | --- | --- |
| [OPS-160](../tasks/OPS-160-reclasser-couverture.md) | devops | Couverture uniquement en 3, quatre appels runtime en 4 ; comparaison des blocs et contrôle documentaire | Aucune |
| [OPS-161](../tasks/OPS-161-ajouter-taches-runtime-vscode.md) | devops | Quatre tâches conformes au tableau ; comparaison de la configuration et validation humaine | DEM-044 intégrée et disponible sur la branche |
| [OPS-162](../tasks/OPS-162-autonomiser-runtime-harmoniser-make-docker.md) | devops | 8/8 lancements réussis, nettoyage vérifié ; migration simulée, tests adaptés et parcours VS Code validés | OPS-161 |

## Vérification et livraison — historique initial

Comparer ensemble la recette et les quatre tâches après les deux cartes, sans dépendance de réalisation entre elles. Aucun nouveau vérificateur permanent, aucune modification des tests, de la CI/CD, des seuils, des autres sites ou du scénario SaaS. Scores et latences informatifs ; erreurs techniques bloquantes. OPS-160 : classement validé par l’humain et contrôle documentaire réussi (4/4). Rebase autorisé sur bd2cafe4 : conflit de recette résolu en conservant develop, déjà conforme (sections 3 et 4). OPS-160 : 93670946 → 987e2a3c, traçabilité seule. OPS-161 : socle d95f5ecc intégré, comparaison réussie, configuration validée pour commit.

## Verdict final du 16 décembre 2026

Validation humaine explicite de toute la demande : OPS-160 (218de9b1), OPS-161 (e18d2068), OPS-162 (e95eba90) et tests (c8ad4d56). Version examinée : e95eba90 avec le diff des quatre fichiers de tests, vérifié identique avant commit.

- Recette humaine : 35 bilans réussis, quatre tâches VS Code confirmées. Traitement SonarQube réussi ; Quality Gate indisponible, informatif.
- Vérification ciblée : 134 tests réussis (35 infrastructure, 32 documentation et catalogue, 67 Vitest). Les quatre échecs initiaux sont résolus. Migration des anciens noms simulée, non vérifiée sur des prévisualisations réelles.

## Déclaration de contribution

```contribution-json
{
  "version": 1,
  "corrections": [],
  "accompagnements": [
    {
      "chemins": [".vscode/tasks.json"],
      "motif": "Exposer les quatre commandes du bloc runtime dans VS Code avec orchestration par Make selon le recadrage."
    }
  ]
}
```
