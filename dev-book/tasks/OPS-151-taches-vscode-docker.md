# OPS-151 — Démarrer les environnements depuis VS Code

- Demande : [DEM-044](../demand/DEM-044-consolidation-taches-vscode.md)
- Session de création : `945ee6dd-4fd8-4da0-9333-49977603c552`
- Conversation : `30ba8428-e939-42e9-8a3f-c3afe09c03d8`
- Couche : devops
- Branche : `demands/DEM-044-consolidation-taches-vscode`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-044-consolidation-taches-vscode`
- État : vérifiée et validée humainement
- Chemins autorisés : `.vscode/tasks.json`, `infra/docker/docker-compose.dashboard.yml`, `infra/make/Makefile.ai-development-engineering`, `docs/1.getting-started/demandes-et-taches.md`
- Dépendances : aucune pour réaliser ; recette de la tâche CI après [OPS-152](OPS-152-rejouer-ci-locale.md).

## Résultat et critères

- Exposer les quatre tâches. Dans le checkout principal, vérifier que le choix Client 2 transmet `client2-immobilier` et que les routes SSR atteignent chacun des deux sites derrière le proxy.
- En worktree de demande, reprendre `demand-up TARGET=site` pour Showcase et `TARGET=dashboard` pour le dashboard en développement. Refuser Client 2 en développement et site SSR avant tout démarrage, sans repli. La tâche CI s’exécute depuis le dossier ouvert.
- Garder le dashboard SSR du checkout principal en boucle locale. Identifier le site servi ; documenter les adresses exactes et les ports affichés par `make demand-ports`, y compris les routes derrière le proxy.
- Hors périmètre : nouvelles cibles Docker, changement des ports par défaut ou de la réutilisation des terminaux.

Contrôle prévu : comparer de façon déterministe les commandes selon le dossier et le choix, puis faire la recette VS Code/Agents. Relever les messages de refus, l’absence de lancement, les ports, les réponses HTTP et la liaison du dashboard SSR. Un routage erroné, un repli ou une publication hors boucle locale bloque la carte.

## Réalisation et preuves

Quatre tâches visibles dans VS Code et Agents, avec exécution depuis le dossier
ouvert. Client 2 transmet `client2-immobilier` ; deux modes non pris en charge
en worktree de demande sont refusés sans exécuter Make. Le dashboard SSR
publie uniquement sur la boucle locale. Le guide indique les hôtes derrière
le proxy et la lecture des ports publiés.

- Harnais Python temporaire : huit routages simulés conformes, dont deux refus
  sans appel Make ; présence dans Agents, dossier de travail et commande CI
  vérifiés dans la configuration.
- `docker compose config --no-env-resolution --format json` (fusion des fichiers
  développement et dashboard avec `.env.example`) : publication Nginx unique
  sur `127.0.0.1`, confirmée sans démarrage.
- `make -n demand-ports` et `git diff --check` : réussis.
- Recette interactive VS Code/Agents, réponses HTTP réelles et quatrième tâche
  après OPS-152 : non exécutées. Le worktree n’a pas de `webapp/.env` ; aucune
  configuration privée n’a été créée ou lue pour ces contrôles.

## Verdict humain

Validation interactive explicite du contenu OPS-151 : « Valider et continuer ». Inclusion des quatre fiches de cadrage également validée. La vérification finale de DEM-044 reste distincte.

Verdict final explicite : « Valider », dans la [vérification de DEM-044](../demand/DEM-044-consolidation-taches-vscode.md#vérification-et-verdict-final). Les démarrages et refus du worktree DEM-044 ont été confirmés par l’humain ; les modes du checkout principal ne sont pas attestés séparément. La tâche de CI a été vérifiée par l’exécution intégrale rapportée dans la demande.

## Commits

Commit examiné : `0198131b789f2e9f8c7ce8ff7e31f296bc6b0519`.
