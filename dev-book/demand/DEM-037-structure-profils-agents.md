# DEM-037 — Structurer les deux profils d’agents existants

- Type : consolidation
- Session de création : `cbc896f4-cdc9-46f9-af70-f980b8bc4de3`
- Source : revue des profils et interview dans la session de création.
- État : cadrage confirmé ; DEM-037 validée par l’humain ; livraison non engagée.

## Constat et résultat attendu

Préciser le rôle, les responsabilités, le périmètre et les résultats attendus des deux agents actuels, sans recopier les procédures des skills AIDE. Adapter au contexte Codex la structure du modèle fourni par l’humain.

## Périmètre et décisions confirmés

- Limiter l’évolution à `.github/agents/development.agent.md` et `.github/agents/consolidation.agent.md`.
- Ne pas établir de convention pour les futurs profils ni modifier les skills, les contrôles ou les autres instructions.
- Conserver les noms et le format des profils existants, sans cible `github-copilot`.
- Préserver les deux boucles AIDE et leurs conditions de validation. En consolidation, l’accord humain explicite précède chaque commit de tâche ou de correctif. En développement, un commit local autorisé ne vaut pas validation humaine.

## Critères d’acceptation

- Les deux profils comportent les douze rubriques dans l’ordre : Identité et rôle ; Mission ; Responsabilités ; Périmètre ; Permissions et interdictions ; Principes et comportement ; Compétences et skills ; Stratégie d’intervention ; Collaboration et délégation ; Gestion des exceptions ; Critères de réussite ; Livrables et restitution.
- Les profils ne contiennent ni commentaires de rédaction ni procédures dupliquées et ne changent pas les permissions effectives.
- Le périmètre du diff et la validité du frontmatter sont vérifiés ; la découverte et le comportement dans Codex sont distingués des contrôles statiques.

## Reprise et limites

Les premières propositions sont conservées sans commit dans le worktree `../tu-peux-ame-liorer-ces-2-fichiers-j`, sur la branche `agents/tu-peux-ame-liorer-ces-2-fichiers-j`. Elles servent de matériau de reprise, pas de version validée. La réalisation a été reprise dans le worktree dédié.

## Analyse et découpage préparatoire

Base locale vérifiée : `79fbb75093e920446979bd0e93ddea0a836e5b50`. Les deux profils versionnés ont un en-tête minimal et n’ont pas les douze rubriques. Les propositions du worktree de revue les ajoutent ; les reprendre comme référence, sans copier leur contenu sans relecture.

Le contrôle existant `codebase-integrity/domaines/fiabilite-verifications/scripts/check_agent_references.py` exige dans les deux profils la chaîne exacte « lis impérativement `.codex/config.toml` ». Les propositions ne la conservent pas : rétablir cette formulation dans les profils, sans toucher au contrôle. Ce contrôle ne valide ni le plan des douze rubriques ni le chargement effectif dans Codex.

Découpage proposé : une carte DevOps pour les deux profils, car ils partagent le même modèle, le même contrôle et un même périmètre de revue ; aucune dépendance entre cartes. À l’implémentation, vérifier le YAML, l’ordre des douze rubriques, l’absence de cible Copilot et de commentaires de rédaction, puis exécuter le contrôle existant et relire le diff. Un profil de base sans rubriques, un en-tête invalide ou la suppression du rappel documentaire sont des cas non conformes. Aucun nouveau contrôle permanent, conformément au périmètre confirmé. Vérifier séparément la découverte des rôles et, si autorisé, leur comportement dans Codex ; ne déduire aucun succès d’exécution d’une vérification statique.

## Matrice des cartes

| Carte | Couche | Résultat | Dépendance de réalisation |
| --- | --- | --- | --- |
| [OPS-136](../tasks/OPS-136-structurer-profils-agents.md) | devops | Les deux profils suivent le modèle confirmé et préservent leur comportement attendu | Aucune |

Le contrôle d’ensemble porte sur la structure commune et les différences de rôle et de validation entre les deux profils. Aucun test exécuté durant l’analyse. La déclaration structurée de contribution sera renseignée à partir du diff et des preuves réels, avant livraison.

## Verdict humain final

Le 5 décembre 2026, l’humain répond « validé » à la demande d’arbitrage de DEM-037 dans son ensemble sur le SHA `983247254c1b56f17727b7122aaaeb68dce9663d`.

La préparation de l’environnement a réussi ; les 29 contrôles du terminal 2 transmis par l’humain ont tous terminé avec le code 0. Empreinte SHA-256 de la sortie jointe : `163a90dc1f55ac87960dbc7535eef532c2166e868b185b349a7291c0fc6f7914`. Ces résultats ne prouvent pas le comportement des profils dans une session Codex ; cette vérification reste non effectuée.

```verdict-json
{
  "decision": "validé",
  "portee": "DEM-037 complète, carte OPS-136 ; comportement en session Codex non vérifié",
  "contenu": {
    "type": "git",
    "valeur": "983247254c1b56f17727b7122aaaeb68dce9663d"
  }
}
```
