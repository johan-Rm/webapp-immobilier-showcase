# Utiliser le dev-book

### Boucles de travail

Les demandes et les cartes suivent la **boucle de travail applicable** et les règles du projet.

- Appliquer le **skill correspondant à l’étape demandée**.
- Distinguer les demandes de **développement** et de **consolidation**.

### Préservation des traces

Le dev-book conserve l’**historique des décisions**, les **preuves** et les **verdicts humains** dans les demandes, les cartes et les runbooks ; ses conventions définissent uniquement les responsabilités et conventions durables.

- Conserver les tâches et leurs preuves **sans renommage rétroactif**.
- Identifier les **révisions et versions examinées** dans les traces pour rattacher chaque verdict au contenu concerné.
- Consigner les décisions dans un **verdict structuré** indiquant sa portée et une référence Git complète ou une empreinte du fichier de preuve ; un verdict absent reste explicitement en attente.
- Préserver les décisions successives et leur contexte sans les présenter comme simultanément applicables.
- Lorsque seules les cibles de liens d’une carte historique changent, conserver son verdict existant sans le reformuler ; vérifier séparément les nouveaux liens.
- Utiliser **Git pour conserver les versions des fichiers**, sans recopier leur contenu à chaque révision dans le dev-book.

### Usage des modèles

Les modèles sont conservés dans le dossier `skills/references/` de la configuration Codex : `template_demand.md` pour les demandes et `template_task.md` pour les cartes. Un **modèle** sert à préparer une demande ou une carte ; il ne constitue **ni une demande réelle ni un verdict**.

- Remplacer les **champs à renseigner** par des valeurs vérifiées.
- Prévoir la **déclaration structurée de contribution** pour une demande de consolidation.

### Identification des missions

Chaque mission porte les informations nécessaires pour identifier son **contexte réel**, son **affectation** et son **périmètre**.

- Indiquer la **session réelle**, le **worktree** et la **branche**.
- Préciser le **périmètre autorisé** et les **dépendances**.
- Pour une nouvelle carte, rattacher la **demande**, la **couche technique**, la branche descriptive et le worktree de cette demande. Les cartes historiques conservent leur contexte.

### Couches techniques des cartes

Choisir la couche selon la responsabilité de la carte. Les chemins aident à
identifier le périmètre : retenir le chemin correspondant le plus précis.
Les entrées spécifiques au Dashboard priment ainsi sur le dossier général des tests Web. Le préfixe de la couche sert à nommer la carte.
Si aucune couche ne convient, utiliser `devops`. La couche ne désigne ni une
branche ni un worktree.

| Couche | ID | Préfixe de carte | Responsabilité | Chemins |
| --- | --- | --- | --- | --- |
| `web` | 1 | `WEB` | Interface publique, contenus et parcours | `webapp/sites/`, `webapp/base/real-estate/`, `webapp/content/`, `webapp/public/`, `webapp/fixtures/`, `webapp/tests/` |
| `bff` | 2 | `BFF` | Routes et traitements Nitro | `webapp/server/` |
| `domaine` | 3 | `DOM` | Logique métier et contrats partageables | `webapp/services/`, `webapp/shared/`, `webapp/schemas/` |
| `devops` | 4 | `OPS` | Cadre IA, infrastructure, configuration et scripts | `codebase-integrity/`, `infra/`, `docs/`, `dev-book/`, `webapp/scripts/` |
| `dashboard` | 5 | `DASH` | Frontend et tests dédiés du dashboard | `webapp/dashboard/`, `webapp/tests/e2e/saas-access.spec.ts`, `webapp/tests/e2e/saas-editor.spec.ts`, `webapp/tests/layers/dashboard.vitest.ts` |

### Procédures opérationnelles exceptionnelles

Une **procédure opérationnelle exceptionnelle**, ou **runbook**, décrit une opération ponctuelle de maintenance, migration manuelle ou récupération, à exécuter de façon **contrôlée, traçable et reproductible**.

- Nommer chaque procédure selon le format **AAAA-MM-JJ-action-cible.md** : date, verbe d’action explicite et système ou donnée concernée.
- Associer la procédure aux **commits qui rendent l’opération nécessaire** ; ces changements référencent à leur tour la procédure.
- Conserver les procédures dans le dev-book **sans les substituer aux cartes de travail**.
