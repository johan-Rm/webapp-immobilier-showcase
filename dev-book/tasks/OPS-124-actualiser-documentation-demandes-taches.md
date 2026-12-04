# OPS-124 — Actualiser la documentation des demandes et des tâches

- Demande : DEM-032
- Type : consolidation
- Couche : devops
- Session de création : `23326a0d-23f3-475d-8674-13605d097eeb`
- Branche : `demands/DEM-032-legacy-conventions`
- Worktree : `.`
- État : implémentée ; vérification humaine en attente.
- Chemins autorisés : `docs/1.getting-started/worktrees.md`, son index et les guides du projet qui référencent cette page ou décrivent les anciennes commandes de couche ; autres documents directement concernés par leurs liens et descriptions.
- Dépendances : OPS-116 à OPS-123 ; réaliser après les changements de commandes et de documentation de ces tâches.

## Résultat et critères

Reprendre le guide des demandes et des tâches à partir des commandes et comportements effectivement disponibles en fin de DEM-032. Expliquer leur utilisation au présent, avec un ton de documentation durable : objectif, contexte d'exécution, commandes, paramètres et limites utiles.

Retirer les formulations de journal ou de transition, notamment celles qui décrivent la conservation des anciens worktrees de couche et les « nouvelles missions ». Ne pas présenter les anciennes commandes ou lanes retirées comme des fonctionnalités actuelles. Conserver et expliquer les fonctions de demande réellement disponibles, y compris les espaces de demande lorsqu'ils restent nécessaires ; distinguer leur usage des anciens mécanismes de couche.

Examiner les références actives au guide et les passages qui décrivent les anciennes couches, notamment dans l'index de démarrage, les guides d'installation et Nginx, et le workflow IA. Adapter les titres, descriptions, liens et ancres affectés. Si le guide est renommé, mettre à jour tous ses liens actifs sans réécrire les traces historiques.

Ne pas modifier le fonctionnement des commandes, les conventions ou les contrôles dans cette tâche. Ne pas contrôler automatiquement le contenu ou la présence des fichiers du dev-book. Vérifier la correspondance avec les commandes et scripts existants par lecture, puis exécuter les vérifications documentaires adaptées si elles respectent cette exclusion. La relecture humaine apprécie le ton, la clarté et la pertinence ; un contrôle technique ne prouve pas l'exactitude de toutes les explications.

## Réalisation et preuves

Le guide des demandes et des tâches a été réécrit au présent et recentré sur les commandes disponibles. Son entrée dans l'index et deux références qui présentaient les anciennes couches comme un usage courant ont été adaptées. Les commandes ont été rapprochées des recettes Make et des scripts correspondants par lecture.

Vérifications : `git diff --check` limité aux quatre documents modifiés ; `make conventions-tests-docs` réussit ses trois étapes, sans contrôler le dev-book. Aucun service ni commande de création de worktree n'a été exécuté. La clarté, la complétude et l'exactitude des explications restent soumises à la relecture humaine.

## Verdict humain

Aucun verdict humain.

## Commits

Aucun commit de tâche.
