# OPS-132 — Configurer le rappel documentaire

- Demande : DEM-035
- Session de création : `01a22ce7-6b95-7073-ac15-f96a8bf25b71`
- Couche : devops
- Branche : `demands/DEM-035-rappel-documentation`
- Worktree : `.` (worktree de la demande)
- État : prête
- Chemins autorisés : `.codex/config.toml`, `.codex/hooks.json`, `.github/agents/development.agent.md`, `.github/agents/consolidation.agent.md`, `docs/1.getting-started/ai-workflow.md`, `dev-book/demand/DEM-035-rappel-documentation.md`, `dev-book/tasks/OPS-132-configurer-rappel-documentaire.md`.
- Dépendances : aucune.

## Résultat et critères

Énumérer dans le TOML Codex les sources visées par la demande, avec chemins projet relatifs à la racine et références globales en `~/` ; expliquer leur interprétation et leur entretien. Inventorier les sources et signaler les absences et accès impossibles. Préserver les paramètres et usages existants ; ne pas prétendre que `[context].include` charge automatiquement les fichiers.

Remplacer le hook de test par un rappel `UserPromptSubmit` informatif, sans lecture ni injection de documents et sans blocage. Les deux agents doivent exiger la lecture du TOML. Adapter le guide sans dupliquer les règles, et décrire la découverte de la liste et les limites observées.

Vérifier la syntaxe des configurations et préparer une observation en situation réelle : messages successifs, reprise, activation et approbation du hook. Distinguer transmission, consultation et application. Présenter le changement et les preuves à l’humain avant tout commit.

## Réalisation et preuves

Inventaire : 75 références projet et 29 globales, sans doublons ; TOML et JSON analysés correctement. Les références projet existent. Le contrôle lancé dans la sandbox n’accédait pas au fichier AGENTS global ; une lecture hors sandbox le trouve lisible : diagnostic dépendant des permissions. Le champ `context.include` existant reste inchangé.

`python3 -B codebase-integrity/domaines/fiabilite-verifications/scripts/check_docs.py` : succès hors sandbox, 23 documents de conventions et liens locaux conformes. `git diff --check` : succès sur les fichiers suivis ; les trois documents non suivis ne sont pas inclus. Le premier lancement documentaire en sandbox échouait faute d’accès aux métadonnées Git du worktree.

Le hook n’a pas été exécuté dans une nouvelle session approuvée : activation, transmission du rappel, reprises et lectures effectives restent à vérifier humainement. Les références partagées AIDE étaient masquées par la sandbox ; elles ont été lues hors sandbox. Les quatre fichiers de `skills/references/` ont été ajoutés après signalement humain de leur omission.


Les définitions des deux agents sont corrigées sur demande humaine pour couvrir leurs boucles respectives et appliquer le skill de l’étape. La consolidation prévoit une validation humaine avant chaque commit de tâche ; le développement suit les autorisations de son étape, sans imposer cette validation intermédiaire.

## Verdict humain

Validation humaine explicite du 4 décembre 2026 pour les changements présentés d’OPS-132, avec les limites d’exécution indiquées. SHA-256 du diff binaire suivi présenté : `ed7d3525e206ceae3aa4c7f67bd394d2217e7fa0855c417a9ab919eacb3af742` ; la référence structurée ci-dessous identifie le TOML examiné.

```verdict-json
{
  "decision": "validé",
  "portee": "DEM-035, OPS-132 : configuration, rappel, agents et documentation présentés ; exécution réelle du hook non vérifiée",
  "contenu": {
    "type": "sha256",
    "fichier": ".codex/config.toml",
    "valeur": "edd23d0f1363591d3070f307af210c19f97e60587f9431fd7fdf2a02f04378cb"
  }
}
```

## Commits

Aucun.
