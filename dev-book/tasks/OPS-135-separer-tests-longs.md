# OPS-135 — Séparer les tests longs dans le guide

- Demande : [DEM-036](../demand/DEM-036-tests-longs.md)
- Session de création : `01a24054-c1b4-73e3-8bdf-0df31de23bd1`
- Couche : devops
- Branche : `demands/DEM-036-tests-longs`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-036-tests-longs`
- État : prête
- Chemins autorisés : `TEST.md`, `dev-book/demand/DEM-036-tests-longs.md`, `dev-book/tasks/OPS-135-separer-tests-longs.md`.
- Dépendances : [OPS-134](./OPS-134-mutualiser-tests-manuels.md) ; SHA à renseigner une fois disponible.

## Résultat et critères

Réorganiser [TEST.md](../../TEST.md) : un bloc **Tests longs**, dernière section du fichier, regroupe les commandes qui dépassent strictement 60 s. Une commande à 60 s n’est pas classée longue. Les deux profils Lighthouse restent distincts.

- Partir du relevé confirmé : intégration, couverture, Lighthouse desktop et Lighthouse mobile. Documenter le point d’entrée mutualisé vérifié par OPS-134 à la place des passages redondants ; retenir les mesures comparables du nouveau parcours pour classer les commandes.
- Chaque invocation nécessaire est présente une seule fois dans le parcours complet. Indiquer que le bloc long est requis pour la validation complète et que les fixtures restent actives jusqu’à son terme.
- Vérifier statiquement la dernière section, les invocations, les prérequis et les liens ; exécuter le contrôle documentaire existant `make conventions-tests-docs` lorsque disponible. Ne modifier ni les contrôles, ni la CI, ni les scripts d’exécution dans cette carte.

## Réalisation et preuves

Aucun résultat d’implémentation à ce stade.

## Verdict humain

Aucun verdict humain.

## Commits

Aucun.
