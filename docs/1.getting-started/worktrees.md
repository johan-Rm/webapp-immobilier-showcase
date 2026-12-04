# Commandes des demandes et des tâches

> Consulter les demandes et les tâches, puis préparer l’environnement d’une demande.

## Consulter les demandes et les tâches

Depuis la racine du dépôt :

```bash
make demands
make tasks
make tasks DEM-006
```

`make demands` affiche les demandes et `make tasks` leurs cartes. Ajoutez un identifiant à `make tasks` pour limiter l’affichage à une demande, y compris si elle est livrée.

Ces vues lisent les demandes et les cartes disponibles localement, y compris les fichiers non commités. Elles regroupent les copies équivalentes, indiquent leurs sources et signalent les états contradictoires ou les sources manquantes. Elles ne modifient pas les fichiers et ne récupèrent pas de données distantes.

## Espaces documentaires de demande

Pour ouvrir un espace de demande, depuis le dépôt principal et avec le SHA complet de la base choisie :

```bash
make demand-open DEMAND=DEM-NNN SUBJECT=sujet BASE=<sha-develop>
```

Remplacez l’identifiant, le sujet et le SHA par les valeurs de la demande. Le sujet utilise des lettres minuscules, des chiffres et des tirets. La commande crée une branche de demande et son worktree dans le dossier voisin du dépôt. Elle ne démarre aucun service et ne copie aucun secret.

## Préparer et démarrer un environnement

Dans le worktree de la demande, préparez l’environnement et renseignez les accès API nécessaires :

```bash
make demand-env
make demand-setup TARGET=site
make demand-up TARGET=site
```

Utilisez `TARGET=dashboard` pour préparer et démarrer le dashboard. Les commandes indiquent l’adresse et le port de chaque cible ; le site et le dashboard utilisent des ports et des projets distincts. L’API distante et ses données peuvent être partagées : les écritures nécessitent un projet de test explicitement affecté.

Pour arrêter une cible, utilisez `make demand-down TARGET=site` ou `make demand-down TARGET=dashboard`. Pour consulter ses journaux, utilisez `make demand-logs` avec la cible concernée.

## Utiliser les fixtures de test

Depuis le worktree de la demande, démarrez ou arrêtez les fixtures de la cible :

```bash
make demand-test-up TARGET=site
make demand-test-down TARGET=site
```

Remplacez `site` par `dashboard` si nécessaire. Le mode test utilise le port réservé à la demande et ne lit pas les secrets de développement.

## Après un déplacement du worktree

Si le worktree a été déplacé, vérifiez son identité Git et les ressources Docker associées avant de mettre à jour le chemin enregistré :

```bash
make demand-env-rebind
```

La commande conserve les ports et le suffixe existants. Elle ne déplace ni le worktree ni les ressources et refuse notamment une réservation absente ou une situation ambiguë.

## Publication et clôture

La [procédure de publication et de clôture](../controles/controle-contributions.md#publication-et-clôture-dun-espace-de-demande) décrit les vérifications à effectuer après la revue et la fusion. Avant toute clôture, confirmez que personne n’utilise encore le worktree : un état Git propre ne suffit pas à le démontrer.
