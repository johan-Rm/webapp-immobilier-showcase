# Showcase Immobilier

Application de démonstration immobilière permettant de présenter un catalogue
de biens et de faciliter la prise de contact. Elle utilise Nuxt, Vue, TypeScript
et Bun, avec rendu côté serveur et prise en charge du français, de l’anglais
et de l’espagnol.

## Organisation du dépôt

- `webapp/` : application, sites clients, tests et données de démonstration.
- `infra/` : infrastructure locale, configuration Docker, Nginx et Make.
- `codebase-integrity/` : vérificateurs des conventions et tests de ces vérificateurs.
- `docs/` : documentation du projet.
- `dev-book/` : demandes, cartes et suivi des travaux.
- `design/` : ressources de création graphique et références visuelles.
- `.github/` : automatisations GitHub.
- `Makefile` : point d’entrée des commandes du projet.

## Installation locale

Les prérequis, la configuration de l’environnement et les étapes de démarrage
sont décrits dans le [guide d’installation locale](https://github.com/johan-Rm/webapp-immobilier-showcase/blob/develop/docs/1.getting-started/setup-local.md).

## Vérifications

Le [sommaire des conventions techniques](https://github.com/johan-Rm/webapp-immobilier-showcase/blob/develop/docs/10.conventions-techniques/index.md) donne accès aux règles du projet.
Le [guide de validation continue](https://github.com/johan-Rm/webapp-immobilier-showcase/blob/develop/docs/3.application/ci-conventions-validation.md) explique leur vérification.
