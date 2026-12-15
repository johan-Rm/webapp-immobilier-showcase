# OPS-156 — Lister les URLs actives globalement ou par demande

- Demande : [DEM-046](../demand/DEM-046-previsualisations-locales.md)
- Session de création : `faa09fab-3e51-4771-a6b4-2f424daad6ff`
- Couche : devops
- Branche : `demands/DEM-046-previsualisations-locales`
- État : implémentée et validée par l’humain
- Dépendances : [OPS-154](OPS-154-demarrer-previsualisations.md).

Prototype de référence : worktree local DEM-043 (`DEM-043-harmoniser-libelles-prerequis`). Consulter en lecture seule la cible Make et le script d’inventaire des URLs ; ne pas copier ses changements non commités.

## Résultat et critères

- Périmètre : Make AIDE, script d’inventaire sous `infra/scripts/` et section inventaire du guide des demandes.
- `make demand-urls` liste les prévisualisations actives du projet, dont le dashboard et Showcase avec et sans SSR. `make demand-urls DEMAND=DEM-043` filtre par demande. Afficher les URLs publiées, exclure les services arrêtés et projets étrangers, et signaler une liste vide.
- Rester en lecture seule : aucun démarrage, arrêt, build, nettoyage ou changement de réservation.
- Preuves attendues : sorties globale et filtrée avec deux demandes actives, cas vide, comparaison de l’état Docker avant/après et correspondance avec les URLs annoncées.

## Réalisation et preuves

L’inventaire recoupe le projet Compose propre au dépôt, l’identité Git du
worktree, le proxy publié et le service web actif. Il lit les ports Docker
et le mode du proxy Showcase, sans lire les variables d’environnement des
conteneurs ni réserver de port.

- Global et filtre `DEMAND=DEM-046` : dashboard client sur
  `http://dashboard.dem-046.localhost:22013/connexion` et Showcase SSR sur
  `http://showcase-immobilier.dem-046.localhost:22011/fr`, aux ports annoncés
  par les tâches. Le filtre `DEMAND=DEM-043` a rendu une liste vide.
- Registre de réservation (contenu et date), conteneurs, ports, réseaux et images
  inchangés avant et après les inventaires.
- Deux demandes actives simultanées vérifiées sur des métadonnées Docker
  simulées : Showcase client et SSR, dashboard, filtre, cas vide et exclusion
  d’un service arrêté et d’un projet étranger. Une seule demande était
  active dans Docker ; aucune autre demande n’a été démarrée pour la recette.

Verdict humain : OPS-156 validée avec les limites de recette ci-dessus.
