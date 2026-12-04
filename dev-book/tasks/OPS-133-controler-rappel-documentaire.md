# OPS-133 — Contrôler le rappel documentaire

- Demande : DEM-035
- Session de création : `01a22ce7-6b95-7073-ac15-f96a8bf25b71`
- Couche : devops
- Branche : `demands/DEM-035-rappel-documentation`
- Worktree : `.` (worktree de la demande)
- État : changement validé, commit local en cours.
- Chemins autorisés : `codebase-integrity/`, `docs/10.conventions-techniques/codebase-integrity/README.md`, `TEST.md`, `dev-book/demand/DEM-035-rappel-documentation.md`, `dev-book/tasks/OPS-133-controler-rappel-documentaire.md`.
- Dépendances : commit validé OPS-132 : `5a757ca4e8a95134b31fbb5d13325abe5aa33548`.

## Résultat et critères

Créer ou adapter un contrôle déterministe bloquant pour la syntaxe TOML, la structure du hook, l’instruction de lecture dans chacun des deux agents et les références du projet absentes ou illisibles. Une référence globale absente produit un diagnostic informatif. Préserver le caractère non bloquant du hook sur la conversation.

Tester au minimum des configurations conformes et chaque catégorie d’écart, y compris les références globales absentes et l’interprétation de `~/`, dans des fixtures isolées. Documenter les commandes manuelles dans TEST.md et la portée du contrôle dans la convention concernée. Le contrôle ne prouve ni l’exécution réelle du hook, ni la lecture ou l’application des documents ; prévoir une observation humaine distincte. Présenter changement et preuves avant commit.

## Réalisation et preuves

Contrôle Python des listes TOML, chemins relatifs et globaux, structure du hook et instruction de lecture dans les deux agents. Les erreurs locales bloquent ; les absences globales sont informatives. Le contrôle est intégré à `make conventions-tests-docs` ; les tests Python sont découverts par `make internal-tests-verifiers`. TEST.md classe ces cibles dans les listes « Conventions du projet » et « Tests internes », sans section supplémentaire ; le registre et la convention décrivent le périmètre et les limites.

- `python3 -B codebase-integrity/domaines/fiabilite-verifications/tests/test_agent_references.py` : 5 tests réussis, fixtures temporaires.
- `python3 -B codebase-integrity/domaines/fiabilite-verifications/scripts/check_agent_references.py` : réussite hors sandbox ; dans la sandbox, 5 références globales masquées sont signalées à titre informatif.
- `python3 -B codebase-integrity/domaines/fiabilite-verifications/scripts/check_docs.py` : réussite hors sandbox, 23 documents de conventions et liens locaux conformes.
- `make conventions-tests-docs` : réussite 4/4 après correction d’une source dupliquée du registre initialement détectée.
- Tests ciblés Python : 5 cas du contrôle, 5 cas du lanceur et 17 cas de présentation réussis.
- `make -n internal-tests-verifiers` : parcours de la recette inspecté ; ne constitue pas une exécution réelle de la suite. Cette suite complète est lourde et doit être lancée par l’humain.
- Présentation corrigée : `conventions-tests-docs` et `internal-tests-verifiers` affichent « Codebase Integrity », sans dépendre de `GD_TARGET`. Tests ciblés avec cible absente et `dashboard` réussis ; une commande applicative conserve sa cible. `make conventions-tests-docs GD_TARGET=dashboard` : 4/4 réussis et périmètre correctement affiché.
- `git diff --check` : réussite sur les fichiers suivis ; les nouveaux fichiers non suivis sont exclus de ce contrôle.

Limites : contrôle structurel, sans preuve que Codex exécute le hook ou que l’agent lit et applique les documents ; une revue humaine reste nécessaire. Le test d’illisibilité couvre une référence qui n’est pas un fichier, pas toutes les erreurs de permissions possibles.


## Verdict humain

Validation humaine explicite d’OPS-133 corrigée le 4 décembre 2026 ; suite complète et comportement effectif du hook non vérifiés. SHA-256 du diff binaire suivi présenté : `cf6cfdc579115e8ef399e3103ad08f62ca55943d0b88e7a957f887ef1c4e9ca1` ; la référence structurée identifie le contrôle examiné.

```verdict-json
{
  "decision": "validé",
  "portee": "DEM-035, OPS-133 : contrôle, intégration Make, tests et documentation présentés ; suite complète et exécution réelle du hook non vérifiées",
  "contenu": {
    "type": "sha256",
    "fichier": "codebase-integrity/domaines/fiabilite-verifications/scripts/check_agent_references.py",
    "valeur": "d88a52238198ab579173ebe492ff15cfa6bb2d9a06a41648a9802e9daa8de68d"
  }
}
```

## Commits

Aucun.
