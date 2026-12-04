# DEM-035 — Rappeler la consultation des documents applicables

- Type : consolidation
- Session de création : `01a22ce7-6b95-7073-ac15-f96a8bf25b71`
- État : consolidation validée par l’humain ; livraison non engagée.
- Base du worktree : `ac3af77ab77f5e257d982d8f0717cec3b4f1b4f0` ; branche `demands/DEM-035-rappel-documentation`.

## Besoin et décisions

L’humain constate des oublis de consultation des documents pertinents. Le 4 décembre 2026, il confirme un hook `UserPromptSubmit` informatif à chaque message, invitant l’agent à rechercher et lire les documents applicables. Le hook ne lit ni n’injecte leur contenu et ne bloque pas la conversation. Le hook `SessionStart` de test est à supprimer ; les autres configurations sont préservées.

Une liste permanente, complète et énumérée des sources désignées pendant l’entretien est à placer dans `.codex/config.toml` : instructions globales Codex et skills AIDE, instructions et agents du projet, README et documentation du projet, dont les index, guides et conventions techniques. Les chemins du projet sont relatifs à sa racine ; les références globales utilisent `~/`, interprété explicitement comme le répertoire personnel. Les deux définitions d’agents demandent la lecture obligatoire du TOML. Les documents restent à lire selon leur pertinence ; la liste ne vaut pas preuve de lecture.

L’humain confirme un contrôle bloquant pour la syntaxe TOML, la structure du hook, la présence de l’instruction de lecture dans les deux agents et les références locales absentes ou illisibles. Les références globales absentes donnent un diagnostic informatif. Une vérification humaine séparée observe le rappel et les lectures. Le contrôle ne prouve ni l’exécution du hook ni l’application des règles.

## Analyse et limites

Le hook existant dans `.codex/hooks.json` est un test `SessionStart`. `.codex/config.toml` contient `[context].include`, dont le comportement dans l’interface Agents et les consommateurs externes restent inconnus : préserver l’existant et ne pas supposer que ce champ charge les sources. La [documentation des hooks](https://learn.chatgpt.com/docs/hooks) décrit la transmission de la sortie de `UserPromptSubmit` comme contexte ; son fonctionnement dans l’environnement réel reste à vérifier. Le guide de workflow décrit déjà une lecture ciblée et les conventions documentaires imposent une source unique.

L’analyse initiale a examiné les configurations Codex, les deux agents, le guide de workflow, les conventions documentaires et Codebase Integrity. Le dépôt contient 70 fichiers Markdown sous `docs/` ; leur inventaire exhaustif et celui des références globales restent à établir sans parcourir les worktrees comme des sources supplémentaires. Les sources globales absentes ou non accessibles sont à signaler. La conformité sémantique de la liste reste soumise à revue humaine.

## Critères et cartes

| Carte | Couche | Résultat | Dépendance |
| --- | --- | --- | --- |
| [OPS-132](../tasks/OPS-132-configurer-rappel-documentaire.md) | devops | Liste, rappel, agents et documentation | Aucune |
| [OPS-133](../tasks/OPS-133-controler-rappel-documentaire.md) | devops | Contrôle déterministe et tests | Commit validé OPS-132 |

La vérification d’ensemble distingue structure automatisée, observation du rappel et lecture effective. Toute modification est présentée à l’humain pour verdict avant son commit de consolidation.

## Vérification et livraison

Aucun résultat d’implémentation, verdict de consolidation ou livraison. Aucun test effectif du hook n’a été réalisé à l’analyse.

### Vérification humaine du 4 décembre 2026

L’humain indique « si ça passe c’est validé » et fournit les résultats pour le HEAD `20613c4bf0289b287fd06c47ec8da04d3a90cb0a`. Les 29 commandes de la pièce jointe possèdent chacune un bilan réussi, code 0 ; `checks-rebuild`, `checks-prepare` et le démarrage de l’environnement de test sont également rapportés réussis. Empreinte SHA-256 de la sortie transmise : `ee725ea1775786a505ab41e8698646c151e31bcb7208287f8901d199ef0d6acb`. Les sorties comportent notamment 410 avertissements frontend, 70 SOLID, 47 gardes suspectes et des signalements de qualité à relire ; ils ne sont pas déclarés corrigés.

La validation porte sur OPS-132 (`5a757ca4e8a95134b31fbb5d13325abe5aa33548`) et OPS-133 (`20613c4bf0289b287fd06c47ec8da04d3a90cb0a`) présentées ensemble. L’exécution réelle du hook, la reprise de session, la lecture effective et toutes les variantes d’erreur de permission restent non démontrées. Les résultats d’exécution proviennent de la sortie transmise par l’humain.

```verdict-json
{
  "decision": "validé",
  "portee": "DEM-035 : OPS-132 et OPS-133, au vu des 29 bilans réussis transmis ; limites et avertissements consignés",
  "contenu": {
    "type": "git",
    "valeur": "20613c4bf0289b287fd06c47ec8da04d3a90cb0a"
  }
}
```
