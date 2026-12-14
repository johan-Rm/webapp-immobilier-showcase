# OPS-152 — Rejouer les contrôles GitHub localement

- Demande : [DEM-044](../demand/DEM-044-consolidation-taches-vscode.md)
- Session de création : `945ee6dd-4fd8-4da0-9333-49977603c552`
- Conversation : `30ba8428-e939-42e9-8a3f-c3afe09c03d8`
- Couche : devops
- Branche : `demands/DEM-044-consolidation-taches-vscode`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-044-consolidation-taches-vscode`
- État : vérifiée et validée humainement
- Chemins autorisés : `infra/scripts/run-local-ci.sh`, `docs/3.application/ci-conventions-validation.md`
- Dépendances : aucune.

## Résultat et critères

- Aligner les points d’entrée Make et leur portée sur les workflows : qualité, conventions, architecture, sécurité, tests applicatifs, contrats, couverture, vérificateurs, builds et fixtures SSR, Playwright et charge k6. Respecter les contrôles transversaux et identifier les extensions propres au parcours local.
- Exécuter avec Chromium les scénarios Playwright des trois cibles (Showcase, Client 2 et dashboard), sans substitution. Utiliser des fixtures isolées et ne nettoyer que celles du lancement, y compris si un contrôle échoue ou si l’exécution est interrompue.
- Conserver un journal unique par lancement et restituer le code global réellement renvoyé. Tester le succès, l’échec d’un contrôle, l’échec de journalisation et les interruptions ; vérifier l’absence de conflit entre lancements simultanés.
- Preuves attendues : matrice workflow/commande, trois rapports navigateur, résultat de charge, journaux et codes de sortie. Un scénario absent, un navigateur substitué, une fixture indisponible ou un contrôle échoué bloque. Les mesures sans seuil restent informatives.
- Hors périmètre : règles de PR, artefacts propres à GitHub et SonarQube distant. Documenter ces exclusions dans le guide CI.

## Réalisation et preuves

Le lanceur s’appuie sur la matrice des points d’entrée Make du
[guide CI](../../docs/3.application/ci-conventions-validation.md). Un projet
Compose et un journal sont attribués à chaque lancement ; un verrou empêche
deux CI de réutiliser en même temps les chemins de rapport du même worktree.
Chaque fixture tourne en boucle locale et est retirée avec ses ressources.

- Syntaxe Bash et `git diff --check` : réussis.
- Harnais temporaire : succès, échec d’un contrôle, échec du journal,
  rapport de charge absent, concurrence et interruption SIGTERM vérifiés.
- Second lancement pendant la CI Docker : refus (code 1, aucun contrôle),
  journal distinct `webapp/.tmp/quality/ci-local.2JXXwV/run.log`.
- Premier passage Docker, `webapp/.tmp/quality/ci-local.pTM1zE/run.log` :
  image, contrôles transversaux, matrices des trois cibles et composants
  Dashboard réussis. Chromium et k6 Showcase ont réussi, puis le passage a
  rendu 1 après une course avec la suppression automatique de Compose.
- Retrait Docker corrigé et contrôlé séparément : réussite quand la course
  disparaît, échec explicite si le conteneur ne disparaît pas.
- Rejeu Docker de la partie runtime avec le code corrigé, sans répéter les
  matrices : `webapp/.tmp/quality/ci-local.pW4gZA/run.log`, code 0.
  Les trois fixtures SSR ont répondu et Chromium a exécuté sans substitution
  4 scénarios Showcase, 2 Client 2 et 82 Dashboard. Le dossier contient les
  trois `*-playwright/index.html` et les trois `*-smoke-*/summary.json` k6.
  Aucun conteneur ni image du projet de ce rejeu ne subsiste.
- Pas de second passage intégral : matrices du premier passage et runtime
  du rejeu ciblé sont les preuves distinctes ; ni la tâche interactive
  VS Code/Agents ni la CI distante n’ont été exécutées.

## Verdict humain

Validation interactive explicite du contenu OPS-152 : « Valider et continuer ». La vérification finale de DEM-044 reste distincte.

Verdict final explicite : « Valider », dans la [vérification de DEM-044](../demand/DEM-044-consolidation-taches-vscode.md#vérification-et-verdict-final). L’exécution humaine de la CI locale complète sur la version présentée a terminé avec le code 0 (`webapp/.tmp/quality/ci-local.O98Xa5/run.log`). Les trois rapports Chromium et les trois résumés k6 sont présents ; la CI distante reste hors périmètre.

## Commits

Commit examiné : `d38b24da869b65d74e8e43ccfa3434b24a8805a8`.
