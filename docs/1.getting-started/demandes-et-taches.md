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

Dans le worktree de la demande, démarrez Showcase avec le catalogue de
démonstration, sans préparer d’accès API :

```bash
make demand-up TARGET=showcase-immobilier
```

Cette commande démarre le développement sans SSR. Pour effectuer le build
standard et démarrer le SSR au même hôte, utilisez
`make demand-up TARGET=showcase-immobilier MODE=ssr`. Les modes se remplacent dans une même
demande. La commande affiche l’URL `showcase-immobilier.dem-XXX.localhost`
avec son port réservé.

Le catalogue de démonstration est versionné, pas ses photos. Les deux modes
montent en lecture seule le dossier `public/images` de Showcase du dépôt
principal, sans copie dans le worktree de demande. Dans un nouveau clone,
[restaurez d’abord les originaux dans le dépôt principal](setup-local.md).

Utilisez `TARGET=dashboard` pour démarrer le dashboard, avec son projet et
son port distincts. L’API distante et ses données peuvent être partagées :
les écritures nécessitent un projet de test explicitement affecté.

Pour arrêter une cible, utilisez `make demand-down TARGET=showcase-immobilier` ou `make demand-down TARGET=dashboard`. Pour consulter ses journaux, utilisez `make demand-logs` avec la cible concernée.

## Démarrer depuis VS Code ou Agents

Ouvrez le worktree de la demande dans VS Code ou Agents. Les tâches s’exécutent
depuis le dossier ouvert, sans repli vers le checkout principal.

| Tâche Docker | Commande | Adresse de la demande |
| --- | --- | --- |
| Démarrer Showcase Immobilier sans SSR | `make demand-up TARGET=showcase-immobilier` | `http://showcase-immobilier.dem-XXX.localhost:<port-site>/fr` |
| Démarrer Showcase Immobilier en SSR | `make demand-up TARGET=showcase-immobilier MODE=ssr` | Même adresse ; remplace le mode sans SSR |
| Démarrer le dashboard sans SSR | `make demand-up TARGET=dashboard` | `http://dashboard.dem-XXX.localhost:<port-dashboard>/connexion` |
| Lancer la CI locale | `bash infra/scripts/run-local-ci.sh` | — |

Utilisez les ports annoncés au démarrage. Le dashboard utilise son propre
Compose et ne remplace pas Showcase. Dans le checkout principal, les commandes
Make historiques restent accessibles en terminal (`make dev-webapp-localhost`,
`make dev-webapp-ssr BUILD=1`, `make dev-dashboard-ssr BUILD=1`) ; elles ne
démarrent pas les environnements de demande. Client 2 n’est plus proposé
dans les tâches VS Code ; ses commandes Make ne changent pas.

## Retrouver les URLs des prévisualisations actives

`make demand-urls` liste les URLs publiées dans ce dépôt, avec la demande,
la cible et le mode (`client` ou `ssr`). Pour limiter la liste à une demande,
utilisez `make demand-urls DEMAND=DEM-043`. Les services arrêtés et les piles
étrangères ne sont pas inclus ; la commande n’effectue aucune modification.

Pour diagnostiquer les ports des conteneurs Compose, utilisez
`make demand-ports`. Le port du conteneur web donne un accès direct,
distinct de l’URL publiée par le proxy.

## Utiliser les fixtures de test

Les contrôles runtime et les quatre tâches VS Code fonctionnent seuls. Pour enchaîner des contrôles sans reconstruire le serveur, démarrez-le dans un terminal et consultez son état ou arrêtez-le depuis un autre :

```bash
make demand-test-up TARGET=showcase-immobilier
make demand-test-status TARGET=showcase-immobilier
make demand-test-down TARGET=showcase-immobilier
```

Le serveur manuel reste actif jusqu’à Ctrl+C ou à son arrêt explicite. Après modification des sources, arrêtez-le puis lancez `make checks-image-rebuild`. La préparation simple (`make checks-image-prepare`) ne construit que si l’image manque.

Les trois cibles techniques sont `showcase-immobilier`, `dashboard` et `client2-immobilier`. La dernière ne propose pas de prévisualisation de demande. Le port de test est commun aux cibles d’une demande : arrêtez la cible précédente avant de changer. Hors demande, le port par défaut est 19856, configurable par `WEBAPP_TEST_PORT`.

Pour DEM-047, le proxy se nomme `gd-dem-047-showcase-immobilier-nginx-1` et le serveur de test `gd-dem-047-showcase-immobilier-runtime-server`. Un autre clone ne doit pas les reprendre. Avant migration, utilisez `demand-down` pour les anciennes prévisualisations et `demand-test-down` pour les anciennes fixtures, avec la cible concernée.

## Après un déplacement du worktree

Si le worktree a été déplacé, vérifiez son identité Git et les ressources Docker associées avant de mettre à jour le chemin enregistré :

```bash
make demand-env-rebind
```

La commande conserve les ports et le suffixe existants. Elle ne déplace ni le worktree ni les ressources et refuse notamment une réservation absente ou une situation ambiguë.

## Publication et clôture

Avant toute clôture, confirmez que personne n’utilise encore le worktree : un état Git propre ne suffit pas à le démontrer.
