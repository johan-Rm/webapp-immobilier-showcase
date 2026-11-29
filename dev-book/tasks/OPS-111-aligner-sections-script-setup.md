# OPS-111 — Aligner les sections script setup sur la règle confirmée

- Demande : DEM-010
- Type : consolidation
- Session de création : 01a21cff-20e5-7403-aba2-ff58f164e5e7
- Couche : devops
- Branche : `demands/DEM-010-sections-script-setup-dashboard`
- Worktree : `worktree/DEM-010-sections-script-setup-dashboard`
- État : validée globalement ; livraison en attente
- Base : `53ef9d662fa0bce1a9b7a604721b3956036678a0`
- Dépendances : aucune dépendance de réalisation.
- Périmètre autorisé : `webapp/base/README.md`, `webapp/dashboard/README.md`, `docs/2.architecture/6.script-setup-standard.md`, `codebase-integrity/conventions.json`, `codebase-integrity/domaines/qualite-code/regles.yaml`, `codebase-integrity/domaines/qualite-code/scripts/verify-script-setup-standard.ts`, `codebase-integrity/domaines/qualite-code/tests/verify-script-setup-standard.test.ts`, `codebase-integrity/commun/check_presentation.py`, `codebase-integrity/commun/run_check_output.py`, demande et carte. Les Vue couverts ne sont corrigés que si strictement nécessaire ; actualiser `TEST.md` si les tests CI/CD changent.

## Résultat et critères

- Appliquer la décision de la [demande](../demand/DEM-010-sections-vue-dashboard.md#arbitrage-humain-du-2026-11-28) : sections inutiles facultatives, au moins un marqueur pour un script non vide, marqueurs présents en ordre croissant. Préciser et tester le traitement des scripts vides et sans script ; ne pas prétendre prouver le classement sémantique.
- Exclusions : autres conventions, fonctionnalités, composables, app.vue et error.vue ; aucune modification des autres demandes.
- Couvrir les composants, pages et layouts des frontends reconnus, y compris les cibles inactives ; exclure app.vue, error.vue et composables. Préserver les autres contrôles.
- Retirer les 18 entrées et le mécanisme temporaire DEM-007 seulement après preuve que les fichiers concernés satisfont la nouvelle règle ; aucun changement fonctionnel.
- Tests ciblés : sections facultatives et fichier vide conformes, script non vide sans marqueur et ordre incorrect bloquants, couverture des cibles inactives, absence de régression des autres règles ; expliciter les limites de l’analyse.
- Aligner la source de convention, le guide, le registre et la déclaration structurée de contribution dans la demande. Vérifier les fichiers effectivement modifiés ; préserver la structure des README.
- Exécuter les contrôles légers proportionnés. Guider l’humain pour les contrôles nécessitant Docker et les suites lourdes avec répertoire, SHA, prérequis et résultats attendus. Tracer sorties, limites et verdict sans assimiler réussite technique à validation humaine.

## Preuves initiales

Le contrôle `make conventions-tests-script-setup`, exécuté par l’humain sur la base ci-dessus, réussit avec six exceptions temporaires utilisées ; le journal local est sous `webapp/.tmp/quality/console/conventions-tests-script-setup-gng6lq3e/output.log`. La réussite ne prouve pas la conformité brute. Aucun changement ni verdict d’implémentation.

## Implémentation préparée

Le vérificateur accepte les sections omises et exige au moins un numéro reconnu
dans tout script dont le contenu n’est pas constitué uniquement d’espaces. Il conserve
la détection d’ordre existante et sa limite de première occurrence des doublons ;
il examine un script ordinaire à défaut de script setup. Les 18 exceptions et leur
mécanisme sont retirés. Aucun fichier Vue modifié. Les messages de présentation,
la convention, le guide, le registre et TEST.md sont alignés.

Analyse lexicale indépendante sur les 142 fichiers sélectionnés : aucun numéro absent
dans un script non vide ni ordre décroissant ; elle ne remplace pas l’exécution du
vérificateur. Contrôle documentaire Python réussi ; tests Python ciblés `test_check_output.py`
(6) et `test_check_presentation.py` (14) réussis ; `git diff --check` réussi.
Le 28 novembre 2026, l’humain a reconstruit l’image puis exécuté les contrôles
sur le worktree à la base `53ef9d662fa0bce1a9b7a604721b3956036678a0`, avec les
changements non commités : `make conventions-tests-script-setup` réussit sans
exception DEM-007 ; `make internal-tests-verifiers` réussit (203 tests Python,
102 Vitest et 43 Bun). Journaux respectifs :
`webapp/.tmp/quality/console/conventions-tests-script-setup-ea6sm4_y/output.log`
et `webapp/.tmp/quality/console/internal-tests-verifiers-n60rorvn/output.log`. Ces résultats concernent
l’arbre de travail testé, pas le seul SHA de base.

## Verdict humain

```verdict-json
{
  "decision": "validé",
  "portee": "DEM-010 complète, carte OPS-111 et ses commits 51867b2b5278c0b33e7bea8414ce05f2de283461 et bc072395a548bb36dd15ed8fc1633c8361df4a3d, vérifiés le 28 novembre 2026.",
  "contenu": {
    "type": "git",
    "valeur": "bc072395a548bb36dd15ed8fc1633c8361df4a3d"
  }
}
```

Verdict global formulé dans le chat : « validé ». Le contrôle lexical ne prouve
pas la pertinence des libellés ni le classement du code.

Le 28 novembre 2026, l’humain répond « validé » au changement présenté pour OPS-111.
Empreinte SHA-256 du diff des fichiers suivis présenté :
`3ec14a520793d075a484ebb614c24902414be327ca62c5523fc1320122f8a1bc`.
Empreintes des documents présentés : demande
`8c307e7c3d6c2cdbccdc25e315169449f522cdced98e99e90ff2418a9a940120`,
carte `65e76ed66b33d7cf263f614ad2caac9e48619af08f244a4d088670cb946ee38e`.
La vérification finale de la demande reste distincte.

## Correctif préparé après vérification

La vérification a révélé qu’une répétition décroissante, par exemple 1, 2, 1,
était ignorée : seule la première occurrence était enregistrée. Le correctif
contrôle chaque occurrence dans son ordre, sans interdire les répétitions en
ordre ; des tests couvrent les deux cas. Le message périmé du lanceur est aligné.
Le registre et TEST.md décrivent cette couverture.

Inventaire lexical indépendant sur les 142 fichiers Git sélectionnés : aucun écart
de présence ou d’ordre ; ce constat ne remplace pas l’exécution du contrôle réel.
Le 28 novembre 2026, l’humain a reconstruit l’image puis exécuté sur la base
`51867b2b5278c0b33e7bea8414ce05f2de283461`, avec le correctif non commité :
`make conventions-tests-script-setup` réussi sans exception et
`make internal-tests-verifiers` réussi (203 Python, 102 Vitest, 37 Bun). Journaux :
`webapp/.tmp/quality/console/conventions-tests-script-setup-ipfhmnqe/output.log`
et `webapp/.tmp/quality/console/internal-tests-verifiers-9_86jcr5/output.log`.
Le 28 novembre 2026, l’humain répond « validé » au correctif présenté.
Empreinte SHA-256 du diff présenté :
`0909807e259297d22c8f1c8dec2f7018504da4b7edb0d1c5741c8528bd7dd63e`.
La vérification finale de la demande reste distincte.

## Vérification globale au commit examiné

Le 28 novembre 2026, l’humain a exécuté `make checks-rebuild`,
`make conventions-tests-script-setup` et `make internal-tests-verifiers` sur
`bc072395a548bb36dd15ed8fc1633c8361df4a3d` : code 0 pour les trois commandes ;
203 tests Python, 102 Vitest et 37 Bun réussis. Rapports :
`webapp/.tmp/quality/console/conventions-tests-script-setup-xcl2xwl0/output.log` et
`webapp/.tmp/quality/console/internal-tests-verifiers-5syzxuk2/output.log`.

## Correction de mise en forme après ouverture de la PR

Les trois jobs quality de la PR #27 ont signalé le même écart Prettier dans
le lanceur. Après cette correction, le lint local a révélé six écarts de forme
dans les tests du vérificateur ; ils ont été corrigés sans changer les assertions.
L’humain a reconstruit l’image puis exécuté `make third-party-tests-lint
GD_TARGET=showcase-immobilier` avec succès dans ce worktree. Rapport :
`webapp/.tmp/quality/console/third-party-tests-lint-5gjb3yzf/output.log`.

Le 29 novembre 2026, l’humain a répondu « validé » sur le correctif de mise en
forme présenté, d’empreinte SHA-256
`7e423bdbad4b09871925ea1ee880b6b8d339b92521ad6e97c8009739227c92df`.
Les contrôles CI de la PR restent à vérifier sur le nouveau commit publié.
