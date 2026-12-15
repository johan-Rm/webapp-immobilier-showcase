# SonarQube Cloud

> Prévisualiser le périmètre et exécuter les analyses SonarQube Cloud de Showcase Immobilier dans un environnement isolé.

SonarQube Cloud complète les contrôles de qualité du projet. Les conventions propres à l’application, comme la structure du `script setup`, le placement des types et les règles d’`<AppImage>`, restent vérifiées par Codebase Integrity.

## Prévisualisation locale

Depuis la racine du worktree, `make third-party-tests-sonar-preview` affiche les chemins et empreintes des fichiers applicatifs suivis retenus : code de la cible, catalogue immobilier, serveur, services et code partagé. La sélection exclut les tests, les contenus, les médias, les secrets et les fichiers générés ; elle refuse les liens symboliques et un périmètre vide. La copie temporaire sert uniquement à vérifier la préparation puis est supprimée. Elle ne constitue pas un confinement du scanner ni une analyse Sonar ; un fichier suivi peut lui-même contenir une donnée sensible.

## Analyse réelle

Renseigner `SONAR_ORGANIZATION`, `SONAR_PROJECT_KEY` et `SONAR_TOKEN` dans `webapp/.env` à partir du modèle `webapp/.env.example`. Conserver les autres valeurs du fichier local. La branche courante est lue depuis Git.

Depuis la racine du dépôt, lancer `make third-party-tests-sonar`. Prérequis sur Linux x64, Git, Make, Python 3, Bubblewrap, `socat`, `curl`, `unzip`, `sha256sum` et l’accès réseau au service. Le projet SonarQube Cloud doit accepter les analyses par scanner. La commande vérifie la configuration avant de télécharger le scanner officiel, contrôle son empreinte puis l’exécute. Elle supprime le scanner temporaire en fin d’exécution. Un scanner déjà installé hors du dépôt peut être fourni via `SONAR_SCANNER_HOME`.

Les sources sont copiées puis montées en lecture seule dans un environnement isolé. Un relais éphémère limite les connexions aux destinations Sonar Cloud UE prévues et refuse les adresses non publiques. Les fichiers temporaires et la socket sont supprimés à la fin.

Le scanner inspecte localement la copie sélectionnée et envoie un rapport contenant le code source analysé. SonarQube Cloud traite ce rapport et calcule les résultats visibles dans le tableau de bord. [Centre de confiance SonarSource](https://www.sonarsource.com/trust-center/)

La sortie locale affiche le projet, la branche, le nombre de fichiers préparés, le tableau de bord et le lien de suivi de la tâche. « Analyse SonarQube soumise » confirme le dépôt du rapport. Le lanceur suit ensuite cette tâche, sans reprendre la dernière analyse de la branche. L’affichage des résultats des branches secondaires dépend de l’abonnement. [Offres SonarQube Cloud](https://docs.sonarsource.com/sonarqube-cloud/administering-sonarcloud/managing-subscription/subscription-plans)

Un journal privé par exécution reste sous `webapp/.tmp/sonarqube/` avec permissions limitées ; le token connu est masqué et le journal est tronqué à 4 Mio. Ces journaux restent sur l'hôte jusqu'à leur suppression manuelle ciblée. Leur contenu peut comprendre des métadonnées du projet. Un rapport de soumission ne prouve ni la réussite distante ni l'exhaustivité des fichiers analysés.

## Lire le résultat dans le terminal et dans GitHub Actions

Après la soumission, le lanceur interroge SonarCloud toutes les 5 secondes pendant 120 secondes au maximum, requêtes comprises. Ce délai ne couvre pas le téléchargement ni le scan. Le jeton utilisé pour soumettre doit aussi permettre de consulter la tâche et le Quality Gate de l’analyse correspondante.

- **Traitement** : `SUCCESS` signifie que SonarCloud a traité le rapport, pas que le Quality Gate est satisfait. `FAILED` et `CANCELED` indiquent un échec ou une annulation. Avec `UNKNOWN`, le traitement n’a pas pu être confirmé.
- **Quality Gate** : `OK`, `WARN` ou `ERROR` indiquent respectivement une réussite, un avertissement ou un refus. Un délai dépassé, un accès refusé ou une réponse inexploitable ne valent pas réussite. Le verdict peut rester indisponible même après un traitement réussi.
- **Nouveau code** : les notes de fiabilité, sécurité et maintenabilité vont de A à E. Pour les points sensibles examinés, `0 %` est une mesure. Une condition absente ou inexploitable est indiquée comme indisponible.
- **Avertissements** : seuls les décomptes par catégorie du journal du scanner sont publiés. Les messages non reconnus sont regroupés sous « autres ». Le décompte peut être partiel si le journal est tronqué.

Le tableau de bord cible la branche ou la PR. Pour vérifier le résultat, comparer chaque exécution à sa propre analyse, pas à une autre soumission sur la même branche. Le lien de suivi de tâche et le chemin du journal restent locaux.

En local, un échec avant confirmation de la soumission renvoie un code non nul. Après soumission, le résultat distant reste informatif. Dans GitHub Actions, consulter le résumé du job : une analyse exclue ou impossible y est signalée sans bloquer le job. Les tests hors réseau du lanceur et du catalogue restent bloquants en cas de régression.

## Périmètre et limites du workflow

Le workflow prépare le scanner officiel vérifié par SHA-256 pour les pushes sur `develop` et `master` et les PR de confiance. Les PR externes et Dependabot sont signalées sans analyse ni token ; les réglages GitHub doivent aussi interdire la transmission de secrets aux forks, car le workflow d'une contribution peut être modifié. Les fichiers applicatifs suivis ne sont pas inspectés pour rechercher d'éventuels secrets. Le Git filtré expose les noms de fichiers exclus, messages et identités des commits, ainsi que les versions historiques des fichiers autorisés ; vérifier la compatibilité du Git filtré avec le scanner utilisé. Contrôler séparément le résultat distant, les limites du plan, les avertissements, les permissions et les protections de branche. L’absence de dépendances et de schémas générés peut réduire la précision TypeScript.
