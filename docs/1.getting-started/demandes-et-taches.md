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
make demand-up TARGET=site
```

Cette commande démarre le développement sans SSR. Pour effectuer le build
standard et démarrer le SSR au même hôte, utilisez
`make demand-up TARGET=site MODE=ssr`. Les modes se remplacent dans une même
demande. La commande affiche l’URL `showcase-immobilier.dem-XXX.localhost`
avec son port réservé.

Le catalogue de démonstration est versionné, pas ses photos. Les deux modes
montent en lecture seule le dossier `public/images` de Showcase du dépôt
principal, sans copie dans le worktree de demande. Dans un nouveau clone,
[restaurez d’abord les originaux dans le dépôt principal](setup-local.md).

Utilisez `TARGET=dashboard` pour démarrer le dashboard, avec son projet et
son port distincts. L’API distante et ses données peuvent être partagées :
les écritures nécessitent un projet de test explicitement affecté.

Pour arrêter une cible, utilisez `make demand-down TARGET=site` ou `make demand-down TARGET=dashboard`. Pour consulter ses journaux, utilisez `make demand-logs` avec la cible concernée.

## Démarrer depuis VS Code ou Agents

Les tâches s’exécutent depuis le dossier ouvert, sans repli vers le checkout
principal. Dans le checkout principal :

| Tâche Docker | Adresses par défaut |
| --- | --- |
| Site en développement (Showcase Immobilier ou Client 2) | `http://localhost:3000` pour le site sélectionné |
| Site SSR | `http://showcase-immobilier.preprod.localhost:8080` et `http://client2.preprod.localhost:8080` |
| Dashboard | `http://dashboard.preprod.localhost:8080/connexion` ; proxy lié à la boucle locale |

Les trois hôtes SSR passent par le proxy Nginx : le port ne suffit pas pour
choisir le site. Les tâches SSR partagent le port du proxy du checkout principal ;
ne lancez pas ces deux piles simultanément sur le même port.

Dans un worktree de demande, la tâche site démarre Showcase en développement
et la tâche dashboard démarre le dashboard en développement. Par exemple pour
DEM-044, les adresses de proxy sont
`http://showcase-immobilier.dem-044.localhost:<port-proxy-site>` et
`http://dashboard.dem-044.localhost:<port-proxy-dashboard>/connexion`.
Client 2 en développement et le site SSR sont refusés dans ce contexte.

`make demand-ports` affiche les noms et ports publiés des conteneurs Compose
actifs, y compris ceux des autres piles. Pour une demande, repérez les
conteneurs de sa cible (site ou dashboard) et utilisez le port publié du
conteneur Nginx avec l’hôte annoncé au démarrage. Le port du conteneur web
est l’accès direct, distinct du port du proxy.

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

Avant toute clôture, confirmez que personne n’utilise encore le worktree : un état Git propre ne suffit pas à le démontrer.
