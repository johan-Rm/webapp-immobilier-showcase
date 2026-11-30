# OPS-115 — Contrôler la convention des instructions

- Demande : DEM-031
- Type : consolidation
- Couche : devops
- Session de création : `01a22835-4260-78f2-a803-64addb9a632c`
- Branche : `demands/DEM-031-instructions-agents`
- Worktree : `.`
- État : changement validé par l’humain et commité.
- Chemins autorisés : `codebase-integrity/README.md`, `codebase-integrity/domaines/fiabilite-verifications/scripts/check_docs.py`, tests documentaires associés et leurs fixtures ; `TEST.md` si nécessaire.
- Dépendances : commit validé OPS-113 `4d02fc195604294c94e0cbe7682c066a070af82b`.

## Résultat et critères

Contrôler automatiquement l’unicité du fichier réellement présent dans le périmètre confirmé, les neuf rubriques dans l’ordre et le maximum de 50 lignes. Couvrir les cas conformes et les écarts, y compris fichier suivi supprimé, fichier supplémentaire non ignoré, lignes vides et titres manquants ou mal ordonnés. Respecter les exclusions documentées et adapter les fixtures concernées.

Conserver une vérification humaine pour le sens, les ambiguïtés et les duplications. Vérifier les commandes manuelles dans `TEST.md` et les adapter si nécessaire. Présenter les résultats avant commit et conserver les preuves dans cette carte.

## Réalisation et preuves

Le contrôle documentaire vérifie le fichier racine et les fichiers supplémentaires réellement présents, les titres H2 ordonnés et les lignes. Les tests couvrent notamment un fichier suivi supprimé, un fichier supplémentaire, les lignes vides et un titre différent. Le parcours reste celui de `git ls-files --cached --others --exclude-standard` ; les autres exclusions dépendent de Git et des conventions du dépôt.

`python3 -B -m unittest discover -s codebase-integrity/domaines/fiabilite-verifications/tests -p test_docs.py` : 31 tests réussis. `make conventions-tests-docs` : 4 étapes réussies. La commande manuelle figure déjà dans `TEST.md`. La signification, les ambiguïtés et les doublons restent à vérifier humainement.

Après la suite manuelle, le contrôle Dev Book a signalé 24 écarts sur les cartes. L’humain a demandé les corrections et choisi l’adaptation du contrôle pour une référence relative réelle : `.` désigne le worktree courant si son nom correspond à la branche de demande. Les trois cartes portent des métadonnées séparées et leurs verdicts structurés renvoient aux commits examinés. Tests ciblés : 12 réussis ; `make conventions-tests-devbook` avec la base vérifiée : réussi. Le contrôle vérifie la forme et le nom du répertoire ; il ne vérifie pas l’identité Git effective.

## Verdict humain

Le 30 novembre 2026, l’humain valide également DEM-031 complète sur `eea64dc6395d09fb6846dbbd4ee3d61d498ef34b`, avec les limites consignées dans la demande.

```verdict-json
{
  "decision": "validé",
  "portee": "Changement OPS-115 présenté avant son commit ; validation globale de DEM-031 en attente",
  "contenu": {
    "type": "git",
    "valeur": "0051d85e10d5f572ad6f82bd21aeec4db4025047"
  }
}
```

Le 30 novembre 2026, l’humain confirme « oui » à la validation du changement OPS-115 présenté. Empreinte SHA-256 du diff binaire des trois fichiers de contrôle et documentation : `085e47b52b22efef00f28973507547190c21f4bc347584dbfe3ed780da0893e2`.

## Commits

Commit de tâche : `0051d85e10d5f572ad6f82bd21aeec4db4025047`.
