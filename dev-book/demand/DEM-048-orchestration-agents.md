# DEM-048 — Harmoniser l’orchestration AIDE des deux agents

- Type : consolidation
- Session de création et de réalisation : `01a27f24-301f-7152-b7b8-1d1c69653014`
- Cadrage confirmé le 16 décembre 2026, sans tâche supplémentaire.

## 01 · Constat et décisions

Development autorise des commits sans accord intermédiaire, contrairement à Consolidation. Aucune fiche ne relie les cinq étapes aux trois skills principaux. Limiter les modifications aux § 5 et 7 des deux fiches et aux références obsolètes de la configuration. Ne modifier ni les skills ni la CI/CD.

Avant chaque commit local, présenter le diff complet et attendre l’accord humain explicite avant de committer et de poursuivre, même pour une tâche indépendante. Renouveler l’accord si le diff change. Distinguer accord et verdict CI. Écrire les tests pendant l’implémentation ; réserver les vérifications automatisées du produit à GitHub et les vérifications manuelles ponctuelles à l’humain sur demande. Maintenir les contrôles opérationnels Git.

## 02 · Analyse et arbitrages du 18 décembre 2026

Sur `develop` à `5fc0dab9`, conserver le rappel de lecture obligatoire dans les deux fiches. Afficher les cinq étapes : Interviewer (01), Analyser et découper (02), Implémenter (03), Vérifier et arbitrer (04), Livrer (05). Les skills principaux invoquent les auxiliaires. Respecter les validations sans imposer de pause supplémentaire ni enchaîner les skills. Permettre une étape isolée.

Le cadrage prévoyait de retirer six références, puis l’humain a retenu « Retirer les dix » après identification de quatre autres chemins absents. Après rattachement, les deux skills `implementer-*` couvrent bien 02 et 03 et les noms `realiser-*` ne sont plus disponibles. Décision finale : « Garder implementer-* ». Conserver ces deux références et retirer uniquement les huit autres, sans ajout ni remplacement.

## Matrice des tâches

| Carte | Couche | Résultat | Prérequis |
|---|---|---|---|
| [OPS-163](../tasks/OPS-163-orchestration-agents.md) | devops | Aligner les deux fiches et la configuration | Aucun |
