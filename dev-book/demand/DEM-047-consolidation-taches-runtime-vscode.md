# DEM-047 — Ajouter quatre tâches VS Code pour les tests runtime et reclasser la couverture

- Type : consolidation
- Session de création : `01a27886-3544-71a3-8ccd-b7bb50183cae`
- Branche : `demands/DEM-047-consolidation-taches-runtime-vscode`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-047-consolidation-taches-runtime-vscode`
- Session hôte : `4fd29728-a787-401f-82a3-b18d83b06036`
- État : implémentée, vérification finale à effectuer ; cadrage et arbitrage confirmés le 15 décembre 2026.

## Besoin et décisions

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

## Critères et cartes

| Carte | Couche | Résultat et preuve bloquante | Dépendance de réalisation |
| --- | --- | --- | --- |
| [OPS-160](../tasks/OPS-160-reclasser-couverture.md) | devops | Couverture uniquement en 3, quatre appels runtime en 4 ; comparaison des blocs et contrôle documentaire | Aucune |
| [OPS-161](../tasks/OPS-161-ajouter-taches-runtime-vscode.md) | devops | Quatre tâches conformes au tableau ; comparaison de la configuration et validation humaine | DEM-044 intégrée et disponible sur la branche |

## Vérification et livraison

Comparer ensemble la recette et les quatre tâches après les deux cartes, sans dépendance de réalisation entre elles. Aucun nouveau vérificateur permanent, aucune modification des tests, de la CI/CD, des seuils, des autres sites ou du scénario SaaS. Scores et latences informatifs ; erreurs techniques bloquantes. OPS-160 : classement validé par l’humain et contrôle documentaire réussi (4/4). Rebase autorisé sur bd2cafe4 : conflit de recette résolu en conservant develop, déjà conforme (sections 3 et 4). OPS-160 : 93670946 → 987e2a3c, traçabilité seule. OPS-161 : socle d95f5ecc intégré, comparaison réussie, configuration validée pour commit.

## Déclaration de contribution

```contribution-json
{
  "version": 1,
  "corrections": [],
  "accompagnements": [
    {
      "chemins": [".vscode/tasks.json"],
      "motif": "Exposer les quatre commandes du bloc runtime dans VS Code sans modifier leurs lanceurs."
    }
  ]
}
```
