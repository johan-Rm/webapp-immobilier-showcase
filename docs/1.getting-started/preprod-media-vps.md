# Médias Showcase en préprod VPS

## Chemins des médias

- Hôte VPS : `/var/www/graines-digitales/webapps/showcase-immobilier/public/images`.
- Backend : `WEBAPPS_HOST_DIR=/var/www/graines-digitales/webapps`, monté sur `/srv/webapps`.
- Projet backend : chemin média relatif `showcase-immobilier/public/images`.
- Frontend SSR : montage en lecture seule sur `/app/.output/public/images` et
  `/app/public/images` (sources IPX pour `@nuxt/image`).
- Content-sync : montage en écriture sur `/app/public/images`.
- Edge Nginx : montage en lecture seule sur `/var/www/showcase-immobilier/images`.
- URL publique inchangée : `/images/<fichier>` ; transformations : `/_ipx/...`.

Dans le `.env.preprod` du VPS, définir explicitement :

```dotenv
MEDIA_HOST_DIR=/var/www/graines-digitales/webapps/showcase-immobilier/public/images
EDGE_ALIAS=showcase-immobilier-webapp-ssr
```

Une valeur explicite de `MEDIA_HOST_DIR` prime sur le défaut Compose.
Le domaine et l’alias edge conservent leur suffixe `webapp` ; le dossier du projet
backend est `showcase-immobilier`.

## Nginx et nouveaux uploads

Le vhost edge `showcase-immobilier-webapp.conf` sert `/images/` directement depuis
le volume. Cela rend disponibles les fichiers ajoutés après le build Nuxt, sans
rebuild. L’authentification préprod reste héritée du serveur. Le sous-dossier
`/images/originals/` est bloqué : ces fichiers servent à la régénération backend.

Pour ajouter un montage au service edge, recréer le conteneur Nginx : un reload
ne modifie pas ses montages. Vérifier la configuration avec `nginx -t` avant
tout reload.

## Contrôles à effectuer sur le VPS

1. Vérifier les montages effectifs de backend, worker, frontend et Nginx avec
   `docker inspect`, sans afficher les secrets d’environnement.
2. Vérifier que le chemin média en BDD et les montages actifs désignent le
   même dossier Showcase, sans modifier la configuration des autres projets.
3. Tester une image existante sous `/images/` avec l’authentification préprod.
4. Uploader un média via le dashboard, puis tester son URL `/images/` et sa
   transformation `/_ipx/` sans rebuild. Vérifier l’affichage dans un navigateur.
5. Vérifier que `/images/originals/` retourne 404.

## Git

`public/images/` est ignoré, y compris `public/images/originals/`. Le volume VPS est séparé du checkout. Ne pas utiliser `git add -f` pour les médias.
