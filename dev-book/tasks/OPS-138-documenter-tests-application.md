# OPS-138 — Guider l’écriture des tests applicatifs

- Demande : [DEM-038](../demand/DEM-038-cartographie-guide-tests.md)
- Session de création : `19045668-780e-4296-9c4d-15b1b9979e5c`
- Couche : devops
- Branche : `demands/DEM-038-cartographie-guide-tests`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-038-cartographie-guide-tests`
- État : prête
- Chemins autorisés : `docs/3.application/tester-application.md`, `docs/3.application/index.md`, `dev-book/demand/DEM-038-cartographie-guide-tests.md`, `dev-book/tasks/OPS-138-documenter-tests-application.md`.
- Dépendances : aucune.

## Résultat et critères

Écrire un guide court « Tester l’application » et l’ajouter au sommaire Application. Expliquer pour trois exemples existants le niveau choisi, l’emplacement, les données, le résultat observable et la limite de la preuve :

- Serveur : [projectLocales.vitest.ts](../../webapp/server/utils/projectLocales.vitest.ts), lecture des contenus locaux sans configuration Symfony.
- Formulaire : [AccessForm.nuxt.vitest.ts](../../webapp/dashboard/tests/AccessForm.nuxt.vitest.ts), saisie préservée et alerte après refus simulé ; préciser que ce modèle Dashboard est hors recette Showcase et ne valide pas l’API réelle.
- Navigateur : [home.smoke.spec.ts](../../webapp/tests/e2e/home.smoke.spec.ts), contrôle de rendu sur la page française et absence d’erreurs navigateur collectées ; ni couverture exhaustive des parcours ni comparaison visuelle.

Renvoyer à la [documentation des fixtures](../../docs/3.application/contenus-et-fixtures.md). Relire les exemples et vérifier sommaire et liens avec le contrôle documentaire existant. Ne pas recopier le workflow AIDE ou la recette et ne pas changer les tests ni les conventions.

## Réalisation et preuves

Les trois fichiers d’exemple et le sommaire Application existent. Le chemin du nouveau guide est libre. En livraison, contrôler les liens, l’inscription au sommaire et les limites de chaque exemple avec le contrôle documentaire existant et la relecture humaine.

Implémentation en attente du verdict et du commit d’OPS-137, conformément au séquencement de l’étape.

## Verdict humain

Aucun verdict humain.

## Commits

Aucun.
