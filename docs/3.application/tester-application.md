# Tester l’application

Choisissez un exemple selon le résultat à vérifier : une valeur lue côté
serveur, la réaction d’un formulaire ou le rendu d’une page dans le navigateur.
Le guide [Contenus, médias et fixtures](contenus-et-fixtures.md) décrit les
données de démonstration ; [TEST.md](../../TEST.md) regroupe les commandes.

## Serveur : vérifier la lecture de la configuration locale

Prenez [projectLocales.vitest.ts](../../webapp/server/utils/projectLocales.vitest.ts)
comme modèle pour tester un utilitaire serveur avec Vitest, à côté du module.
Le test écrit un YAML dans un dossier temporaire et désigne ce dossier par
`CONTENT_PATH`. Il vérifie que la langue source et la liste dédupliquée sont
renvoyées, puis couvre le rejet d’une configuration incohérente. La preuve
porte sur la lecture du contenu local, indépendamment de Symfony.

## Formulaire : vérifier la réaction après un refus

Prenez [AccessForm.nuxt.vitest.ts](../../webapp/dashboard/tests/AccessForm.nuxt.vitest.ts)
comme modèle pour un test de composant Nuxt, dans les tests de la cible. Cet
exemple du Dashboard monte le formulaire avec des saisies fictives et simule
un refus du BFF. Il vérifie que la saisie est conservée et qu’une alerte
accessible affiche le refus. Comme le BFF est simulé, le résultat ne valide
pas l’API réelle.

## Navigateur : vérifier le rendu de la page d’accueil

Prenez [home.smoke.spec.ts](../../webapp/tests/e2e/home.smoke.spec.ts) comme
modèle pour un parcours Playwright dans les tests de bout en bout. Sur le
serveur de fixtures Showcase, il ouvre la page française et vérifie que le
contenu principal est visible et qu’aucune erreur navigateur n’est collectée.
La capture sert à vérifier qu’une image est produite ; une comparaison
visuelle demanderait une image de référence.
