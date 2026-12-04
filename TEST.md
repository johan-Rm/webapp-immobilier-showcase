# Contrôles avant livraison

Depuis la racine du worktree, lancer le premier bloc puis attendre « Environnement de test prêt ». Lancer le second bloc dans un autre terminal. À la fin, arrêter les fixtures avec Ctrl+C dans le premier terminal.

## Terminal 1

```bash
git rev-parse HEAD
make checks-rebuild
make test-up
```

## Terminal 2

```bash
# 1. Cadre et traçabilité
make internal-tests-verifiers
make internal-tests-demand-management
make conventions-tests-docs

# 2. Outils tiers
make third-party-tests-lint GD_TARGET=showcase-immobilier
make third-party-tests-format GD_TARGET=showcase-immobilier
make third-party-tests-types GD_TARGET=showcase-immobilier
make third-party-tests-security GD_TARGET=showcase-immobilier

# 3. Conventions du projet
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
make conventions-tests-duplicates GD_TARGET=showcase-immobilier

# 4. Tests internes
make internal-tests-unit GD_TARGET=showcase-immobilier
make internal-tests-integration GD_TARGET=showcase-immobilier
make internal-tests-mutation GD_TARGET=showcase-immobilier
make internal-tests-coverage GD_TARGET=showcase-immobilier

# 5. Tests runtime
make runtime-tests-browser GD_TARGET=showcase-immobilier WEBAPP_BASE_URL=http://127.0.0.1:19856
make runtime-tests-load GD_TARGET=showcase-immobilier WEBAPP_BASE_URL=http://127.0.0.1:19856
make runtime-tests-lighthouse GD_TARGET=showcase-immobilier WEBAPP_BASE_URL=http://127.0.0.1:19856 PROFILE=desktop
make runtime-tests-lighthouse GD_TARGET=showcase-immobilier WEBAPP_BASE_URL=http://127.0.0.1:19856 PROFILE=mobile
```
