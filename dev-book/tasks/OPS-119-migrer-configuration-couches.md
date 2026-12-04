# OPS-119 — Conserver la configuration utile des couches

- Demande : DEM-032
- Type : consolidation
- Couche : devops
- Session de création : `01a22d27-4c97-7b00-8804-fcf4c6af1b40`
- Branche : `demands/DEM-032-legacy-conventions`
- Worktree : `.`
- État : implémentée, vérification humaine en attente.
- Chemins autorisés : infra/config/layers.json ; infra/scripts ; infra/make ; codebase-integrity/domaines/construction-livraison/tests/test_layer_routing.py ; docs/1.getting-started ; AGENTS.md ; TEST.md si nécessaire.
- Dépendances : OPS-116 `52256951be0003f25198bba80e9a7df8d33a0dee`, OPS-117 `9eb19af0e8370a73cdba19061c5f94379c3199b3`, OPS-118 `5f4fdbd597dd4eed9ee1ae7832090f5c15ab7e05` ; vérification humaine reportée en fin de demande.

## Résultat et critères

Choisir et justifier un fichier structuré et adapter ses lecteurs effectifs. Conserver les noms, rôles, préfixes et chemins des cinq couches et le routage par chemin le plus spécifique ainsi que le repli existant. Retirer uniquement les paramètres devenus inutiles, avec tests des cas existants et des exceptions.

Exécuter les contrôles rapides adaptés dans le worktree et vérifier `TEST.md` si un test change. Les tests lourds et les services sont à lancer par l’humain. Consigner les preuves et limites avant présentation du changement.

## Réalisation et preuves

La configuration utile est déplacée vers `infra/config/layer-routing.json`. Les noms, rôles, identifiants, préfixes, chemins et couche par défaut sont conservés ; les paramètres propres aux anciennes lanes sont retirés. Les références et les tests de routage sont actualisés.

Tests ciblés : `test_layer_routing.py`, 2 réussites ; `test_docs.py`, 31 réussites. Les tests de routage couvrent notamment le chemin le plus spécifique et le repli, mais ne démontrent pas le comportement d’un consommateur externe non recensé.

## Verdict humain

Aucun verdict humain.

## Commits

Aucun commit de tâche.
