# OPS-119 — Conserver la configuration utile des couches

- Demande : DEM-032
- Type : consolidation
- Couche : devops
- Session de création : `01a22d27-4c97-7b00-8804-fcf4c6af1b40`
- Branche : `demands/DEM-032-legacy-conventions`
- Worktree : `.`
- État : proposée, vérification humaine en attente.
- Chemins autorisés : infra/config/layers.json ; infra/scripts ; infra/make ; codebase-integrity/domaines/construction-livraison/tests/test_layer_routing.py ; docs/1.getting-started ; AGENTS.md ; TEST.md si nécessaire.
- Dépendances : OPS-116, OPS-117 et OPS-118, commits validés.

## Résultat et critères

Choisir et justifier un fichier structuré et adapter ses lecteurs effectifs. Conserver les noms, rôles, préfixes et chemins des cinq couches et le routage par chemin le plus spécifique ainsi que le repli existant. Retirer uniquement les paramètres devenus inutiles, avec tests des cas existants et des exceptions.

Exécuter les contrôles rapides adaptés dans le worktree et vérifier `TEST.md` si un test change. Les tests lourds et les services sont à lancer par l’humain. Consigner les preuves et limites avant présentation du changement.

## Réalisation et preuves

Non commencée.

## Verdict humain

Aucun verdict humain.

## Commits

Aucun commit de tâche.
