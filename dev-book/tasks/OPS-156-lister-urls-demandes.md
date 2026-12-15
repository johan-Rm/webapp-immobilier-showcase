# OPS-156 — Lister les URLs actives globalement ou par demande

- Demande : [DEM-046](../demand/DEM-046-previsualisations-locales.md)
- Session de création : `faa09fab-3e51-4771-a6b4-2f424daad6ff`
- Couche : devops
- Branche : `demands/DEM-046-previsualisations-locales`
- État : prête à implémenter
- Dépendances : [OPS-154](OPS-154-demarrer-previsualisations.md).

Prototype de référence : worktree local DEM-043 (`DEM-043-harmoniser-libelles-prerequis`). Consulter en lecture seule la cible Make et le script d’inventaire des URLs ; ne pas copier ses changements non commités.

## Résultat et critères

- Périmètre : Make AIDE, script d’inventaire sous `infra/scripts/` et section inventaire du guide des demandes.
- `make demand-urls` liste les prévisualisations actives du projet, dont le dashboard et Showcase avec et sans SSR. `make demand-urls DEMAND=DEM-043` filtre par demande. Afficher les URLs publiées, exclure les services arrêtés et projets étrangers, et signaler une liste vide.
- Rester en lecture seule : aucun démarrage, arrêt, build, nettoyage ou changement de réservation.
- Preuves attendues : sorties globale et filtrée avec deux demandes actives, cas vide, comparaison de l’état Docker avant/après et correspondance avec les URLs annoncées.

## Réalisation et preuves

Non démarrée ; contrôles à consigner aux étapes suivantes.
