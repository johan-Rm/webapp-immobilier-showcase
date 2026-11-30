# DEM-031 — Consolider les instructions et agents du projet

- Type : consolidation
- Session de création : `01a22835-4260-78f2-a803-64addb9a632c`
- État : consolidation vérifiée et validée ; livraison en préparation.
- Base vérifiée : `b703f4c11348528313558a31ba80d5782796f0f8` ; branche `demands/DEM-031-instructions-agents`.

## Besoin et décisions

Réduire les doublons entre instructions du projet et skills AIDE, et permettre aux deux agents de suivre leur boucle respective. Un seul `AGENTS.md` à la racine : neuf rubriques, 50 lignes maximum, instructions impératives courtes, une exigence par instruction, références conditionnelles et aucun chemin absolu. Avant modification, lire le README racine et les `**/README.md` situés sur le chemin jusqu’au dossier concerné.

Les références externes utilisent des URL stables lorsqu’elles existent ; retirer celles sans URL stable. Conserver le hook et l’instruction de test existants. Le template générique reste hors projet et les skills partagés sont exclus. Les agents appliquent le skill de l’étape demandée sans enchaînement et respectent les validations de leur boucle.

Le contrôle automatisé vérifie l’unicité, les neuf titres et le nombre de lignes, avec tests. Son périmètre couvre les fichiers suivis ou non ignorés présents, hors dépendances, dossier temporaire et copies de worktrees. La revue humaine examine le sens, les doublons et les ambiguïtés.

Après l’échec du contrôle Dev Book sur les cartes, l’humain choisit d’adapter ce contrôle pour accepter une référence relative réelle au worktree courant, sans chemin absolu. Les métadonnées et verdicts des cartes sont corrigés en conservant les décisions déjà données.

Le 30 novembre 2026, l’humain valide le correctif présenté avant commit. Empreinte SHA-256 du diff binaire présenté : `4b0ad7a6f5dfcdb6bc42c26255032a10ffda339fd26571407a1b753397ff4562`. La vérification globale de DEM-031 reste distincte.

## Analyse et limites

Le fichier racine contient des règles locales et des rappels couverts par les skills ; toute suppression doit être justifiée par une référence effective ou par une décision humaine. La règle actualisée concernant `TEST.md` figure dans la base. Les guides `docs/1.getting-started/worktrees.md` et `docs/1.getting-started/ai-workflow.md` pointent vers l’ancienne ancre `conventions-de-workflow` ; leurs liens devront suivre le nouveau titre. Le contrôle `check_docs.py` vérifie déjà les liens documentaires, pas les nouvelles contraintes de structure.

Les dépôts externes configurés sont `https://github.com/johan-Rm/ai-development-engineering` et `https://github.com/Graines-Digitales/graines-digitales-webapps` ; leur accessibilité et la stabilité des pages pertinentes ne sont pas démontrées. Les capacités effectives des agents, du hook et de l’instruction conditionnelle restent à vérifier. Leur existence ou une sortie observée ne suffit pas à prouver leur activation.

Dans le dépôt principal, la suppression de `.codex/AGENTS.md` et quatre fichiers non suivis sont préexistants ; ils ne sont pas copiés pendant le découpage. Leurs empreintes SHA-256 relevées : hook `87cbb9b1e0cfabc93fc569ffae5b5b1dc380521ad98e77cebc9ffcaa702bb209`, instruction `be085749f5f94ae546bbaefa2d6caca68005882a568fa79a2f1808bf0f8679e3`, agent consolidation `676f51f205fec1277f705d37110a5fe3cb12cea1822dfa843ac82a83cf591d6c`, agent développement `24786f8da7819738953be1b14838fbac7ff4f2e33f103080d96e4560ebb45861`. Préserver les originaux et organiser leur reprise explicitement ; aucun stash n’a été créé.

## Critères et cartes

| Carte | Couche | Résultat | Dépendance de réalisation |
| --- | --- | --- | --- |
| [OPS-113](../tasks/OPS-113-consolider-instructions-projet.md) | devops | Instructions et liens cohérents | Aucune |
| [OPS-114](../tasks/OPS-114-aligner-agents-configurations.md) | devops | Agents et configurations conservées | Aucune ; reprise à organiser |
| [OPS-115](../tasks/OPS-115-controler-instructions-agents.md) | devops | Contrôle et tests de la convention | Commit validé OPS-113 |

La validation d’ensemble examine aussi les interactions entre les cartes et les deux environnements. Chaque changement de consolidation est présenté et validé humainement avant son commit.

## Vérification et livraison

Le 30 novembre 2026, l’humain valide la consolidation complète examinée sur `eea64dc6395d09fb6846dbbd4ee3d61d498ef34b`, avec les limites présentées : activation effective du hook et de l’instruction conditionnelle, et disponibilité des agents dans l’interface non démontrées. Les 30 contrôles de la suite manuelle transmis réussissent sur ce SHA. Le test Dev Book précédemment échoué sur `735444b0a4a41a91d3e039d613bb1817910afeef` a été corrigé puis réussi. La livraison reste à réaliser.

```contribution-json
{
  "version": 1,
  "corrections": [
    {
      "chemins": ["AGENTS.md", ".codex/AGENTS.md", "codebase-integrity/README.md", "codebase-integrity/domaines/fiabilite-verifications/scripts/check_docs.py", "codebase-integrity/domaines/fiabilite-verifications/tests/test_docs.py"],
      "convention": "codebase-integrity/README.md#contrôles-existants",
      "controles": ["codebase-integrity/domaines/fiabilite-verifications/scripts/check_docs.py", "codebase-integrity/domaines/fiabilite-verifications/tests/test_docs.py"]
    },
    {
      "chemins": ["codebase-integrity/domaines/construction-livraison/scripts/check_devbook.py", "codebase-integrity/domaines/construction-livraison/tests/test_devbook.py"],
      "convention": "codebase-integrity/README.md#contributions",
      "controles": ["codebase-integrity/domaines/construction-livraison/scripts/check_devbook.py", "codebase-integrity/domaines/construction-livraison/tests/test_devbook.py"]
    }
  ],
  "accompagnements": [
    {
      "chemins": [".codex/hooks.json", ".codex/instructions/readme-test.instructions.md", ".github/agents/consolidation.agent.md", ".github/agents/development.agent.md", "docs/1.getting-started/ai-workflow.md", "docs/1.getting-started/worktrees.md"],
      "motif": "Adapter les agents et les liens, et conserver les configurations de test demandées."
    }
  ],
  "sans_correction": ""
}
```
