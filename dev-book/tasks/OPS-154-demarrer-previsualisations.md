# OPS-154 — Démarrer les prévisualisations et publier leurs URLs

- Demande : [DEM-046](../demand/DEM-046-previsualisations-locales.md)
- Session de création : `faa09fab-3e51-4771-a6b4-2f424daad6ff`
- Couche : devops
- Branche : `demands/DEM-046-previsualisations-locales`
- État : implémentation validée par l’humain ; recette à deux demandes non exercée
- Dépendances : Aucune.

Prototype de référence : worktree local DEM-043 (`DEM-043-harmoniser-libelles-prerequis`). Consulter en lecture seule les commandes de démarrage, le Compose de demande et le service des images SSR ; ne pas copier ses changements non commités.

## Résultat et critères

- Périmètre : Make de développement, Compose de demande et de développement, gestionnaire d’environnement de demande, configuration Nuxt et sections de démarrage du guide.
- Démarrer Showcase en développement sans SSR et en SSR depuis un worktree sans configuration supplémentaire. En SSR, réutiliser le Compose de demande et le build SSR standard, sans commande ni conteneur de contrôle. Servir le catalogue et les images de démonstration.
- Annoncer l’URL canonique sous `*.dem-XXX.localhost` dans les deux modes. Fournir l’identité, la cible, le mode et l’URL nécessaires à l’inventaire. Garder le dashboard séparé et préserver les commandes Client 2.
- Preuves attendues : commandes et logs de démarrage, réponses HTTP de la page et de plusieurs images distinctes avec leur type, cohérence des URLs et isolation sur deux demandes. Une image générique répétée ne valide pas le critère médias.

## Réalisation et preuves

Verdict humain : diff OPS-154 validé avec les limites de recette et de test
connues ; commit local autorisé.

- Le Compose de demande réutilise les services de développement et le build SSR standard. Les deux modes chargent le catalogue versionné dans leur contenu privé. Nginx publie l’URL et les étiquettes de demande, cible, mode et URL. Le dashboard et le Compose Client 2 conservent leurs entrées distinctes.
- `make demand-up TARGET=site` : service sain, URL `http://showcase-immobilier.dem-046.localhost:22011`, `GET /fr` → `200 text/html` et `data-ssr="false"`.
- `make demand-up TARGET=site MODE=ssr` : build Nitro terminé, service sain et service client arrêté. Même URL, `GET /fr` → `200 text/html`, `data-ssr="true"` et URL canonique locale. `GET /fr/properties/bien-a-vendre` → `200 text/html`, avec le média du catalogue `appartement-atelier-medina-01.jpg`. Le proxy rejette un hôte d’une autre demande (`421`) ; ses quatre étiquettes correspondent à DEM-046.
- Médias : le dépôt principal, déduit du répertoire Git commun, fournit les originaux dans un montage en lecture seule. Pas de copie locale, d’appel backend ni de substitution. Deux JPEG réels vérifiés dans les deux modes, `appartement-atelier-medina-01.jpg` et `appartement-jardin-marina-01.jpg` : HTTP `200 image/jpeg`, leurs réponses brutes correspondent aux sources octet pour octet (SHA-256 `e23afddd17f4…` et `58d9bf470a26…`). Les variantes `/_ipx/w_540/images/…` répondent également `200 image/jpeg` en client et en SSR avec deux empreintes différentes.
- Isolation entre deux demandes actives : non exercée ; seul le rejet d’un hôte inconnu par DEM-046 est vérifié. Aucun démarrage dans un autre worktree.
- `git diff --check` réussi. `test_local_ssr.py` : 10/10 réussis. `nginx -t` réussi avec le modèle Dashboard sans fragment médias. `test_demand_environment.py` : 10/11 ; `test_commands_target_distinct_compose_projects` suppose un seul appel Compose par démarrage et échoue au déballage de la nouvelle séquence site (app saine, arrêt du mode précédent, proxy). L’adaptation de ce test n’a pas été faite à l’étape d’implémentation.
