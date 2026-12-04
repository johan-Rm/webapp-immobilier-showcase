# OPS-121 — Adapter les contrôles avant la migration des conventions

- Demande : DEM-032
- Type : consolidation
- Couche : devops
- Session de création : `01a22d27-4c97-7b00-8804-fcf4c6af1b40`
- Branche : `demands/DEM-032-legacy-conventions`
- Worktree : `.`
- État : implémentation partielle ; méthode de vérification finale à arbitrer.
- Chemins autorisés : codebase-integrity/README.md ; codebase-integrity/domaines/construction-livraison/scripts/check_contributions.py ; codebase-integrity/domaines/construction-livraison/scripts/contribution.py ; codebase-integrity/domaines/construction-livraison/tests/test_contributions.py ; docs/controles/controle-contributions.md ; TEST.md si nécessaire.
- Dépendances : Aucune.

## Résultat et critères

Avant la migration, adapter le contrôle de contribution et tester la reconnaissance des anciennes et nouvelles sources de conventions, leurs ancres et les chemins sûrs ; refuser les sources absentes et références invalides. Étudier et démontrer une solution de vérification finale compatible avec la politique de base et une seule livraison ; ne pas contourner silencieusement le contrôle. Présenter le changement à l’humain avant son commit. L’adaptation des contrôles documentaires, du registre et de leurs tests au déplacement appartient à OPS-122, avec la migration.

Exécuter les contrôles rapides adaptés dans le worktree et vérifier `TEST.md` si un test change. Les tests lourds et les services sont à lancer par l’humain. Consigner les preuves et limites avant présentation du changement.

## Réalisation et preuves

Le contrôle candidat accepte les sources Markdown sous `docs/10.conventions-techniques/` ainsi que les anciens README, avec contrôle du chemin, du fichier et de l’ancre. Trois tests ciblés réussissent, notamment source et ancre absentes et chemin non canonique.

Le 30 novembre 2026, l’humain choisit « Vérifier en deux temps (Recommended) » pour conserver une seule livraison : première plage avec la politique de `develop`, seconde avec le contrôle du commit intermédiaire examiné humainement. La transition est réservée à DEM-032, aux deux plages non vides et successives, et à un commit qui modifie le contrôle. Le lanceur et la convention documentent cette exception. Les quatre tests ciblés réussissent ; les deux appels de vérification sont testés par simulation, la contribution réelle complète reste à vérifier en fin de demande.

Le contrôle réel de la première plage a d’abord refusé deux cartes non couvertes dans la déclaration. Elles sont ajoutées comme accompagnements ; la sortie du lanceur présente désormais les deux plages et l’index de navigation n’est pas admis comme source de convention. Les deux tests ciblés associés réussissent après correction. La première plage doit être vérifiée à nouveau après le commit correctif.

## Verdict humain

Aucun verdict humain.

## Commits

Aucun commit de tâche.
