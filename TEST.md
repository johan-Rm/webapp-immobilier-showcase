# Contrôles avant livraison

Depuis la racine, reconstruire l’image avant les contrôles internes. Les quatre contrôles runtime démarrent et arrêtent leur propre serveur si nécessaire. Pour partager un serveur, lancer `make demand-test-up TARGET=showcase-immobilier` dans un autre terminal et l’arrêter avec Ctrl+C après les contrôles.

```bash
git rev-parse HEAD
make checks-image-rebuild

# 1. Outils tiers
# 1.1. Outils locaux
make third-party-tests-lint TARGET=showcase-immobilier
make third-party-tests-format TARGET=showcase-immobilier
make third-party-tests-types TARGET=showcase-immobilier
make third-party-tests-security TARGET=showcase-immobilier

# 1.2. Outils distants — le verdict du Quality Gate est informatif
make third-party-tests-sonar TARGET=showcase-immobilier

# 2. Conventions du projet
make conventions-tests-docs
make conventions-tests-frontend TARGET=showcase-immobilier
make conventions-tests-types-placement TARGET=showcase-immobilier
make conventions-tests-images TARGET=showcase-immobilier
make conventions-tests-business-logic TARGET=showcase-immobilier
make conventions-tests-script-setup TARGET=showcase-immobilier
make conventions-tests-responsibilities TARGET=showcase-immobilier
make conventions-tests-code-quality TARGET=showcase-immobilier
make conventions-tests-solid TARGET=showcase-immobilier
make conventions-tests-guards TARGET=showcase-immobilier
make conventions-tests-services TARGET=showcase-immobilier
make conventions-tests-architecture TARGET=showcase-immobilier
make conventions-tests-contracts TARGET=showcase-immobilier
make conventions-tests-functions TARGET=showcase-immobilier
make conventions-tests-webapp-code-duplication-composables VERBOSE=1
make conventions-tests-webapp-code-duplication-logic VERBOSE=1
make conventions-tests-webapp-code-duplication-templates VERBOSE=1

# 3. Tests internes
make internal-tests-demand-management
make internal-tests-integrity-protection VERBOSE=1
make internal-tests-verifiers
make internal-tests-unit TARGET=showcase-immobilier
make internal-tests-mutation TARGET=showcase-immobilier
make internal-tests-with-coverage TARGET=showcase-immobilier

# 4. Tests runtime
make runtime-tests-browser TARGET=showcase-immobilier
make runtime-tests-load TARGET=showcase-immobilier

make runtime-tests-lighthouse TARGET=showcase-immobilier PROFILE=desktop
make runtime-tests-lighthouse TARGET=showcase-immobilier PROFILE=mobile
```

Pour vérifier la restitution détaillée, ajouter `VERBOSE=1` aux commandes de gestion des demandes, de tests de vérificateurs et de conventions concernées, sans modifier la cible ni les prérequis. Par exemple : `make conventions-tests-frontend TARGET=showcase-immobilier VERBOSE=1`.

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
