# OPS-136 — Structurer les deux profils d’agents

- Demande : [DEM-037](../demand/DEM-037-structure-profils-agents.md)
- Type : consolidation
- Session de création : `cbc896f4-cdc9-46f9-af70-f980b8bc4de3`
- Couche : devops
- Branche : `demands/DEM-037-structure-profils-agents`
- Worktree : `.` (worktree dédié de la demande)
- État : implémentée ; validée par l’humain pour commit local.
- Chemins autorisés : `.github/agents/development.agent.md`, `.github/agents/consolidation.agent.md` et leurs traces de demande et de carte.
- Dépendances de réalisation : aucune.

## Résultat et critères

- Appliquer aux deux profils, et à eux seuls, les douze rubriques dans l’ordre confirmé. Retirer les commentaires de rédaction et ne pas ajouter de cible Copilot.
- Conserver les noms et la découverte attendue des profils dans Codex, sans modifier la configuration, les permissions effectives, les skills ni les contrôles.
- Préserver les différences des boucles AIDE, la délégation sur demande explicite et la séparation entre résultat d’un contrôle et validation humaine.
- Conserver la formulation « lis impérativement `.codex/config.toml` » attendue par le contrôle existant.
- Laisser les procédures détaillées dans les skills. Aucun changement de documentation de référence ni de convention générale sur les futurs profils.

## Contrôles et preuves à produire

- Examiner le YAML et vérifier les noms, l’ordre des douze rubriques et l’absence de cible Copilot et de commentaires de rédaction.
- Exécuter `python3 -B codebase-integrity/domaines/fiabilite-verifications/scripts/check_agent_references.py` et `git diff --check` ; vérifier également que le diff opérationnel est limité aux deux profils.
- Distinguer les résultats statiques de la découverte et du comportement effectifs dans Codex. Signaler toute vérification en session non réalisée.
- Relever le diff, les commandes, les résultats et leurs limites dans cette carte ; présenter le contenu exact à l’humain avant tout commit.

## Réalisation et preuves

Les deux profils suivent le modèle confirmé et distinguent leurs missions, périmètres et conditions de commit. La formulation du rappel documentaire est préservée dans les deux profils. Aucun autre fichier opérationnel modifié.

- Vérification PyYAML et structure Markdown : noms, en-têtes sans cible, douze titres exacts dans l’ordre et absence de commentaires de rédaction vérifiés.
- `python3 -B codebase-integrity/domaines/fiabilite-verifications/scripts/check_agent_references.py` : réussi ; cinq références globales signalées à titre informatif comme absentes dans le sandbox.
- `git diff --check` : réussi sur les fichiers suivis ; demande et carte non suivies vérifiées séparément pour les espaces finaux et les liens réciproques.
- Limite : la découverte et le comportement de la version modifiée dans Codex n’ont pas été testés. Cette limite ne relève pas d’un contrôle réussi.

## Verdict humain avant commit

Le 5 décembre 2026, l’humain répond « sorry oui c'est validé » à la demande explicite de validation du contenu présenté pour le commit local OPS-136. Le verdict couvre les deux profils présentés, pas la vérification finale de DEM-037.

Empreintes SHA-256 des profils validés :

- Développement : `d0be1eb675300e08d85e9d5e378b07649ce3eba75a41c30c526397d12e1d6e80`.
- Consolidation : `fe2662187e30ab1ddcdce064ede0eba6eb2c228c60511afef877c476020b5417`.
