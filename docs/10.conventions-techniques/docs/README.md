# Documentation

## Rôle et responsabilités

- Décrire l’**architecture**, le fonctionnement des fonctionnalités, leurs responsabilités, flux, contrats et règles métier.
- Conserver les **guides durables** de démarrage, d’exploitation et de vérification.
- Définir les **conventions de rédaction** et leur périmètre.
- Expliquer les sujets avec **pédagogie et concision**.

## Conventions techniques

### Source unique

Chaque information possède une **source de référence unique**.

- Les règles locales et partagées sont définies dans les documents du **dossier des conventions techniques**.
- La **documentation du projet** les explique sans les recopier.

### Contenu des conventions

Chaque document de convention formalise le **rôle et les responsabilités** du dossier concerné et ses **conventions techniques**.

- Le README racine est un fichier normal. Les README des autres dossiers sont des liens symboliques vers les documents de conventions.
- Chaque document de convention porte le nom README dans un sous-dossier dédié ; des sous-dossiers supplémentaires distinguent les éventuelles collisions.
- Un **titre H1 unique** nomme le dossier ou son rôle.
- Exactement **deux rubriques H2** se succèdent : « Rôle et responsabilités », puis « Conventions techniques ».
- La première rubrique contient une **liste de responsabilités**.
- Chaque convention possède un **titre H3** suivi d’une **description en prose**, avant ses éventuelles listes, exemples ou sous-rubriques.
- Aucune citation introductive n’est exigée.

### Lisibilité

Les documents de conventions présentent les règles avec **pédagogie et concision**, dans une mise en forme qui facilite leur lecture.

- Mettre les **termes essentiels en gras**, avec parcimonie.
- Utiliser des **listes** pour les énumérations et les règles distinctes lorsqu’elles facilitent la lecture.
- Conserver des **paragraphes courts** pour les descriptions et explications liées.

### Absence de références et de chemins

Les documents de conventions décrivent les responsabilités et règles **sans dépendre de l’emplacement d’un autre fichier**.

- Aucun **lien**, **adresse web** ou **renvoi documentaire** n’est autorisé.
- Aucun **chemin relatif ou propre à une machine** n’est autorisé.
- Ces interdictions s’appliquent aussi aux **exemples et blocs de code**.
- La **documentation du projet** porte la navigation, les procédures et les commandes nécessitant des chemins.

### Informations durables

Le README de la documentation décrit le **rôle du dossier** et les **conventions applicables**. Il ne contient aucun journal de travail : ni historique des changements, ni suivi de versions, de sessions ou de demandes, ni résultats ponctuels. Cette règle s’applique à tous les documents de conventions.

- Aucun **état temporaire** : résultat ou décompte de tests, inventaire chiffré de fichiers, empreinte Git, date de copie, session, avancement de demande ou verdict de livraison.
- **Git** conserve l’historique ; les **cartes et rapports** conservent les décisions et preuves.
- Les **paramètres techniques définis par une convention** ne sont pas des résultats observés.
- Une formulation décrivant un état provisoire doit devenir une **règle durable** ou être déplacée dans une trace.

### Vérification et relecture

Le **contrôle déterministe** vérifie la forme des documents de conventions ; la **relecture humaine** vérifie leur sens.

- **Périmètre** : les documents Markdown de conventions suivis ou non ignorés, hors sommaire, et les liens README autorisés.
- **Exclusions** : dev-book, dépendances ignorées et copies de worktrees.
- **Refus** : liens symboliques non autorisés, cibles invalides et écarts aux règles, sans exemption des écarts existants.
- **Détection** : structure et formes reconnaissables de liens, chemins et informations temporaires, y compris dans les exemples.
- **Relecture humaine** : pertinence du texte, inventaires exprimés en langage naturel et formes non reconnues par le script.
- **Limites** : aucune correction automatique ; un succès technique ne prouve pas l’absence de tout contenu volatil.

### Instructions des agents

Le fichier d’instructions du projet garde une **structure vérifiable** ; la pertinence de son contenu relève de la relecture humaine.

- Vérifier l’unicité du fichier, la présence et l’ordre des **neuf rubriques** et la limite de **50 lignes**.

### Rappel documentaire des agents

La configuration du rappel documentaire et ses références sont vérifiées avant contribution.

- Bloquer les erreurs de syntaxe, les références locales absentes ou illisibles, une structure de rappel invalide ou l’absence de consigne de lecture dans les agents concernés.
- Signaler les références globales absentes sans bloquer.
- Vérifier séparément le déclenchement du rappel et la lecture ou l’application des documents : la vérification de structure ne les prouve pas.

### Registre des conventions

Le **registre** classe les conventions et décrit leurs contrôles sans répéter la règle.

- Attribuer à chaque convention recensée **un seul domaine** et une source précise dans le chapitre « Conventions techniques » qui porte la règle.
- Indiquer les points de contrôle, leur état (`implémenté` ou `à implémenter`), leur mode et leurs limites. Identifier les détections qui nécessitent une relecture humaine.
- Consigner les résultats des contrôles exécutés dans les cartes. Une réussite automatisée ne vaut pas validation humaine ; l’absence d’entrée ne prouve pas la conformité d’un domaine ni l’exhaustivité du registre.
- Faire évoluer les règles, leur classement et leurs contrôles par consolidation.

### Autres documents

La **documentation du projet** explique les standards et leur mise en œuvre. Rédiger au présent et à la voix active, mettre à jour les explications avec le code et illustrer les flux lorsque cela aide le lecteur.

- Réserver les fichiers de la racine documentaire à l’index.
- Ranger chaque document dans une thématique, relier les thématiques depuis le sommaire principal et répertorier les pages dans le sommaire de leur thématique.

- Le contrôle documentaire bloque les fichiers inattendus à la racine documentaire, les pages absentes des sommaires et les liens locaux invalides. Les métadonnées, les ressources, les README et les sommaires sont dispensés d’une entrée comme page de sujet. La relecture humaine apprécie la durabilité du contenu.
- Toute évolution des **règles ou du périmètre de contrôle** passe par une consolidation explicite.
