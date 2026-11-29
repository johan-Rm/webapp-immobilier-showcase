# OPS-112 — Rendre indicatif le seuil de retours des composables

- Demande : DEM-030
- Type : consolidation
- Session de création : 01a22261-ff6c-7923-bbca-50d0dac5f777
- Couche : devops
- Branche : `demands/DEM-030-seuil-composables`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-030-seuil-composables`
- État : prête
- Chemins autorisés : `webapp/base/composables/README.md`, `codebase-integrity/README.md`, `codebase-integrity/conventions.json`, `codebase-integrity/domaines/qualite-code/regles.yaml`, `codebase-integrity/domaines/qualite-code/scripts/verify-solid.ts`, `codebase-integrity/domaines/qualite-code/tests/verify-solid.vitest.ts`, `docs/controles/controle-conventions-frontend.md`, `TEST.md` si les tests CI/CD changent, la demande et cette carte.
- Chemins complémentaires autorisés par l’humain : `AGENTS.md`, `Makefile`, `infra/make/Makefile.dev`, `codebase-integrity/commun/check_presentation.py`, `codebase-integrity/domaines/fiabilite-verifications/tests/test_check_presentation.py`, `docs/controles/executer-controles.md`.
- Dépendances : aucune ; base `538931a1cdb8c72b5184e42b49064c9691adfce0`.

## Résultat et critères

- Ajouter la convention d'exposition des commandes publiques de test par Make, à la demande de l'humain. Regrouper les trois commandes Python de TEST.md sous une cible Make et clarifier la consigne sur sa mise à jour ; un contrôle général des autres commandes reste à définir.

- Conserver le comptage et signaler au-delà de huit propriétés par un warning non bloquant ; aucune suppression ou séparation n'est imposée par le seul nombre. Évaluer la cohésion, la lisibilité et les usages lors de la revue humaine.
- Supprimer les quatre exceptions de cette règle et leur mécanisme spécifique ; les quatre cas sont traités comme les autres dépassements. Préserver les autres contrôles et les erreurs de lecture ou d'analyse bloquantes. Signaler les comptages incomplets.
- Conserver la présentation existante : synthèse terminal bornée et priorité aux erreurs, rapport JSON complet avec sévérité warning.
- Adapter la convention, les paramètres, le registre et la documentation sans réécrire les traces historiques. Réexaminer séparément DEM-012 ; les défauts fonctionnels de `useDashboardSave` sont exclus.
- Vérifier par des tests déterministes huit et neuf propriétés, comptage incomplet, erreurs techniques, code de sortie et contenu du rapport, y compris les anciens cas exemptés. Exécuter les contrôles proportionnés permis ; guider manuellement les suites lourdes. Mettre à jour `TEST.md` si les tests CI/CD changent.
- Déclarer les chemins réellement modifiés, leurs conventions et contrôles dans la demande. Présenter changement et preuves avant tout commit : une validation humaine explicite est requise pour cette consolidation.

## Réalisation et preuves

Implémentation préparée sans commit : le seuil reste à huit et les dépassements sont des avertissements ; les quatre exceptions et leur traitement sont retirés. Le comptage incomplet reste visible et les erreurs de lecture ou syntaxe bloquantes.

Contrôle SOLID local sur le worktree, sans service : code 0, zéro erreur et 70 warnings ; le rapport `webapp/.tmp/quality/solid.json` classe les quatre anciens cas en warning avec respectivement 9, 10, 27 et 11 propriétés. Ces résultats portent sur les fichiers modifiés non commités et ne valent pas validation humaine.

Tests Vitest ciblés : 12 tests réussis avec les dépendances locales existantes, via un lien temporaire retiré après exécution. Une première tentative sans ce lien a échoué à résoudre `vitest/config` ; elle n'a exécuté aucun test. Le contrôle documentaire direct réussit (23 README et liens locaux) ; `git diff --check` réussit pour les fichiers suivis. Les suites complètes et tests avec services restent manuels.

Complément demandé par l’humain : ajout de `make internal-tests-demand-management`, qui sélectionne les trois suites Python auparavant documentées directement ; clarification de la consigne TEST.md et actualisation de sa recette. Deux tests Python ciblés (sélection par `make -n` et métadonnées) réussissent ; contrôle documentaire direct réussi. Les trois suites elles-mêmes ne sont pas exécutées par l’agent. Le contrôle ajouté vérifie cette cible, pas l'exhaustivité générale des commandes publiques.

Attention : `make -n internal-tests-demand-management` a lancé le présentateur avec Make en mode simulation et affiché un bilan « RÉUSSI » ; aucune des trois suites n'a été exécutée. Ce bilan ne prouve pas leur réussite. La commande directe `make -n _output-internal-tests-demand-management` montre les trois sélections attendues.

## Verdict humain

Le 29 novembre 2026, l’humain répond « validé » au changement présenté pour OPS-112. Le diff des fichiers suivis présenté a pour empreinte SHA-256 `f2f24f9cc10ac1e47cb2251f45edf581e6a73a22630572a48a02186274ff23c6` ; la demande et la carte présentées ont respectivement pour empreintes `e34a2635271833c05c0e2e0e17f02d0eef682847ab9f4a4b82a827f9f20a46f6` et `59cc24b58c58365c430b3307ac41bf612b084e080cd300434c1543cc2e657b29`. Ce verdict concerne la tâche ; la vérification de la demande complète reste distincte.

Le 29 novembre 2026, l’humain valide DEM-030 complète et OPS-112 sur le commit ci-dessous, avec les limites présentées : simulation `make -n` susceptible d'afficher un bilan trompeur et absence de contrôle général des commandes publiques Make.

Après l’échec du contrôle Dev-book, l’humain valide la correction documentaire de la métadonnée de couche : valeur `devops` seule. Le contrôle ciblé a réussi sur cette correction non commitée.

```verdict-json
{
  "decision": "validé",
  "portee": "DEM-030 complète et OPS-112, avec les limites indiquées",
  "contenu": {
    "type": "git",
    "valeur": "df63c23cdea719eceb2f870fc43c90f6dae1fc06"
  }
}
```

## Commits

Commit de tâche examiné : `df63c23cdea719eceb2f870fc43c90f6dae1fc06`.
