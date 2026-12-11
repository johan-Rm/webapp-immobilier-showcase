lets go c'est validé
# AGENTS.md

## 1. Contexte du projet
- Consultez le [README](README.md) pour comprendre le produit et le dépôt.

## 2. Documentation
- Avant modification, lisez le README racine et les conventions techniques applicables au dossier concerné.
- Appliquez les [conventions documentaires](docs/10.conventions-techniques/docs/README.md).
- Consultez l’[index documentaire](docs/index.md) selon la tâche.

## 3. Architecture et conventions
- Consultez les [standards d’architecture](docs/2.architecture/index.md) utiles à la tâche.
- Avant modification d’une page, consultez le [modèle de pages](docs/2.architecture/3.page-layout-screen-model.md).
- Appliquez les [conventions techniques du projet](docs/10.conventions-techniques/index.md) et consultez le [guide des contrôles](docs/3.application/ci-conventions-validation.md).

## 4. Agents et orchestration
- Ne déléguez que sur demande explicite de l’utilisateur.
- Appliquez le skill AIDE correspondant à l’étape demandée, sans enchaîner automatiquement la suivante.

## 5. Responsabilités et restrictions
- Respectez les instructions explicites, le périmètre et le travail existant.
- Soumettez les décisions structurantes et les extensions de périmètre à l’humain.
- Réservez la modification des instructions des agents et des contrôles Codebase Integrity aux consolidations.
- Préservez les modifications, worktrees, `.env` et données existants.
- N’utilisez pas stash, `reset --hard`, force-push ou suppression de worktree pour résoudre une situation.
- Ne rebasez pas une branche partagée ou occupée sans coordination.

## 6. Processus de développement
- Consultez la demande, les cartes et les [couches techniques des cartes](docs/1.getting-started/dev-book.md#couches-techniques-des-cartes).
- Utilisez un worktree et une branche dédiés par demande dès l’analyse : voir les [worktrees](docs/1.getting-started/demandes-et-taches.md).
- Préservez les anciens worktrees de couche et les traces historiques.
- Suivez les [conventions du dev-book](docs/10.conventions-techniques/dev-book/README.md) pour les demandes, cartes et sessions.
- Arrêtez une mission lorsque son worktree est occupé ou porte du travail étranger.

## 7. Tests et validation
### Contrôles et fin du travail
- Exécutez les contrôles adaptés depuis le worktree affecté et signalez leurs limites.
- Lorsqu’un test est créé ou modifié, vérifiez ses commandes manuelles dans [TEST.md](TEST.md) et actualisez-les si nécessaire.
- Distinguez les résultats automatisés des verdicts humains.
- Laissez à l’humain les tests CI/CD préalables, la revue de PR et le squash merge.
## 8. Git et traçabilité
- Utilisez `develop` pour l’intégration et `master` pour la production ; ne contribuez pas directement sur ces branches.
- Avant toute écriture, vérifiez le worktree, la branche, l’index et `git status --porcelain=v1 --untracked-files=all`.
- Demandez une autorisation explicite pour toute opération Git d’écriture hors de celles autorisées par l’étape AIDE.

## 9. Critères de finalisation
- Documentez les changements, contrôles, limites et preuves dans la carte.
- Avant une PR, vérifiez la plage complète contre la cible d’intégration et appliquez les contrôles adaptés.
- Considérez tout résultat inconnu comme non réussi et toute implémentation comme restant à valider par l’humain.
