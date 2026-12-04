# DEM-034 — Structure du dev-book et durabilité des README

- Type : consolidation
- Session de création : `46f3f656-c9b8-439b-ae4a-78eecae829a7` (Agent Host)
- État : vérifiée et validée par l’humain ; livraison en attente
- Base : `a0fa3726c7b48c5333f3e93dd849f990e78ee7c5`

## Besoin et décisions

- Conserver exactement deux H2 dans les deux README de conventions et expliciter l’absence de journalisation dans celui de la documentation.
- Réserver la racine du dev-book à `demand`, `tasks`, `runbooks`, `resources` et au lien symbolique README existant. Chaque runbook est propre à une seule livraison.
- Supprimer les 20 rapports suivis de l’arborescence courante, sans réécrire Git. Transférer les deux modèles dans `dev-book/resources/templates/` sans lien de compatibilité. Corriger les liens actifs, préserver les mentions historiques et les verdicts.
- Maintenir l’interdiction de tester le contenu ou la présence des fichiers du dev-book. La page sur l’isolation des worktrees est hors périmètre.

## Analyse

En plus des quatre répertoires et du lien conformes, la racine contient deux dossiers excédentaires : rapports et modèles. Les références repérées se trouvent dans le sommaire de performance, des demandes, des cartes et les traces elles-mêmes. Distinguer les liens de navigation des références historiques. L’inventaire est local, hors copies de worktrees et consommateurs externes.

Les contrôles documentaires existants couvrent la forme des conventions et la navigation documentaire, pas la conformité du dev-book. Une relecture humaine apprécie la durabilité du texte et le rangement. Aucun test de contrôle à ajouter.

## Critères et cartes

| Carte | Couche | Dépendances |
| --- | --- | --- |
| [OPS-130 — Préciser les conventions documentaires](../tasks/OPS-130-preciser-conventions-documentaires.md) | devops | Aucune |
| [OPS-131 — Mettre en conformité la racine du dev-book](../tasks/OPS-131-mettre-en-conformite-dev-book.md) | devops | Aucune ; revue conjointe avec OPS-130 |

## Vérification et livraison

Les changements de chaque carte ont reçu un verdict humain explicite avant commit. OPS-130 : `0574ee5360bdc8e80823caa435ed5d58663cf9fd`. OPS-131 : `17bd772979e320f4047272b626d64e34e6b94a03`. La livraison reste à faire.

### Verdict final

L’humain a déclaré « si les tests passent c’est validé ». Sa recette locale sur le SHA ci-dessous satisfait la condition : reconstruction et préparation réussies, fixtures démarrées, 29 contrôles du second terminal réussis avec un code 0, dont navigateur, charge et Lighthouse desktop/mobile. Les sorties fournies ont été relues ; l’agent n’a pas relancé les tests lourds. Aucun résultat de CI distante ni de livraison n’est déduit.

```verdict-json
{
  "decision": "validé",
  "portee": "DEM-034 : OPS-130 et OPS-131, sur le contenu testé",
  "contenu": {
    "type": "git",
    "valeur": "17bd772979e320f4047272b626d64e34e6b94a03"
  }
}
```
