# DEM-033 — Assainir la documentation du projet

- Type : consolidation
- Date : 2026-12-04
- Session de création : `1b8f98a5-ab61-4044-91db-cbf814f56502` (Agent Host)
- État : vérifiée et validée par l’humain ; livraison en attente

## Constat

Après l’intégration de DEM-032 sur `develop` (`90dfb88b`), la documentation contient encore du texte provisoire, par exemple la mention d’un bilan « en brouillon » dans le `docs/controles/executer-controles.md`. Les règles de durabilité et de source unique figurent déjà dans le [README documentaire](../../docs/README.md). Un contrôle de structure ou de liens ne suffit pas à vérifier le sens des textes. La recette de livraison demande actuellement deux terminaux.

## Décisions et critères observables

- **Profils d’agents.** Restaurer les versions sauvegardées des deux profils [consolidation](../../.github/agents/consolidation.agent.md) et [development](../../.github/agents/development.agent.md), depuis le stash nommé `sauvegarde-agents-avant-develop-DEM-032` (objet `2494cb166904ed8fd7e45d2bd422f7de5d793ce8`). Préserver cette sauvegarde et vérifier que la restauration se limite aux deux profils.
- **Couches.** Transférer dans le [guide dev-book existant](../../docs/1.getting-started/dev-book.md) les cinq couches du `infra/config/layer-routing.json`, leurs responsabilités, chemins, identifiants, préfixes de cartes et le repli par défaut. Retirer le JSON et son `codebase-integrity/domaines/construction-livraison/tests/test_layer_routing.py`, qui contrôle des correspondances déclaratives. Ne pas créer de contrôle de remplacement. Adapter les références actives, notamment les [instructions du projet](../../AGENTS.md).
- **Pages de contrôles.** Supprimer le `docs/controles/` sans reprendre son contenu. Retirer sa mention dans [TEST.md](../../TEST.md) et retirer ou corriger les autres liens actifs, dont ceux des sommaires.
- **Recette de livraison.** Garder dans [TEST.md](../../TEST.md) une courte consigne en tête et un seul bloc exécutable par copier-coller depuis le worktree de la demande. Réutiliser les commandes existantes, sans nouvelle cible Make. Ce cadrage initial a été remplacé lors de la relecture : deux terminaux, SHA puis reconstruction et démarrage dans le premier, suite groupée et commentée dans le second, sans commandes facultatives.
- **Relecture exhaustive.** Examiner tous les fichiers de [docs/](../../docs/), y compris hors sommaire, et leurs contenus textuels (exemples, commentaires et ressources compris). Ne laisser ni journal de travail, ni bilan ponctuel, résultat de test daté, état d’avancement ou note provisoire. Reformuler les informations utiles en documentation durable ; les traces à conserver relèvent du dev-book ou de l’historique Git. Vérifier séparément la structure et les liens ; consigner le périmètre relu et toute limite de lecture.

## Questions pour l’analyse

- Vérifier les consommateurs du JSON et du test au-delà des références suivies déjà repérées ; distinguer liens actifs et traces historiques.
- Déterminer comment orchestrer la disponibilité et l’arrêt des fixtures avec les commandes existantes, en conservant le verdict de la suite.
- Comparer `documenter-projet` et `documentation-writer` et identifier leur apport concret ou leurs doublons avant de décider d’un lien. Aucun lien obligatoire n’est acté.
- Prendre en compte les fichiers de `~/.codex/skills/references/`. Ce chemin n’était pas accessible pendant le cadrage : retrouver les références applicables ou signaler précisément celles qui manquent.

Le cadrage et le découpage ne modifient ni les conventions en vigueur ni les contrôles. La réalisation et ses contrôles sont tracés dans les cartes ci-dessous.

## Analyse statique — 4 décembre 2026

Base locale vérifiée : `develop` et la référence locale `origin/develop` à `90dfb88b285daa136ff880027cb4c09f9720139d` ; aucun fetch. Index et arbre suivis propres avant analyse. Aucun worktree DEM-033 avant matérialisation. Branche retenue : `demands/DEM-033-durabilite-documentaire` ; emplacement voisin déterminé par `make demand-open`.

- **Couverture documentaire :** 85 entrées suivies, dont 77 Markdown et 8 YAML ; le lien symbolique `docs/README.md` est compris dans le total et doit être compté une seule fois avec sa cible pendant la lecture. Aucun fichier non suivi non ignoré sous `docs/`. Le repérage lexical n’est pas une relecture exhaustive : vérifier chaque fichier textuel, y compris YAML, exemples et commentaires, lors de la carte documentaire. Les copies de worktrees et les traces du dev-book ne sont pas des occurrences du périmètre.
- **Écarts confirmés :** le [guide d’installation](../../docs/1.getting-started/setup-local.md) relate une migration datée et une sauvegarde locale ; le blueprint de design supprimé (`docs/4.design-system/references/design-system-definitions-blueprint.md`) contient « À compléter » ; le [guide SonarQube](../../docs/3.application/sonarqube-cloud.md) mêle limites durables et constats ponctuels d’inspection. Le guide de contrôles contient du provisoire et sera supprimé selon la décision. Une date dans un exemple de données ou une règle de traitement des journaux ne constitue pas à elle seule une trace de travail.
- **Contrôles existants :** `make conventions-tests-docs` associe notamment structure/liens et contrôle des noms runtime. Recommandation : conserver les contrôles déterministes existants, adapter la référence runtime si nécessaire, et vérifier la durabilité par relecture exhaustive avec inventaire des écarts. Un filtre lexical bloquant confondrait, par exemple, une date de sitemap valide et le récit d’une migration, tout en ratant des états provisoires formulés sans mots-clés.
- **Couches :** hors traces dev-book, les usages textuels du chemin JSON sont l’instruction projet et le test qui lit le JSON. Les préfixes, identifiants, rôles, chemins et repli peuvent être repris intégralement dans le guide ; conserver les exceptions de chemin du dashboard sous les tests Web. Cette recherche locale ne prouve pas l’absence de consommateurs externes.
- **Retrait des pages :** liens actifs dans `TEST.md`, le sommaire de `docs/`, le guide worktrees et la page CI. Le [contrôle des noms runtime](../../codebase-integrity/domaines/fiabilite-verifications/scripts/check_runtime_names.py) exige aussi que le guide supprimé existe ; substituer `TEST.md`, qui contient déjà les trois commandes runtime attendues, plutôt que neutraliser ce contrôle. Vérifier également son test existant et le contrôle documentaire après retrait.
- **Recette :** `test-up` prépare puis lance le conteneur de fixtures au premier plan ; `checks-fixture-stop` cible le conteneur nommé par le worktree et la cible. Proposition : lancer la préparation/fixture en arrière-plan, surveiller le démarrage et attendre une réponse avec délai borné, préserver le verdict des commandes et nettoyer à la sortie sans arrêter de service préexistant. Prévoir des scénarios réussite, port occupé, échec de démarrage, échec de contrôle et interruption ; pas de test lourd lancé pendant cette analyse.
- **Skills :** `documentation-writer` apporte une distinction utile entre guide, référence, tutoriel et explication. Son invocation systématique ajouterait toutefois une validation du plan de rédaction à chaque intervention, y compris une correction locale. Recommandation : conserver les skills indépendants dans DEM-033 et utiliser Diátaxis au besoin, sans modifier les skills communs. Les références communes demandées sont absentes du chemin indiqué dans l’environnement ; leur contenu n’a pas été vérifié.

**Décision humaine — 4 décembre 2026 :** laisser `documenter-projet` et `documentation-writer` indépendants. Aucun renvoi ni changement de skills dans DEM-033.

## Cartes et dépendances

| Carte | Couche | Dépendances |
| --- | --- | --- |
| [OPS-126 — Restaurer les deux profils d’agents](../tasks/OPS-126-restaurer-profils-agents.md) | DevOps | Aucune |
| [OPS-127 — Documenter les couches et retirer le routage déclaratif](../tasks/OPS-127-documenter-couches.md) | DevOps | Aucune |
| [OPS-128 — Simplifier la recette et retirer les guides des contrôles](../tasks/OPS-128-simplifier-recette-et-retirer-guides.md) | DevOps | Aucune |
| [OPS-129 — Retirer les traces et les textes temporaires de la documentation](../tasks/OPS-129-assainir-corpus-documentaire.md) | DevOps | OPS-127 et OPS-128 ; aucun SHA de réalisation à ce stade |

## Vérification et livraison

Validation groupée explicite du 4 décembre 2026 : « ok tout est validé ». Le verdict couvre les quatre commits de réalisation présentés, pas la suite CI/CD de livraison.

```verdict-json
{
  "decision": "validé",
  "portee": "DEM-033 : OPS-126 à OPS-129 ; suite CI/CD finale en attente",
  "contenu": {
    "type": "git",
    "valeur": "c33f3080381173ff0d9c5b18fbba507cc4de6d99"
  }
}
```

- OPS-126 : `5adac7ddf135455097352c1741f9edb66526d288`.
- OPS-127 : `34d186aa17007236f386375516bc50f97687d3d5`.
- OPS-128 : `380ef451155d79f9898b8d350b16aad74f6185df`.
- OPS-129 : `c33f3080381173ff0d9c5b18fbba507cc4de6d99`.
