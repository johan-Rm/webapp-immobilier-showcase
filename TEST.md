# Contrôles avant livraison

Depuis la racine du worktree, lancer le bloc « Terminal 1 » et attendre « Environnement de test prêt ». Lancer le bloc « Terminal 2 » dans un autre terminal, puis arrêter les fixtures avec Ctrl+C dans le premier.

## Terminal 1

```bash
git rev-parse HEAD
make checks-rebuild
make test-up
```

## Terminal 2

```bash
# 1. Outils tiers
# 1.1. Outils locaux
make third-party-tests-lint GD_TARGET=showcase-immobilier
make third-party-tests-format GD_TARGET=showcase-immobilier
make third-party-tests-types GD_TARGET=showcase-immobilier
make third-party-tests-security GD_TARGET=showcase-immobilier

# 1.2. Outils distants — le verdict du Quality Gate est informatif
make third-party-tests-sonar GD_TARGET=showcase-immobilier

# 2. Conventions du projet
make conventions-tests-docs
make conventions-tests-frontend GD_TARGET=showcase-immobilier
make conventions-tests-types-placement GD_TARGET=showcase-immobilier
make conventions-tests-images GD_TARGET=showcase-immobilier
make conventions-tests-business-logic GD_TARGET=showcase-immobilier
make conventions-tests-script-setup GD_TARGET=showcase-immobilier
make conventions-tests-responsibilities GD_TARGET=showcase-immobilier
make conventions-tests-code-quality GD_TARGET=showcase-immobilier
make conventions-tests-solid GD_TARGET=showcase-immobilier
make conventions-tests-guards GD_TARGET=showcase-immobilier
make conventions-tests-services GD_TARGET=showcase-immobilier
make conventions-tests-architecture GD_TARGET=showcase-immobilier
make conventions-tests-contracts GD_TARGET=showcase-immobilier
make conventions-tests-functions GD_TARGET=showcase-immobilier
make conventions-tests-webapp-code-duplication-composables VERBOSE=1
make conventions-tests-webapp-code-duplication-logic VERBOSE=1
make conventions-tests-webapp-code-duplication-templates VERBOSE=1

# 3. Tests internes
make internal-tests-demand-management
make internal-tests-verifiers
make internal-tests-unit GD_TARGET=showcase-immobilier
make internal-tests-mutation GD_TARGET=showcase-immobilier
make internal-tests-with-coverage GD_TARGET=showcase-immobilier

# 4. Tests runtime
make runtime-tests-browser GD_TARGET=showcase-immobilier WEBAPP_BASE_URL=http://127.0.0.1:19856
make runtime-tests-load GD_TARGET=showcase-immobilier WEBAPP_BASE_URL=http://127.0.0.1:19856

make runtime-tests-lighthouse GD_TARGET=showcase-immobilier WEBAPP_BASE_URL=http://127.0.0.1:19856 PROFILE=desktop
make runtime-tests-lighthouse GD_TARGET=showcase-immobilier WEBAPP_BASE_URL=http://127.0.0.1:19856 PROFILE=mobile
```

Pour vérifier la restitution détaillée, ajouter `VERBOSE=1` aux commandes de gestion des demandes, de tests de vérificateurs et de conventions concernées, sans modifier la cible ni les prérequis. Par exemple : `make conventions-tests-frontend GD_TARGET=showcase-immobilier VERBOSE=1`.

Pour vérifier uniquement la sélection sans lancer d’analyse, utiliser `make third-party-tests-sonar-preview`. Voir le [guide SonarQube Cloud](docs/3.application/sonarqube-cloud.md) pour les prérequis.

## Où sont écrits les tests et les contrôles ?

Pour la cible Showcase, les numéros entre crochets correspondent aux blocs du terminal 2.

```text
.
├── infra/tests/                           [3] Tests du workflow AIDE
├── codebase-integrity/domaines/
│   ├── <domaine>/scripts/                 [2] Vérificateurs des conventions
│   └── <domaine>/tests/                   [3] Tests des vérificateurs
└── webapp/
    ├── server/                            [3] Tests serveur Bun et Vitest
    ├── services/ et shared/               [3] Tests des services et du code partagé
    ├── sites/showcase-immobilier/          [3] Tests du site, dont ses composables
    ├── tests/
    │   ├── layers/                        [3] Tests d’intégration des couches
    │   └── e2e/                           [4] Parcours Playwright
    └── scripts/
        ├── build/ et autres scripts/      [3] Tests de l’outillage applicatif
        └── quality/                       [1–4] Lanceurs, dont les outils tiers du bloc 1
            ├── load/                      [4] Scénario de charge k6
            └── lighthouse/                [4] Profils des audits desktop et mobile
```
