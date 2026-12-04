# OPS-133 — Contrôler le rappel documentaire

- Demande : DEM-035
- Session de création : `01a22ce7-6b95-7073-ac15-f96a8bf25b71`
- Couche : devops
- Branche : `demands/DEM-035-rappel-documentation`
- Worktree : `.` (worktree de la demande)
- État : prête sous condition de dépendance.
- Chemins autorisés : `codebase-integrity/`, `docs/10.conventions-techniques/codebase-integrity/README.md`, `TEST.md`, `dev-book/demand/DEM-035-rappel-documentation.md`, `dev-book/tasks/OPS-133-controler-rappel-documentaire.md`.
- Dépendances : commit de OPS-132 après validation humaine, SHA à renseigner.

## Résultat et critères

Créer ou adapter un contrôle déterministe bloquant pour la syntaxe TOML, la structure du hook, l’instruction de lecture dans chacun des deux agents et les références du projet absentes ou illisibles. Une référence globale absente produit un diagnostic informatif. Préserver le caractère non bloquant du hook sur la conversation.

Tester au minimum des configurations conformes et chaque catégorie d’écart, y compris les références globales absentes et l’interprétation de `~/`, dans des fixtures isolées. Documenter les commandes manuelles dans TEST.md et la portée du contrôle dans la convention concernée. Le contrôle ne prouve ni l’exécution réelle du hook, ni la lecture ou l’application des documents ; prévoir une observation humaine distincte. Présenter changement et preuves avant commit.

## Réalisation et preuves

En attente.

## Verdict humain

Aucun verdict humain.

## Commits

Aucun.
