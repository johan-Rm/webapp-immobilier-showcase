# OPS-163 — Harmoniser les instructions des deux agents

- Demande : [DEM-048](../demand/DEM-048-orchestration-agents.md)
- Type : consolidation
- Session de création : `01a27f24-301f-7152-b7b8-1d1c69653014`
- Couche : devops
- Branche : `demands/DEM-048-orchestration-agents`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-048-orchestration-agents`
- Dépendances : aucune
- État : en attente de revue humaine du diff.

## Résultat et critères

Limiter les changements à cette carte, sa demande, aux § 5 et 7 de [Development](../../.github/agents/development.agent.md) et [Consolidation](../../.github/agents/consolidation.agent.md) et aux huit retraits dans [la configuration](../../.codex/config.toml). Les fiches portent la convention ; ni les procédures des skills ni la CI ne changent.

## Contrôles et preuves

- Revoir le diff : cinq étapes ordonnées, trois skills par agent avec le bon suffixe, dont implementer pour 02 et 03. Une demande limitée à 02 ne lance pas 03. Un diff modifié exige un nouvel accord, même si la CI réussit.
- Vérifier la répartition des tests et contrôles Git et le maintien de la lecture obligatoire. Comparer les huit retraits aux arbitrages de la demande.
- Sur GitHub, Codebase Integrity : check_agent_references.py contrôle la structure TOML et le rappel obligatoire, mais une cible globale absente ne produit qu’un avertissement. La correspondance des étapes et les validations humaines restent à examiner en revue.
- Aucun test produit pertinent pour ces instructions. Aucun test local exécuté ; CI et verdict humain en attente.
