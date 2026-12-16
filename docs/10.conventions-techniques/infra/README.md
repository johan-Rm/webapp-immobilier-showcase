# Infrastructure

## Rôle et responsabilités

- Définir les **environnements d’exécution locaux** et leurs configurations.
- Assurer le **routage HTTP local** vers les applications et leurs builds serveur.
- Fournir les **commandes et vérifications d’infrastructure** nécessaires au développement.

## Conventions techniques

### Hôtes locaux

Le routage Nginx accepte uniquement les **hôtes déclarés pour la pile sélectionnée** ; les domaines distants sont hors du périmètre des configurations locales.

- Refuser une **couche inconnue** avant le démarrage.
- Attribuer aux demandes des **hôtes et ports stables et distincts**, et isoler leurs projets de services.
- Répondre **HTTP 421 sans redirection** aux hôtes non autorisés.
- Préserver les accès des **sondes internes Nuxt** et du **développement direct**, indépendamment du passage par Nginx.

### Rendu des configurations

Les gabarits Nginx sont rendus au démarrage avec une **substitution limitée aux variables autorisées**.

- Préserver les **variables propres à Nginx**, notamment celles du proxy et des WebSocket.
- Calculer les **URL des applications serveur** depuis la couche et le port public sélectionnés, sans dépendre d’anciennes valeurs d’hôte dans l’environnement local.
- Appliquer la **même configuration** aux commandes Make et aux appels directs à Compose.
- Ne pas réécrire les **fichiers d’environnement locaux**.

### Dashboard

Le Dashboard possède une **composition dédiée** ; son activation dans une pile serveur publique est explicite.

- Conserver ses **données privées séparées** des sites publics et sa projection publiée distincte de ses sessions.
- Normaliser la sortie de son build uniquement dans le **stage Docker concerné**, sans modifier les sources de son application.
- Pour le développement avec rechargement automatique, utiliser un **gabarit Nginx dédié** et ne substituer que la variable de son hôte.
- Ne pas appliquer de **cache immutable aux ressources Nuxt** de cet environnement de développement.
- Ne pas assimiler une interface accessible à une **connexion SaaS ou une synchronisation d’articles fonctionnelle**.

### Vérification des piles locales

Les vérifications distinguent la **configuration produite**, la **syntaxe Nginx** et les **réponses HTTP réellement observées**.

- Vérifier les configurations sans lire les **fichiers d’environnement privés**.
- Exécuter les tests HTTP dans des **conteneurs et réseaux temporaires**, sans volume utilisateur ni accès à l’API externe.
- Utiliser les **images locales fournies explicitement** sans les reconstruire implicitement.
- Nettoyer uniquement les ressources créées par le test et ne pas présenter un contrôle de syntaxe comme une preuve du comportement des piles actives.

### Mode test des couches

Les commandes de cycle de vie des couches distinguent les modes **développement** et **test**. Le mode test utilise des données simulées, sans lire les secrets du développement ni contacter l’API réelle.

- Isoler le conteneur par **dépôt, couche et cible**, avec un port distinct du développement.
- Partager une configuration Compose et une image entre l’application de test et les contrôles, avec des services et des montages adaptés à chaque usage. Réutiliser l’image disponible et réserver sa reconstruction à une action explicite.
- Conserver les journaux des contrôles et supprimer automatiquement le conteneur de test à son arrêt.
- Préserver un serveur de test déjà actif lors d’une relance ; refuser sa reconstruction tant qu’il reste actif.
- Vérifier l’appartenance et le caractère jetable d’un ancien conteneur avant de libérer son nom ; ne jamais forcer sa suppression.
- Ne jamais arrêter ni supprimer les conteneurs des autres modes ou projets.
- Pour les demandes, conserver des **ports de test distincts** des ports de développement et des autres demandes.

### Worktrees et environnements de demande

Une demande utilise un **worktree et une branche dédiés**. Son environnement est isolé de ceux des autres demandes et préserve le travail préexistant.

- Ouvrir le worktree sur affectation et depuis une base explicite, sans récupération Git distante, démarrage de service ni copie de secrets. Si la branche est déjà extraite, reprendre son worktree après vérification de sa disponibilité ; un arbre Git propre ne suffit pas à la confirmer.
- Avant toute écriture, refuser une destination étrangère, symbolique ou non enregistrée. Les destinations de données restent dans le worktree et ne peuvent pas être des liens symboliques.
- Isoler les noms Compose, caches, contenus, médias et données par environnement. Une relance ne doit pas écraser les fichiers locaux.
- Git n’isole pas une API Symfony externe : toute écriture sur cette API exige une affectation explicite et un projet de test dédié.
- Tester l’outillage Git dans des dépôts temporaires, sans réinitialiser le dépôt de travail de l’utilisateur.

### Exécution des contrôles du projet

Un contrôle annonce son **périmètre**, ses **prérequis** et ses **limites**. Son bilan correspond à son exécution réelle.

- Exposer les commandes publiques par Make, en anglais. Les préfixes `third-party-tests-` désignent les outils tiers, `conventions-tests-` l’application des règles documentées, `internal-tests-` les scénarios écrits pour le projet dont les tests des vérificateurs, et `runtime-tests-` les contrôles avec une application démarrée. Séparer la préparation de l’exécution. Une commande de conventions ne lance pas les tests des vérificateurs.
- Choisir explicitement la famille et la cible lorsqu’un contrôle les distingue. Séparer les moteurs et environnements Bun, Vitest Node et Nuxt. La consultation de la sélection ne lance aucun test et ne divulgue pas l’environnement privé.
- Couvrir les cibles pertinentes en CI par familles visibles, dans des environnements isolés. Conserver les rapports même en cas d’échec et indiquer les contrôles réservés à l’exécution locale. Une mesure informative ne masque pas un échec technique.
- Annoncer catégorie, type, objet, commande, outils et niveau ; expliquer ce qui est vérifié et rattacher progression et bilan à la commande et à sa cible. N’afficher les sorties détaillées en direct que sur demande, avec leur contexte ; conserver les journaux sur l’hôte sans couleur et restituer le code de sortie réel.
- En mode verbeux, **annoncer chaque groupe** une seule fois en français courant. Restituer ses détails sur des lignes distinctes, en gris si la couleur est active, et ses **totaux de tests réels**, en olive. N'afficher un total que si le producteur le fournit ; un script documentaire n’est pas un cas de test unitaire.
- Terminer la restitution verbeuse par les **avertissements informatifs explicitement comptés**, en orange si la couleur est active. Distinguer erreurs bloquantes, avertissements et exemptions. Ne pas compter les exemptions ni déduire un compteur à partir des détails.
- Garder le résultat lisible sans couleur et écrire les journaux sans séquences ANSI. Conserver les rapports, les codes de sortie et le mode concis. Ne pas reformater les sorties natives des outils tiers, des contrôles runtime ni de la CI directe.
- Distinguer les réussites des échecs, des interruptions et des prérequis manquants. Une suite absente, vide, interrompue ou échouée n’est jamais réussie. Ne pas modifier un contrôle pour contourner un échec. Ne pas déduire un décompte d’avertissements des journaux de scénarios : signaler les décomptes non consolidés.
- Déléguer à Make le cycle des fixtures runtime : réutiliser un serveur prêt de la demande et de la cible, sinon reconstruire l’image et démarrer un serveur jetable sur le port réservé. Arrêter uniquement le serveur créé pour ce contrôle. Une origine `WEBAPP_BASE_URL` explicite reste gérée par l’appelant. Ne démarrer ni pile utilisateur ni API distante. Hors demande, utiliser `WEBAPP_TEST_PORT`.
- Exposer `TARGET` avec l’identifiant complet de la cible ; réserver `GD_TARGET` au moteur et `CHECKS_` aux paramètres internes. Nommer les prévisualisations `gd-dem-NNN-<cible>` avec les suffixes Compose natifs et les fixtures `gd-dem-NNN-<cible>-runtime-server`. Vérifier le chemin du worktree avant réutilisation ou arrêt.
- Utiliser des environnements jetables sans injection implicite de secrets. Après une modification des sources, reconstruire explicitement les images utilisées par les contrôles.
