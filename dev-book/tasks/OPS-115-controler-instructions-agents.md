# OPS-115 — Contrôler la convention des instructions

- Demande : DEM-031 ; type : consolidation ; couche : devops.
- Session de création : `01a22835-4260-78f2-a803-64addb9a632c`.
- Branche : `demands/DEM-031-instructions-agents` ; worktree : celui de DEM-031.
- État : changement validé par l’humain, commit en préparation.
- Chemins : `codebase-integrity/README.md`, `codebase-integrity/domaines/fiabilite-verifications/scripts/check_docs.py`, tests documentaires associés et leurs fixtures ; `TEST.md` si nécessaire.
- Dépendances : commit validé OPS-113 `4d02fc195604294c94e0cbe7682c066a070af82b`.

## Résultat et critères

Contrôler automatiquement l’unicité du fichier réellement présent dans le périmètre confirmé, les neuf rubriques dans l’ordre et le maximum de 50 lignes. Couvrir les cas conformes et les écarts, y compris fichier suivi supprimé, fichier supplémentaire non ignoré, lignes vides et titres manquants ou mal ordonnés. Respecter les exclusions documentées et adapter les fixtures concernées.

Conserver une vérification humaine pour le sens, les ambiguïtés et les duplications. Vérifier les commandes manuelles dans `TEST.md` et les adapter si nécessaire. Présenter les résultats avant commit et conserver les preuves dans cette carte.

## Réalisation et preuves

Le contrôle documentaire vérifie le fichier racine et les fichiers supplémentaires réellement présents, les titres H2 ordonnés et les lignes. Les tests couvrent notamment un fichier suivi supprimé, un fichier supplémentaire, les lignes vides et un titre différent. Le parcours reste celui de `git ls-files --cached --others --exclude-standard` ; les autres exclusions dépendent de Git et des conventions du dépôt.

`python3 -B -m unittest discover -s codebase-integrity/domaines/fiabilite-verifications/tests -p test_docs.py` : 31 tests réussis. `make conventions-tests-docs` : 4 étapes réussies. La commande manuelle figure déjà dans `TEST.md`. La signification, les ambiguïtés et les doublons restent à vérifier humainement.

## Verdict humain

Le 30 novembre 2026, l’humain confirme « oui » à la validation du changement OPS-115 présenté. Empreinte SHA-256 du diff binaire des trois fichiers de contrôle et documentation : `085e47b52b22efef00f28973507547190c21f4bc347584dbfe3ed780da0893e2`.

## Commits

Aucun commit de tâche.
