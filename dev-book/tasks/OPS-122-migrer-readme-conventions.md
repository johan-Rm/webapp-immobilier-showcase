# OPS-122 — Migrer les README vers les conventions techniques

## Révision du cadrage — 1 décembre 2026

La décision humaine remplace la destination et les critères de migration ci-dessous : chaque README non racine dispose d'un fichier réel `README.md` dans un sous-dossier dédié de `docs/10.conventions-techniques/` et d'un lien symbolique à son emplacement d'origine ; le README racine reste un fichier normal. Conserver les contenus et résoudre les collisions par des sous-dossiers. Adapter dans cette même tâche les règles, le registre, les contrôles, les liens, les index et leurs tests ; examiner les systèmes et outils qui utilisent les liens symboliques. Ne pas contrôler l'existence ni le contenu de `dev-book/`, y compris son lien README : son fonctionnement est constaté par une revue humaine. Les autres liens autorisés doivent être relatifs, rester dans le dépôt et pointer vers leur cible attendue ; les liens cassés, extérieurs ou imprévus doivent être refusés. Préserver les fonctions de contrôle sans rapport avec le journal. Les preuves historiques ci-dessous restent celles de l'ancienne solution et ne valident pas cette révision.

Réalisation complémentaire : 23 documents ont été déplacés dans des sous-dossiers et les liens symboliques créés. Les références et le contrôle documentaire ont été adaptés. `make conventions-tests-docs` réussit ses trois étapes et les 122 tests Python des vérificateurs réussissent. La compatibilité des liens symboliques avec tous les environnements, notamment Windows et les interfaces distantes, reste à examiner humainement. Ces résultats ne valent pas verdict humain.

- Demande : DEM-032
- Type : consolidation
- Couche : devops
- Session de création : `01a22d27-4c97-7b00-8804-fcf4c6af1b40`
- Branche : `demands/DEM-032-legacy-conventions`
- Worktree : `.`
- État : implémentée, vérification humaine en attente.
- Chemins autorisés : docs/10.conventions-techniques ; docs/index.md ; docs/README.md ; codebase-integrity/README.md ; codebase-integrity/conventions.json ; codebase-integrity/domaines/fiabilite-verifications/scripts/check_docs.py ; codebase-integrity/domaines/fiabilite-verifications/scripts/check_readmes.py ; codebase-integrity/domaines/fiabilite-verifications/scripts/check_registry.py ; leurs tests et fixtures ; dev-book/README.md ; infra/README.md ; webapp/base ; webapp/dashboard/README.md ; webapp/schemas/README.md ; webapp/server/README.md ; webapp/services/README.md ; webapp/shared/README.md ; webapp/sites ; AGENTS.md ; README.md ; documentation et contrôles de liens associés ; TEST.md si nécessaire.
- Dépendances : OPS-121, commits `5e7c0c048fa35d3927339803633bad86a2b81429` et `ad46947485403a5a20224afb89a0db40ee2eba0e` ; vérification humaine reportée en fin de demande.

## Résultat et critères

Migrer les 23 README non racine inventoriés, conserver leurs responsabilités et conventions, leurs titres et ancres utiles et adapter les règles devenues fausses, la navigation, le registre et les liens actifs. Nommer selon le dossier parent, prévenir les collisions ; préserver le README racine comme source et les traces historiques. Comparer les contenus avant/après et vérifier liens et ancres ; revue humaine du sens et des éventuelles adaptations.

Dans cette même tâche et son commit, adapter les contrôles documentaires, de registre et de liens ainsi que leurs tests et fixtures aux fichiers déplacés et aux nouvelles règles. Vérifier les cas valides et les écarts : fichier ou ancre absente, lien invalide, collision et référence à un ancien emplacement. Mettre à jour `TEST.md` si les commandes changent.

Exécuter les contrôles rapides adaptés dans le worktree et vérifier `TEST.md` si un test change. Les tests lourds et les services sont à lancer par l’humain. Consigner les preuves et limites avant présentation du changement.

## Réalisation et preuves

Les 23 README non racine sont déplacés vers les conventions techniques ; le README racine reste présent. Les liens actifs, le registre, les règles documentaires et les contrôles correspondants sont adaptés dans cette tâche. Les liens de traces historiques pointent vers les nouveaux emplacements sans supprimer leur contenu.

La comparaison avec `ad46947485403a5a20224afb89a0db40ee2eba0e` retrouve 20 contenus identiques ; les documents de documentation, du dev-book et de Codebase Integrity sont adaptés aux nouvelles règles. Tests ciblés : `test_docs.py` 31 réussites, `test_readmes.py` 12 réussites, `test_registry.py` 8 réussites, `test_frontend_paths.py` 2 réussites. `make conventions-tests-docs` réussit ses 4 étapes ; le registre indique 15 domaines et 22 conventions. Ces contrôles ne prouvent pas la conservation sémantique complète, à relire humainement.

Le contrôle Dev Book a d’abord refusé une carte historique dont seul le lien changeait, en raison de son ancien verdict non structuré. Le contrôle conserve désormais ce verdict uniquement lorsque toutes les autres informations restent identiques ; les liens sont vérifiés séparément. Deux tests ciblés et `make conventions-tests-devbook` réussissent après correction.

Le contrôle exige en outre que le contenu entier du verdict reste identique, y compris les cibles des liens qui s’y trouvent. Un test dédié refuse une modification de lien à l’intérieur du verdict.

## Verdict humain

Aucun verdict humain.

## Commits

Aucun commit de tâche.
