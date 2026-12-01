# OPS-122 — Migrer les README vers les conventions techniques

- Demande : DEM-032
- Type : consolidation
- Couche : devops
- Session de création : `01a22d27-4c97-7b00-8804-fcf4c6af1b40`
- Branche : `demands/DEM-032-legacy-conventions`
- Worktree : `.`
- État : proposée, vérification humaine en attente.
- Chemins autorisés : docs/10.conventions-techniques ; docs/index.md ; docs/README.md ; codebase-integrity/README.md ; codebase-integrity/conventions.json ; codebase-integrity/domaines/fiabilite-verifications/scripts/check_docs.py ; codebase-integrity/domaines/fiabilite-verifications/scripts/check_readmes.py ; codebase-integrity/domaines/fiabilite-verifications/scripts/check_registry.py ; leurs tests et fixtures ; dev-book/README.md ; infra/README.md ; webapp/base ; webapp/dashboard/README.md ; webapp/schemas/README.md ; webapp/server/README.md ; webapp/services/README.md ; webapp/shared/README.md ; webapp/sites ; AGENTS.md ; README.md ; documentation et contrôles de liens associés ; TEST.md si nécessaire.
- Dépendances : OPS-121, commit validé.

## Résultat et critères

Migrer les 23 README non racine inventoriés, conserver leurs responsabilités et conventions, leurs titres et ancres utiles et adapter les règles devenues fausses, la navigation, le registre et les liens actifs. Nommer selon le dossier parent, prévenir les collisions ; préserver le README racine comme source et les traces historiques. Comparer les contenus avant/après et vérifier liens et ancres ; revue humaine du sens et des éventuelles adaptations.

Dans cette même tâche et son commit, adapter les contrôles documentaires, de registre et de liens ainsi que leurs tests et fixtures aux fichiers déplacés et aux nouvelles règles. Vérifier les cas valides et les écarts : fichier ou ancre absente, lien invalide, collision et référence à un ancien emplacement. Mettre à jour `TEST.md` si les commandes changent.

Exécuter les contrôles rapides adaptés dans le worktree et vérifier `TEST.md` si un test change. Les tests lourds et les services sont à lancer par l’humain. Consigner les preuves et limites avant présentation du changement.

## Réalisation et preuves

Non commencée.

## Verdict humain

Aucun verdict humain.

## Commits

Aucun commit de tâche.
