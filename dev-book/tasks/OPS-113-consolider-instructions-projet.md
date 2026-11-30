# OPS-113 — Consolider les instructions du projet

- Demande : DEM-031
- Type : consolidation
- Couche : devops
- Session de création : `01a22835-4260-78f2-a803-64addb9a632c`
- Branche : `demands/DEM-031-instructions-agents`
- Worktree : `.`
- État : changement validé par l’humain et commité.
- Chemins autorisés : `AGENTS.md`, `docs/1.getting-started/worktrees.md`, `docs/1.getting-started/ai-workflow.md` ; suppression déjà présente de `.codex/AGENTS.md` à reprendre selon les autorisations.
- Dépendances : aucune.

## Résultat et critères

Consolider les instructions selon DEM-031 : neuf rubriques ordonnées, au plus 50 lignes, une exigence par instruction et références relatives ou URL stables vérifiées. Conserver les règles applicables et la règle actuelle concernant `TEST.md`, en justifiant les renvois aux sources. Assurer un seul `AGENTS.md` dans le périmètre convenu et corriger les liens vers l’ancienne ancre. Vérifier les liens et présenter les règles transférées ou retirées pour revue humaine.

## Réalisation et preuves

Proposition préparée : neuf rubriques H2 et 49 lignes, suppression du second fichier d’instructions et correction de deux liens. Une sous-rubrique conserve une ancre utilisée par une carte historique. Le détail des étapes AIDE est confié aux skills ; les règles locales restent dans le fichier ou leurs références. Les références externes sont retirées en l’absence d’URL vérifiée, conformément au cadrage ; leur accès reste à établir.

`make conventions-tests-docs` : échec initial dû à l’ancre historique, puis réussite 4/4 après conservation de cette ancre. Ce contrôle ne vérifie pas la préservation sémantique de toutes les règles : revue humaine nécessaire.

## Verdict humain

Le 30 novembre 2026, l’humain valide également DEM-031 complète sur `eea64dc6395d09fb6846dbbd4ee3d61d498ef34b`, avec les limites consignées dans la demande.

```verdict-json
{
  "decision": "validé",
  "portee": "Changement OPS-113 présenté avant son commit ; validation globale de DEM-031 en attente",
  "contenu": {
    "type": "git",
    "valeur": "4d02fc195604294c94e0cbe7682c066a070af82b"
  }
}
```

Le 30 novembre 2026, l’humain indique « lets go, c’est validé » pour le changement OPS-113 présenté. Empreinte SHA-256 du diff binaire des quatre fichiers de la tâche : `272af4dbecedc7182551a78e27297b1b472a01fc22c705bd7b6015ceeb6aeee9`.

## Commits

Commit de tâche : `4d02fc195604294c94e0cbe7682c066a070af82b`.
