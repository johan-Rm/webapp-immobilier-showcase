# DEM-049 — Réserver aux consolidations les changements des contrôles et des instructions des agents

- Type : consolidation
- Branche : `demands/DEM-049-protection-integrite`
- Session de création : `01a287ca-d58d-75e3-8ec7-e963d170bbbd`
- Agent de consolidation : `01a287d5-380c-7533-a901-e89175e70af4`
- Source : entretien direct, option B confirmée par l’humain le 18 décembre 2026.
- État : cadrage, reformulation et amorçage confirmés ; diff approuvé par l’humain le 18 décembre 2026 (OPS-164, `0deccb0576aae40588ad03ff9c7430eff5eb1ae0`). CI GitHub en attente.

## Constat

Les [instructions du projet](../../AGENTS.md) réservent aux consolidations les modifications des contrôles Codebase Integrity et des instructions des agents. Le [workflow AIDE](../../.github/workflows/ai-development-engineering.yml) vérifie les messages de commits avec la règle de la branche cible, mais ne rapproche pas les chemins modifiés du type de demande. La [demande DEM-047](../../dev-book/demand/DEM-047-consolidation-taches-runtime-vscode.md) illustre la déclaration du type et de la branche.

## Résultat attendu

Proposer un contrôle bloquant, exécuté localement par `make internal-tests-integrity-protection` sans `TARGET` et dans GitHub Actions pour les PR vers `develop`. En CI, utiliser le vérificateur de la branche cible, non celui proposé par la PR.

Examiner le diff complet de la contribution par rapport à la branche cible. Protéger toute l’arborescence `codebase-integrity/`, le seul fichier `AGENTS.md` à la racine et toute l’arborescence `.github/agents/`, y compris les futurs agents. Prendre en compte créations, modifications, suppressions et renommages, en examinant les chemins de départ et d’arrivée.

## Critères observables

- Sans changement protégé, ce contrôle réussit sans exiger de déclaration de consolidation.
- Si un chemin protégé est touché, seule une demande AIDE valide, liée sans ambiguïté à la branche source et portant `Type : consolidation`, permet de réussir ce contrôle.
- Une demande de développement, absente, ambiguë ou invalide entraîne alors un échec avec les chemins concernés et le motif. Par exemple, déplacer un vérificateur hors du dossier protégé ou ajouter un profil d’agent doit être détecté.
- À contribution identique, la règle de décision est la même en local et en CI.

## Limites et décision sur le dev-book

La promotion de `develop` vers `master` est exclue. Aucune approbation GitHub supplémentaire n’est exigée. Le contrôle prévient les erreurs de périmètre, pas les contournements volontaires : la déclaration est modifiable dans la contribution.

Reformulation validée par l’humain pour la [convention du dev-book](../../docs/10.conventions-techniques/dev-book/README.md#absence-de-contrôle) :

> Les fichiers du dev-book ne font l'objet d'aucun contrôle de conformité documentaire. Leurs métadonnées peuvent toutefois être utilisées pour déterminer les autorisations associées à une demande.

## Analyse du 18 décembre 2026 — décisions confirmées

Session intervenante : `01a28886-1559-7cd2-9f6a-8dc7a674d5c2`. Référence locale : `develop` à `fbd59b63`.

### Couverture et écarts

L’inventaire des chemins suivis du dépôt principal couvre 78 fichiers : 75 sous `codebase-integrity/` (57 dans les domaines, 12 dans le commun, 6 à la racine), `AGENTS.md` et les profils `development.agent.md` et `consolidation.agent.md` sous `.github/agents/`. La règle porte sur les chemins, pas sur le contenu de ces 78 fichiers. Les copies de worktrees ne sont pas comptées.

- `AGENTS.md` réserve déjà ces changements aux consolidations. Les scripts `check_docs.py` et `check_agent_references.py` contrôlent respectivement la structure des instructions et les références des deux profils, pas le droit de les modifier.
- Le job `commits` du workflow AIDE extrait déjà la politique de la base. Il vérifie les messages, pas le périmètre de la PR. Aucun contrôle équivalent identifié dans les workflows. Le suivi local `infra/scripts/demand_status.py` consulte plusieurs worktrees : il ne représente pas l’état commité de la PR.
- DEM-047 fournit un exemple de métadonnées compatibles. Les demandes historiques n’ont pas été auditées individuellement. Ni les protections distantes de branche ni les résultats CI ne sont vérifiés.

### Correction proposée — couche devops uniquement

Ajouter un vérificateur et ses tests dans le domaine `construction-livraison`, exposer la commande dans `infra/make/Makefile.dev`, documenter la règle et son emploi dans les conventions concernées, le guide CI et `TEST.md`. Ajouter au workflow AIDE un contrôle bloquant des PR vers `develop` uniquement. Pas de changement produit, de filtre par site ni de contrôle supplémentaire sur les promotions.

Comparer le point de divergence avec la cible à la tête commitée, en utilisant les SHA de l’événement en CI et les références Git correspondantes en local. Lire les noms séparés par NUL, sans détection de renommage : une suppression et une création exposent les deux côtés. Une comparaison Git impossible est une erreur, pas un diff vide. Comparer les chemins exacts ou les préfixes de répertoire, sans inclure les noms voisins.

Sans chemin protégé, réussir sans consulter le dev-book. Sinon, identifier dans l’arbre Git source une seule demande de même identifiant que la branche, vérifier sa branche exacte et un type unique de consolidation. Refuser toute incohérence, absence, ambiguïté ou autre type avec motif et chemins. Ne pas exécuter le code de la contribution pour rendre ce verdict en CI.

Cas à couvrir : changement produit seul sans demande, consolidation valide, ajout d’un futur agent, modification du fichier racine, suppression d’un contrôle, déplacements entrants et sortants, diff mixte sur plusieurs commits, noms voisins, métadonnées absentes, doubles ou contradictoires, demande de développement et historique insuffisant.

### Décision confirmée — dev-book

Aucune exception ni déplacement du test. Le contrôle interne utilise l’identité, la branche et le type de la demande pour déterminer l’autorisation quand le diff touche un chemin protégé. Il ne vérifie pas la conformité documentaire des demandes, cartes ou sessions.

### Décision confirmée — amorçage (option A)

La base ne contient pas encore le vérificateur. Décision humaine : dispenser uniquement la PR d’introduction DEM-049 de ce nouveau verdict si le script est absent de la base, avec trace explicite et sans recours au script de la PR. Les autres contrôles restent actifs ; toute autre absence doit bloquer. Coût : cas transitoire à encadrer. Alternative écartée sans dérogation dans le workflow : livrer le vérificateur puis activer le contrôle dans une seconde PR après intégration, au prix de deux livraisons et d’un intervalle non couvert.

## Matrice des tâches

| Carte | Couche | Résultat | Prérequis |
|---|---|---|---|
| [OPS-164](../tasks/OPS-164-protection-integrite.md) | devops | Appliquer la même règle en local et en PR, avec tests et documentation | Aucun |
