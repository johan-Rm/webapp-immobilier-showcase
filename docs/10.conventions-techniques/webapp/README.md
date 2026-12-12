# Application web

## Rôle et responsabilités

- Héberger les **sites publics**, le Dashboard, le BFF, les services et le code partagé de l’application.
- Regrouper les **tests applicatifs** et les données de démonstration.
- Porter les règles de **qualité du code** communes à ces périmètres et les exigences d’audit des dépendances.

## Conventions techniques

### Qualité applicative par cible

Les contrôles de qualité examinent le code de la **cible**, le catalogue immobilier, le BFF, les services et le code partagé, y compris lorsque la cible ne les utilise pas. Les scripts d’outillage sont exclus.

- Signaler pour relecture une fonction de plus de **50 lignes** ou de complexité supérieure à **10**. Les fonctions imbriquées comptent dans la longueur, mais pas dans la complexité de leur parent.
- Bloquer les instructions `debugger` et signaler les journaux susceptibles de contenir des données de requête ou de réponse. Une exception à un blocage identifie un fichier, une ligne et une empreinte et indique sa justification, son approbation humaine et son expiration. Refuser les exceptions invalides ou expirées et les instructions sans exception valable.

### Duplication de code applicatif

Examiner séparément les **composables JavaScript et TypeScript**, la **logique applicative** (composables, services JavaScript et TypeScript et blocs `script setup` Vue, comparés entre eux) et les **blocs template Vue**. Le contrôle couvre les sources applicatives du socle, du BFF, des services, du code partagé, du Dashboard et des sites, sans séparer les cibles. Les tests, déclarations de types et sources générées ne font pas partie du corpus.

Signaler les fragments textuels identiques d’au moins **10 lignes non vides et 200 caractères** après normalisation des espaces. Indiquer les deux fichiers et leurs lignes d’origine. Un signalement demande une relecture, pas une mutualisation automatique. L’automatisation historique par cible conserve son périmètre et compare aussi avec les autres cibles.

### Audit des dépendances

L’audit examine les avis de sécurité connus pour les dépendances du **produit et de l’outillage**, y compris les dépendances de développement.

- Bloquer les avis **high et critical** non exemptés. Les niveaux inférieurs sont informatifs.
- Limiter toute exception à un paquet et un avis précis, avec une justification et une échéance valide. Refuser les exceptions expirées.
- Signaler les paquets non analysés et refuser un inventaire absent, une analyse incomplète ou une réponse inexploitable.
- Conserver les empreintes des inventaires et les résultats sans exposer de secrets. Ne pas corriger les dépendances automatiquement.
