# OPS-140 — Retirer le workspace VS Code obsolète

- Demande : [DEM-039](../demand/DEM-039-racine-legacy.md)
- Session de création : 766a425e-43b7-40aa-b9ec-da3c9878062c
- Couche : devops
- Branche : demands/DEM-039-racine-legacy
- Worktree : /home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-039-racine-legacy
- État : réalisée et validée
- Chemins autorisés : `showcase-immobilier.code-workspace` dans le worktree de la demande, hors traces de suivi
- Dépendances : aucune

## Résultat et critères

- Retirer le fichier workspace suivi : ses quatre entrées de couche ne sont plus les espaces de travail actuels.
- Préserver les traces historiques dans DEM-001 et OPS-001. Vérifier par recherche ciblée qu’aucune référence active au fichier retiré ne reste et que le diff n’inclut pas les traces historiques.
- Relever la mise à jour de la description du dossier `worktree/` dans le README racine pour la livraison ; ne pas modifier le README à l’implémentation.
- Présenter le diff et ses limites pour accord humain avant le commit de la carte. Ne pas modifier les profils VS Code, les scripts de gestion des demandes ou les contrôles.

## Réalisation et preuves

Le fichier workspace est retiré dans le worktree de DEM-039.

- `test ! -e showcase-immobilier.code-workspace` : réussi.
- `git diff --name-status` : seule suppression suivie, `showcase-immobilier.code-workspace`.
- `git grep -n -F showcase-immobilier.code-workspace` : les seules références suivies sont les traces de DEM-001 et OPS-001, inchangées.
- `git diff --check` : réussi sur le diff suivi. Pas de test applicatif : le changement ne touche que la configuration d’ouverture de VS Code.

Le README racine reste inchangé à cette étape ; sa mise à jour est prévue en livraison.

## Verdict humain

Retrait du fichier workspace et inclusion de la demande et des deux cartes dans le commit local approuvés explicitement dans la discussion. Tests applicatifs jugés inutiles par l’humain pour ce changement. Cet accord porte sur OPS-140, pas sur la vérification d’ensemble.

Verdict humain d’ensemble ultérieur : « validé », couvrant notamment le retrait dans le commit ci-dessous.

## Commits

`a4312b9bae319814af4df6ef24aa0f645458ff39`
