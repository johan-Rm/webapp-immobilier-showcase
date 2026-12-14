# OPS-152 — Rejouer les contrôles GitHub localement

- Demande : [DEM-044](../demand/DEM-044-consolidation-taches-vscode.md)
- Session de création : `945ee6dd-4fd8-4da0-9333-49977603c552`
- Conversation : `30ba8428-e939-42e9-8a3f-c3afe09c03d8`
- Couche : devops
- Branche : `demands/DEM-044-consolidation-taches-vscode`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-044-consolidation-taches-vscode`
- État : prête
- Chemins autorisés : `infra/scripts/run-local-ci.sh`, `docs/3.application/ci-conventions-validation.md`
- Dépendances : aucune.

## Résultat et critères

- Aligner les points d’entrée Make et leur portée sur les workflows : qualité, conventions, architecture, sécurité, tests applicatifs, contrats, couverture, vérificateurs, builds et fixtures SSR, Playwright et charge k6. Respecter les contrôles transversaux et identifier les extensions propres au parcours local.
- Exécuter avec Chromium les scénarios Playwright des trois cibles (Showcase, Client 2 et dashboard), sans substitution. Utiliser des fixtures isolées et ne nettoyer que celles du lancement, y compris si un contrôle échoue ou si l’exécution est interrompue.
- Conserver un journal unique par lancement et restituer le code global réellement renvoyé. Tester le succès, l’échec d’un contrôle, l’échec de journalisation et les interruptions ; vérifier l’absence de conflit entre lancements simultanés.
- Preuves attendues : matrice workflow/commande, trois rapports navigateur, résultat de charge, journaux et codes de sortie. Un scénario absent, un navigateur substitué, une fixture indisponible ou un contrôle échoué bloque. Les mesures sans seuil restent informatives.
- Hors périmètre : règles de PR, artefacts propres à GitHub et SonarQube distant. Documenter ces exclusions dans le guide CI.

## Réalisation et preuves

À renseigner à la réalisation. Aucun contrôle exécuté à cette étape.

## Verdict humain

Aucun verdict humain.

## Commits

Aucun commit de tâche.
