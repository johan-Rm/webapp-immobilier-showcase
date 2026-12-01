# Worktrees de demande et de couche

> Préparer les environnements des demandes et conserver les environnements de couche historiques.

Les worktrees de couche existants sont conservés. Les nouvelles missions utilisent un worktree de demande.

Le routage des missions est défini dans [AGENTS.md](../../AGENTS.md#6-processus-de-développement).

Depuis la racine, les commandes `make demands`, `make tasks` et `make tasks DEM-006` affichent les demandes et cartes.

`demands` et `tasks` lisent le tmp du principal, les demandes versionnées et les
cartes de tous les worktrees locaux, y compris les cartes non commitées. Les copies
équivalentes sont regroupées avec leurs chemins sources. Les états partiels,
contradictions et sources manquantes restent visibles. Une clôture explicite exclut
la demande de la vue courante malgré les anciens états « à livrer » ; le filtre
`tasks DEM-NNN` permet aussi de consulter une demande déjà livrée. Sans preuve de
clôture reconnue, la demande reste affichée avec son état déclaré, à examiner.
Ces vues ne modifient aucun état et n’effectuent aucun fetch.

## Espaces documentaires de demande

À l’analyse, vérifier `develop` local et ouvrir l’espace depuis le dépôt principal :

```bash
make demand-open DEMAND=DEM-NNN SUBJECT=sujet BASE=<sha-develop>
```

La branche et le dossier utilisent `DEM-NNN-sujet`. Les nouvelles demandes sont créées dans le dossier frère `<nom-du-dépôt>.worktrees/`. Les demandes déjà enregistrées dans l’ancien dossier interne restent utilisables sur place. Le sujet comprend des lettres minuscules, chiffres et tirets. Pour reprendre un ancien espace sur `demands/DEM-NNN`, omettre `SUBJECT`. L’ouverture ne démarre aucun service et ne copie aucun secret.

Après un déplacement explicite par Git, une divergence de chemin dans le registre bloque les commandes de la demande. Vérifier d’abord l’identité Git, les fichiers locaux et les ressources Docker associées à l’ancien emplacement. Depuis le worktree déplacé, une fois les ressources ambiguës traitées explicitement et les données préservées :

```bash
make demand-env-rebind
```

Cette commande conserve les ports et le suffixe de la réservation existante. Elle refuse une réservation absente, un ancien chemin occupé, une identité ambiguë, Docker inaccessible, un conteneur lié à un autre chemin ou tout réseau Compose identifié pour la demande. Elle ne déplace pas le worktree et ne supprime aucune ressource. Lister et examiner les ressources sans labels reconnus séparément ; leur absence n’est pas démontrée par ce contrôle. Si le registre ne contient aucune entrée, ne pas utiliser cette commande pour en créer une : vérifier l’environnement et ses ressources avant toute nouvelle préparation.

Depuis le worktree de la demande, préparer le fichier d’environnement puis renseigner les accès API nécessaires sans copier automatiquement de secrets :

```bash
make demand-env
make demand-setup TARGET=site
make demand-up TARGET=site
make demand-setup TARGET=dashboard
make demand-up TARGET=dashboard
```

Les commandes affichent l’adresse locale et son port. Les adresses sont stables pour la demande ; les projets et ports du site et du dashboard sont distincts. L’API distante et ses données peuvent être partagées. `make demand-down TARGET=site` ou `TARGET=dashboard` arrête uniquement la cible. `make demand-test-up TARGET=site` lance les fixtures sur le port de test réservé ; `make demand-test-down TARGET=site` les arrête. Le mode test ne lit pas les secrets de développement.

### Vérifier deux demandes simultanées

Prérequis : deux worktrees de demande distincts, Docker et Compose disponibles, accès API configuré si le parcours le nécessite. Dans deux terminaux, entrer respectivement dans chaque worktree et lancer `make demand-env`, `make demand-setup TARGET=site`, puis `make demand-up TARGET=site`. Ouvrir les deux adresses affichées et vérifier le parcours attendu. Arrêter le site de la première demande avec `make demand-down TARGET=site` et vérifier que la seconde répond toujours. Répéter avec `TARGET=dashboard` lorsque le dashboard est concerné. Enfin arrêter les seules cibles démarrées. Cette recette observe les serveurs locaux ; elle ne démontre pas l’isolation des données de l’API partagée.

Consigner les étapes dans le journal et suivre le [contrôle des contributions](../controles/controle-contributions.md#publication-et-clôture-dun-espace-de-demande) pour la clôture après squash. Une activité humaine sur le worktree ne peut pas être déduite de sa propreté Git.

L’API Symfony reste extérieure : les écritures exigent un projet de test explicitement affecté.
