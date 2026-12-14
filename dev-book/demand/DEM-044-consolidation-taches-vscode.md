# DEM-044 — Tâches VS Code pour Docker et la CI locale

- Type : consolidation.
- Session d’origine et d’analyse : `945ee6dd-4fd8-4da0-9333-49977603c552`.
- Conversation de découpage : `30ba8428-e939-42e9-8a3f-c3afe09c03d8`.
- État : vérifiée et validée humainement ; livraison non engagée.
- Branche : `demands/DEM-044-consolidation-taches-vscode`.
- Base examinée : `f0148b1d9f90cfb0814d73230061973f547bdd3b` (develop local, deux commits derrière la référence locale origin/develop au découpage).

## Besoin et décisions

Proposer quatre tâches dans VS Code et Agents depuis le dossier ouvert : site en développement (choix Showcase Immobilier / Client 2), site en SSR, dashboard et CI locale. Réutiliser Make et l’isolation existante, sans modifier la réutilisation des terminaux.

Arbitrage interactif : dans un worktree de demande, afficher un message si Client 2 en développement ou le site SSR est demandé. Ne rien lancer dans le checkout principal et ne pas ajouter de mode ni de cible Docker. Le dashboard SSR reste limité à la boucle locale ; le dashboard de demande utilise le mode développement.

Rejouer les contrôles exécutables localement, avec de vrais scénarios Playwright sur les trois cibles. Conserver un journal par exécution et son code de sortie. Distinguer les contrôles distants, notamment les règles de PR et SonarQube. Reprendre les deux ajustements de cadrage préexistants dans un commit distinct.

## Cartes et dépendances

| Carte | Portée | Dépendances |
| --- | --- | --- |
| [OPS-151](../tasks/OPS-151-taches-vscode-docker.md) | Tâches, isolation Docker et documentation des adresses | Recette de la tâche CI après OPS-152 |
| [OPS-152](../tasks/OPS-152-rejouer-ci-locale.md) | Exécution locale, parité avec la CI et preuves | Aucune |
| [OPS-153](../tasks/OPS-153-ajustements-cadrage.md) | Reprise des deux ajustements de cadrage | Aucune |

### Déclaration structurée de contribution

| Carte | Couche | Fichiers autorisés |
| --- | --- | --- |
| OPS-151 | devops | `.vscode/tasks.json`, `infra/docker/docker-compose.dashboard.yml`, `infra/make/Makefile.ai-development-engineering`, `docs/1.getting-started/demandes-et-taches.md` |
| OPS-152 | devops | `infra/scripts/run-local-ci.sh`, `docs/3.application/ci-conventions-validation.md` |
| OPS-153 | devops | `.codex/config.toml`, `docs/1.getting-started/dev-book.md` |

## Vérification et livraison

Le brouillon du checkout principal (`tmp/demande-consolidation-taches-vscode.md`) conserve l’analyse des six workflows, la matrice des modes et les traces du prototype. Le journal d’essai du 14 décembre indique trois suites navigateur réussies et une sortie globale à 0 ; il ne valide ni la parité complète ni la future implémentation. Le prototype et les deux ajustements restent dans le checkout principal, sans transfert à cette étape.

Références : [conventions d’infrastructure](../../docs/10.conventions-techniques/infra/README.md#exécution-des-contrôles-du-projet), [guide CI](../../docs/3.application/ci-conventions-validation.md), [guide Nginx](../../docs/1.getting-started/nginx-local.md).

Aucun test exécuté en analyse. Aucun verdict d’implémentation, commit de tâche ni livraison.

### Vérification et verdict final

L’humain a exécuté la CI locale complète dans le worktree DEM-044 sur la version présentée `7ca4f5866665e0b6d378f686ff5a3738adf70696`. Le journal `webapp/.tmp/quality/ci-local.O98Xa5/run.log` confirme le code 0 ; trois rapports Chromium et trois résumés k6 sont présents. Le SHA est celui du worktree vérifié ; le journal lui-même ne l’imprime pas.

L’humain a confirmé les démarrages et les refus attendus dans le worktree DEM-044 (« Oui, tout fonctionne »). Les modes du checkout principal n’ont pas fait l’objet d’une attestation distincte. Les contrôles propres à GitHub et SonarQube distant ne sont pas couverts par cette exécution locale.

Verdict final explicite : « Valider » les trois cartes présentées, sans engager la livraison.

| Carte | Commit examiné |
| --- | --- |
| OPS-151 | `0198131b789f2e9f8c7ce8ff7e31f296bc6b0519` |
| OPS-152 | `d38b24da869b65d74e8e43ccfa3434b24a8805a8` |
| OPS-153 | `7ca4f5866665e0b6d378f686ff5a3738adf70696` |

Aucun test automatisé n’était reporté ; aucun commit de tests n’a été créé.
