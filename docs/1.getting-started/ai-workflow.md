# Workflow IA dans VSCode

- Rôle : décrire comment Codex travaillent dans VSCode sur ce projet : quelle gouvernance ils lisent, dans quel ordre, et comment ils livrent.
- Related : [../index.md](../index.md), [../2.architecture/index.md](../2.architecture/index.md)

## Assistants en place

Les consignes propres au projet résident dans [AGENTS.md](../../AGENTS.md).
Les instructions globales sont fournies par la session. Les procédures de travail
sont définies dans les skills disponibles ; `.codex/` contient la configuration locale.

Les extensions VSCode attendues côté éditeur sont déclarées dans `.vscode/extensions.json`
(Volar, ESLint, Prettier) : elles garantissent que le formatage et le lint vus par l'humain
et par l'IA sont identiques.

## Inventaire documentaire et rappel

La liste des références figure dans `.codex/config.toml`, section `document_references`. Les chemins du projet sont relatifs à sa racine ; `~/` désigne le répertoire personnel et doit être développé par le lecteur. Maintenir cette liste lors des ajouts, déplacements et suppressions de sources. Les fichiers globaux peuvent manquer selon la machine.

Les définitions des agents demandent de lire cet inventaire. Le hook `UserPromptSubmit` rappelle de rechercher les documents pertinents pour chaque message. Son activation dépend de l’environnement et de son approbation ; ni le rappel ni la liste ne prouvent une lecture ou une application effective. La liste n’affirme pas que Codex charge automatiquement les fichiers.

## Routage par nature de demande

L'assistant qualifie d'abord la demande, puis lit la source qui en est propriétaire :

| Nature de la demande                             | Source à lire                                     |
| ------------------------------------------------ | ------------------------------------------------- |
| Architecture ou structure                        | `docs/2.architecture/`                            |
| Convention transverse par thème                  | `docs/`                                           |
| Règle opérationnelle d'un dossier                | document du dossier dans les conventions techniques |
| Feature ou correction formalisée                 | `dev-book/tasks/`                                 |
| Opération exceptionnelle / maintenance contrôlée | `dev-book/runbooks/`                              |
| Intention locale d'un bloc complexe              | commentaire dans le code                          |

## Ordre de lecture

L'assistant part du contexte le plus proche du changement et ne remonte vers une règle
globale que si nécessaire. Il ne charge jamais toute la documentation par défaut.

1. Le fichier de gouvernance `AGENTS.md` et le skill applicable.
2. Les seuls fichiers `docs/2.architecture/` liés au périmètre modifié.
3. La section `docs/` thématique si une convention transverse est concernée.
4. Le document de conventions du dossier modifié.
5. La tâche `dev-book/tasks/` correspondante si le changement est formalisé.

Les sources `docs/` utilisent un `index.md` comme point d’entrée de section. Les conventions des dossiers sont regroupées dans la section des conventions techniques.

## Conventions de dossier

Chaque document de conventions conserve les responsabilités et règles du dossier concerné. Le registre indique les contrôles existants et leurs limites ; une convention ne dispose pas nécessairement d’un contrôle automatique.

## Workflow de delivery

1. Qualifier la demande et identifier le profil dominant attendu (ex. `nuxt`, `review`,
   `github`).
2. Lire les sources minimales utiles (voir l'ordre de lecture ci-dessus).
3. Faire un diff minimal et relisible, sans refactor hors scope.
4. Mettre à jour la documentation impactée dans le même scope que le changement.
5. Relire le diff avant de conclure.
6. Ne lancer les validations qualité (`lint`, `format`, `type-check`, tests) que sur demande
   explicite, en préparation de contribution ou avant intégration — pas après chaque
   modification.

### Journal de demande

À l’analyse, ouvrir ou reprendre le worktree dédié selon le [guide des worktrees](demandes-et-taches.md#espaces-documentaires-de-demande). Les cartes conservent leur couche technique et leurs dépendances ; leurs commits et verdicts sont tracés dans le journal de la demande. Les nouvelles demandes ne passent pas par une reconstitution.

## Règle de non-duplication

Chaque information a un propriétaire principal. Les autres documents renvoient vers cette
source au lieu de recopier le contenu.

- Les guides renvoient vers le document de conventions concerné, sans recopier la règle.
- Une tâche `dev-book/tasks/` peut lister la documentation à mettre à jour, mais ne devient
  pas la documentation durable.
- Un runbook ne remplace pas une tâche : il documente une opération exceptionnelle à
  exécuter de façon contrôlée.

## Skills

La liste des skills disponibles est fournie par la session. Les invoquer selon
les [règles du projet](../../AGENTS.md#6-processus-de-développement), sans recopier leurs procédures dans cette documentation.

## Points de vigilance

- Respecter les frontières de responsabilité définies par `docs/2.architecture/`.
- Ne pas dupliquer une information déjà portée par une source plus durable.
- Vérifier que la cascade de gouvernance reste cohérente : le fichier local précise le
  global, il ne le contredit pas.
