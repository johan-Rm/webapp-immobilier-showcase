# DEM-046 — Consolider les prévisualisations locales par demande

- Type : consolidation.
- Statut : validée par l’humain ; en attente de fusion dans `develop`.
- Origine : échanges et prototype de la session DEM-043 ; suivi de DEM-044 intégrée.
- Base : `d95f5ecc` (`origin/develop` vérifié), sans modification du checkout principal.

## Constat

DEM-044 a livré quatre entrées VS Code. Le prototype DEM-043 révèle les écarts à traiter : démarrage sans configuration dans les worktrees, SSR couplé aux contrôles dans le flux initial, images manquantes et URLs difficiles à retrouver.

## Décisions confirmées

1. **Démarrage et URLs** : Showcase sans SSR et en SSR depuis un worktree sans configuration supplémentaire. Réutiliser le Compose de demande et le build SSR standard, sans passer par les commandes de tests. Servir les images de démonstration et publier des URLs sous `*.dem-XXX.localhost`.
2. **Tâches VS Code** : exposer les deux modes Showcase ; conserver le dashboard sans SSR sur son Compose séparé et la CI locale ; retirer Client 2 du menu sans supprimer ses commandes Make. Dépend du contrat de démarrage.
3. **Retrouver les URLs** : `make demand-urls` liste les prévisualisations actives ; `make demand-urls DEMAND=DEM-043` filtre par demande. Aucune mutation Docker. Dépend du contrat d'identification et d'URL.

## Vérification prévue

Vérifier le démarrage sans configuration dans un worktree descriptif, la réponse HTTP de la page SSR et de ses images, la cohérence entre URL annoncée et inventaire, les quatre entrées VS Code et le filtrage de deux demandes sans mutation. Aucun nouveau contrôle CI bloquant. Aucun test exécuté au cadrage.

## Analyse et découpage

Session d’origine et d’analyse : `faa09fab-3e51-4771-a6b4-2f424daad6ff`.
Branche : `demands/DEM-046-previsualisations-locales`.

Le [cadrage précédent](DEM-044-consolidation-taches-vscode.md) livrait les quatre
entrées mais refusait le SSR site en worktree de demande. Le [Make de développement](../../infra/make/Makefile.dev)
dispose déjà d’un build SSR standard. Le [Compose de demande](../../infra/docker/docker-compose.demand-dev.yml)
et son gestionnaire sont à réutiliser ; le dashboard reste séparé.
L’affichage de ports existant ne suffit pas à identifier l’URL, le mode et la
demande. Les constats runtime viennent du prototype, pas d’une recette sur cette branche.

| Carte | Portée | Dépendance |
| --- | --- | --- |
| [OPS-154](../tasks/OPS-154-demarrer-previsualisations.md) | Démarrage, SSR, images et contrat d’URL | Aucune |
| [OPS-155](../tasks/OPS-155-aligner-taches-vscode.md) | Tâches VS Code | OPS-154 |
| [OPS-156](../tasks/OPS-156-lister-urls-demandes.md) | Inventaire Make | OPS-154 |
| [OPS-157](../tasks/OPS-157-recapitulatif-hook.md) | Récapitulatif de toutes les tâches de la demande dans le chat | Aucune |

La recette d’ensemble suit les quatre cartes. Les verdicts d’implémentation sont
consignés dans les cartes correspondantes.

## Vérification et livraison

Verdict humain du 15 décembre 2026 : « ok tout est réussi », puis accord de livraison après déplacement du titre dans le bloc. CI locale : 50 bilans réussis. Les limites de recette restent détaillées dans les cartes.

Références : OPS-154 (162615f0, e9d0be8f), OPS-155 (e8634639, a162a6a4), OPS-156 (80354e1d), OPS-157 (9e834a71, 39ad58d5, c6dc2df2, 2fb1c059, 7ce22a62).
