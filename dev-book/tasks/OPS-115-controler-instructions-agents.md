# OPS-115 — Contrôler la convention des instructions

- Demande : DEM-031 ; type : consolidation ; couche : devops.
- Session de création : `01a22835-4260-78f2-a803-64addb9a632c`.
- Branche : `demands/DEM-031-instructions-agents` ; worktree : celui de DEM-031.
- État : en attente du commit validé OPS-113.
- Chemins : `codebase-integrity/domaines/fiabilite-verifications/scripts/check_docs.py`, tests documentaires associés et leurs fixtures ; `TEST.md` si nécessaire.
- Dépendances : commit validé OPS-113 ; SHA à renseigner après validation.

## Résultat et critères

Contrôler automatiquement l’unicité du fichier réellement présent dans le périmètre confirmé, les neuf rubriques dans l’ordre et le maximum de 50 lignes. Couvrir les cas conformes et les écarts, y compris fichier suivi supprimé, fichier supplémentaire non ignoré, lignes vides et titres manquants ou mal ordonnés. Respecter les exclusions documentées et adapter les fixtures concernées.

Conserver une vérification humaine pour le sens, les ambiguïtés et les duplications. Vérifier les commandes manuelles dans `TEST.md` et les adapter si nécessaire. Présenter les résultats avant commit et conserver les preuves dans cette carte.

## Réalisation et preuves

À réaliser ; exécuter les tests ciblés puis `make conventions-tests-docs`.

## Verdict humain

Aucun verdict humain.

## Commits

Aucun commit de tâche.
