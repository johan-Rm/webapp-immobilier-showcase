# Correctif temporaire de node-pre-gyp

Le correctif `node-pre-gyp-tar8.patch` adapte `@mapbox/node-pre-gyp` 2.0.3 à `tar` 8.0.2, imposé pour corriger les avis de sécurité présents dans la version 7. Il est lié à cette version précise de `node-pre-gyp` et n'est pas un correctif officiel du projet amont.

Lors de chaque mise à jour des dépendances ou réexamen des alertes de sécurité, vérifier si une version publiée de `@mapbox/node-pre-gyp` ou de son consommateur `@vercel/nft` rend ce correctif inutile. Si oui, retirer ensemble le patch, l'entrée `patchedDependencies`, l'override `tar` devenu inutile et les copies Docker du dossier `patches`, puis régénérer le verrouillage et vérifier l'installation, la construction et l'audit. Ne pas supprimer ces éléments sur la seule foi d'un numéro de version : vérifier leur compatibilité et les avis restants.

Le projet ne met pas en place de surveillance automatique : ce réexamen a lieu pendant la maintenance des dépendances.
