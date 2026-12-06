# DEM-039 — Retirer les éléments obsolètes à la racine du dépôt

- Type : consolidation
- Session de création : 766a425e-43b7-40aa-b9ec-da3c9878062c
- État : vérifiée ; livraison en préparation
- Branche : demands/DEM-039-racine-legacy
- Worktree : /home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-039-racine-legacy
- Cadrage confirmé dans la discussion le 6 décembre 2026.
- Base observée : `develop` à `27f74186028abcd2eed70dfde3b492b03dd42213`, identique à la référence locale `origin/develop`.

## Besoin et décisions

La racine conserve un fichier workspace VS Code suivi par Git qui cible d’anciens dossiers de couche, trois worktrees historiques et un cache Vite local non suivi. Retirer ces éléments devenus inutiles sans toucher aux espaces des autres demandes ni aux dépendances applicatives.

- Retirer `showcase-immobilier.code-workspace`, sans effacer les mentions historiques.
- Supprimer les worktrees de DEM-010, DEM-012 et DEM-025 sous `worktree/`, sans sauvegarder leur contenu local, puis retirer le répertoire vide. Conserver les branches Git et les worktrees du dossier frère.
- Nettoyer le `node_modules/` de la racine, identifié comme cache Vite. Conserver les dépendances des sous-projets.
- Laisser `.aws` hors périmètre : c’est un point de montage temporaire dans la session, non suivi par Git. Ne pas le supprimer ni le démonter.

## Critères et cartes

- Le fichier workspace obsolète est retiré ; les traces historiques qui le mentionnent restent intactes.
- Les trois worktrees ciblés ne sont plus enregistrés ni présents sur disque, et `worktree/` n’existe plus. Les branches et les worktrees hors périmètre sont inchangés.
- Le cache de la racine est supprimé sans modification des dépendances des sous-projets ni du montage `.aws`.

À revérifier avant le nettoyage : l’occupation et l’état des trois worktrees, les cinq entrées d’anciens worktrees de couche signalées comme nettoyables sans nettoyage global, les éventuelles références encore actives aux chemins retirés, et le contenu du cache avant suppression.

| Carte | Couche | Résultat attendu | Dépendances |
| --- | --- | --- | --- |
| [OPS-140](../tasks/OPS-140-retirer-workspace-vscode-obsolete.md) | devops | Retirer le workspace VS Code suivi et préserver ses traces historiques. | Aucune |
| [OPS-141](../tasks/OPS-141-nettoyer-worktrees-et-cache-racine.md) | devops | Nettoyer uniquement les trois worktrees historiques et le cache Vite de la racine. | OPS-140 : présenter d’abord le changement versionné. |

## Vérification et livraison

Verdict humain d’ensemble : « validé ». Il couvre le retrait du workspace VS Code dans le commit `a4312b9bae319814af4df6ef24aa0f645458ff39` (OPS-140) et le nettoyage local effectué et contrôlé (OPS-141). Pas de tests applicatifs, conformément à la décision humaine ; les contrôles GitHub requis restent à vérifier à la livraison.

## Analyse et découpage

### Couverture et constats

- Base de l’analyse : `HEAD`, `develop` et la référence locale `origin/develop` à `27f74186028abcd2eed70dfde3b492b03dd42213` ; aucun fetch. Le fichier non suivi `.github/instructions/tests.instructions.md` relève d’un travail préexistant hors périmètre.
- Le fichier `showcase-immobilier.code-workspace` est suivi et référence quatre chemins de couche absents dans l’espace observé. Les seules mentions suivies de son nom dans le contenu du dépôt sont les traces de DEM-001 et OPS-001. Le README racine décrit encore `worktree/` : sa mise à jour est à prévoir en livraison, pas à l’implémentation.
- `git worktree list` distingue les trois worktrees présents sous `worktree/` de cinq inscriptions de couche signalées `prunable` dans cet environnement. L’inventaire Git des trois worktrees ne montre ni modification suivie ni fichier non suivi non ignoré ; des fichiers ignorés existent dans DEM-010 et DEM-025. Leur activité et leurs ressources Docker ne sont pas établies. La visibilité des worktrees du dossier frère est limitée dans cette session : aucune conclusion de clôture à leur sujet.
- Les scripts `infra/scripts/demand_worktree.py` et `infra/scripts/demand_delivery.py`, leurs tests et les exclusions des outils prennent en charge les chemins historiques. Ils ne dépendent pas de la présence des trois copies à retirer. Préserver cette compatibilité ainsi que les traces historiques ; ne pas retirer les règles d’ignorance.
- Le `node_modules/` de la racine est ignoré ; le seul sous-arbre observé est `.cache/vite/`. Il n’y a pas de manifeste de paquets à la racine. Les dépendances de `webapp/` et `codebase-integrity/` sont distinctes. `.aws` est un point de montage temporaire dans la session ; aucun fichier de configuration AWS n’a été lu.

### Options et contrôles proposés

- Préférer un retrait ciblé en deux temps : changement suivi dans le worktree de DEM-039, puis nettoyage local explicite dans le dépôt principal. Retirer les worktrees ciblés via Git, sans effacer à la main leur métadonnée et sans `git worktree prune` global : sa simulation inclut aussi le dossier frère, hors périmètre. Revalider avant suppression que les trois espaces ne sont pas utilisés ; un état Git propre ne le démontre pas. Si la session ne permet pas de confirmer l’activité ou l’état réel d’une inscription, signaler la limite avant mutation.
- Ne pas imposer de contrôle CI interdisant `worktree/` ou le cache : ils ne sont pas suivis, le cache peut être régénéré, et le support historique reste utile. Contrôles ponctuels et déterministes de clôture : absence du fichier workspace dans les fichiers suivis ; absence des trois chemins dans la liste Git et sur disque ; comparaison des branches et des enregistrements hors périmètre avant/après ; absence du cache racine après nettoyage. Un chemin inattendu, un worktree utilisé ou une divergence hors périmètre bloque le nettoyage concerné ; les exclusions historiques et le montage `.aws` ne sont pas des écarts. Aucun test ni contrôle de validation lancé à l’analyse.

## Déclaration de contribution

```contribution-json
{
  "version": 1,
  "corrections": [],
  "accompagnements": [
    {
      "chemins": ["showcase-immobilier.code-workspace", "README.md"],
      "motif": "Retrait ciblé du workspace VS Code devenu obsolète et actualisation du README à la livraison."
    }
  ],
  "sans_correction": "Nettoyage ponctuel sans création ni modification d’une convention ou de ses contrôles. Les suppressions locales hors Git ne font pas partie de la contribution versionnée."
}
```
