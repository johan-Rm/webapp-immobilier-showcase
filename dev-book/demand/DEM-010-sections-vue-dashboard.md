# DEM-010 — Consolider la convention des sections script setup du dashboard

- Type : consolidation
- Référence : [dev-book](../../docs/10.conventions-techniques/dev-book.md).
- Session de création : 01a1d56d-446b-7931-bf53-7687a7d10912
- Date : 2026-11-13
- État : vérification globale validée ; livraison en attente.
- Identifiant réservé : DEM-010 ; aucun conflit trouvé dans les références Git locales,
  demandes et brouillons du principal et des worktrees le 2026-11-14 ; aucun fetch.
- Cadrage initial : brouillon dans le principal, hors des missions de couche.

## Besoin et décisions

Corriger les écarts de structure des fichiers Vue du dashboard et rendre cohérents
la convention documentée et son contrôle, sans changement fonctionnel.
L’humain demande la création de cette demande de consolidation ; cela ne valide
pas implicitement une règle imposant douze sections dans chaque fichier.

La [PR #5](https://github.com/johan-Rm/webapp-immobilier-showcase/pull/5) a été
fusionnée le 12 novembre 2026 ; SHA intégré :
`3be9412613e4e75ea37748338547321d36563557`.
À ce SHA, le sélecteur frontend ne couvrait pas `dashboard/app/` : les écarts
n’étaient pas des échecs ignorés à la fusion. Le contrôle appliqué directement aux
sources a ensuite signalé des commentaires de section absents sur 18 fichiers.
Leur [inventaire existant](DEM-007-couche-dashboard.md)
reste la référence initiale, à revérifier plutôt qu’à recopier.

Le [guide](../../docs/2.architecture/6.script-setup-standard.md#recommended-block-order)
autorise l’omission des blocs inutiles ; le
[contrôle](../../codebase-integrity/domaines/qualite-code/scripts/verify-script-setup-standard.ts)
exige les douze commentaires. Exemple :
`webapp/dashboard/app/components/dashboard/ArticleActions.vue` contient seulement
la section Composables et reçoit un signalement pour les onze autres titres.
Ce constat ne démontre pas un défaut fonctionnel.

L’[exception temporaire d’OPS-021](../tasks/OPS-021-consolider-controles-frontend-dashboard.md)
appartient à DEM-007 en cours. Cette demande prépare sa résolution durable sans
modifier cette mission ni reproduire son travail. Examiner son résultat réel avant
le découpage ; ne pas présumer que son implémentation est validée ou livrée.

À l’interview, arbitrage à obtenir avant le découpage : conserver l’omission des sections inutiles
et adapter le contrôle, ou exiger tous les titres et corriger les fichiers ainsi
que la documentation. Déterminer la portée globale et les critères vérifiables de
la règle retenue ; aucune de ces options n’est adoptée ici.

## Critères et cartes

- Guide et contrôle expriment la même règle après arbitrage humain explicite.
- Les écarts réels du dashboard sont corrigés selon cette règle, sans changement fonctionnel.
- Le dashboard est effectivement couvert par les contrôles frontend, y compris
  lorsqu’une autre cible est sélectionnée ; s’appuyer sur DEM-007 si déjà réalisé.
- L’exception temporaire concernée peut être retirée après preuve de conformité,
  sans masquer de nouvelles violations ni désactiver les autres contrôles.
- Tester les cas conformes et non conformes de la règle retenue, notamment l’ordre
  incorrect et la couverture effective du dashboard ; vérifier l’absence de régression.

À l’étape 01 Interview, aucune carte créée. Les affectations Dashboard et
DevOps, dépendances par commits et chemins exacts seront établis à l’analyse,
après disponibilité des couches et examen du résultat de DEM-007. La déclaration
de contribution devra couvrir les changements réels selon les
[conventions](../../docs/10.conventions-techniques/codebase-integrity.md#contributions).

## Vérification et livraison

Traces de cadrage : métadonnées de la PR vérifiées sur GitHub et sélecteur frontend
examiné au SHA intégré ; inventaire des 18 fichiers lu, contrôle non rejoué pendant
cette interview. Aucun verdict de conformité actuelle.

À l’interview, aucun code, contrôle, convention ou carte modifié ; aucun commit,
push, PR ou passage automatique à l’analyse ou à l’implémentation.

## Analyse du 2026-11-14 — décision en attente

Base examinée : `ca571d60c39b8b5932d74cd43dcbe4131c47c578` ; session intervenante
identique à celle de création. Les constats précédents restent historiques.
Analyse des fichiers Vue inventoriés par Git dans le principal uniquement ; aucune
copie de worktree comptée. Chaque fichier sélectionné a été lu par les fonctions
réelles du contrôle, avant et après application de l’exception YAML.

| Zone | Vue sélectionnés | Sans script | Écarts bruts | Tolérés | Restants |
| --- | ---: | ---: | ---: | ---: | ---: |
| Catalogue real-estate | 16 | 0 | 0 | 0 | 0 |
| Dashboard | 20 | 0 | 6 | 6 | 0 |
| Client 2 | 5 | 1 | 0 | 0 | 0 |
| Showcase | 101 | 0 | 0 | 0 | 0 |

Les six écarts sont exclusivement des sections absentes : composants Dashboard
`AccessForm.vue`, `Articles.vue` et pages `[access].vue`, `administration.vue`,
`articles.vue`, `index.vue`. Les douze autres contenus de l’inventaire initial
ne présentent plus cet écart. Le YAML conserve néanmoins ses 18 entrées ; six
seulement correspondent encore à une tolérance utilisée. Aucun ordre incorrect
détecté dans les 142 fichiers couverts. La commande réelle
`bun codebase-integrity/domaines/qualite-code/scripts/verify-script-setup-standard.ts`
réussit avec six messages explicites d’exception.

Quatre Vue sont hors du périmètre composants/pages/layouts : les trois `app.vue`
et `sites/showcase-immobilier/app/error.vue`. Client 2 app.vue n’a pas de script ;
les trois autres produiraient un écart de sections manquantes en appel direct.
Conserver ce périmètre est proposé ; l’étendre ajouterait trois corrections et
nécessiterait une décision explicite. Les composables ne relèvent pas de la
structure littérale Vue selon le guide ; aucun élargissement proposé.

Le code, les paramètres YAML, les tests du vérificateur, son sélecteur commun,
le registre et les README de convention ont été examinés. Les tests existants
couvrent extraction, sections manquantes, ordre, absence de script, première
occurrence des doublons et bornage exact des exceptions. Ils n’ont pas été rejoués
ici. Limites : analyse lexicale, sans preuve de classement sémantique du code ;
titres inexacts, doublons et nombres hors plage ne sont pas tous rejetés. Un fichier
illisible retourne également zéro écart. Aucun renforcement de ces points acquis
implicitement ; les distinguer des exigences retenues lors du découpage.

### Options à arbitrer

**A — Douze titres obligatoires, même vides.** Conserver le comportement bloquant
actuel et le périmètre de 142 fichiers ; corriger les six fichiers Dashboard,
retirer les 18 entrées temporaires et le mécanisme propre à DEM-007, aligner le
guide et les références. Coût borné : six éditions de commentaires côté Dashboard,
documentation et simplification des contrôles côté DevOps. Aucun changement
fonctionnel. Proposition recommandée pour préserver l’exigence déjà appliquée
aux autres frontends, sans élargir la portée.

**B — Sections inutiles facultatives dans toute la base couverte.** Aligner le
contrôle sur le guide, conserver l’ordre bloquant des sections présentes et retirer
l’exception. Coût de correction Vue moindre, mais réduction globale du contrôle
de présence : sans analyse supplémentaire, un script sans aucun titre passerait.
Détecter automatiquement une section utile sans titre nécessite une règle de
classement supplémentaire, à définir et tester avant toute carte prête. Ne pas
présenter le seul contrôle de l’ordre comme une preuve d’organisation complète.

Dans les deux options : aucune exemption durable propre au Dashboard ; cas
conformes et contre-exemples testés ; maintien des autres contrôles frontend.
Prévoir tests du vérificateur, couverture des cibles inactives, `make aide-check`
et `make quality-conventions-check`. Pour une correction limitée aux commentaires,
vérifier l’identité du code exécutable avant/après plutôt qu’une nouvelle recette API.

### Responsabilités et suite

DevOps porte règle, tests, registre, guide et déclaration de contribution ;
Dashboard porte ses Vue et son README, selon `infra/config/layers.json`.
Les deux arbres sont propres au relevé, ce qui ne prouve pas leur disponibilité.
Les cartes et missions en cours devront être revérifiées avant affectation.
Ne pas imposer de dépendance par commit pour de simples documents partagés ;
déterminer l’ordre réel après choix, notamment pour éviter qu’une suppression
d’exception précède une correction encore nécessaire.

Étape 05 prévue dans le principal libre et propre : branche `demands/DEM-010`
depuis develop vérifié, demande définitive
`dev-book/demand/DEM-010-sections-vue-dashboard.md`, réunion des seuls commits
validés. Aucune branche créée. Aucune carte préparée avant confirmation explicite
de l’option, de la portée et des contrôles ; aucune règle adoptée par cette analyse.

## Reprise du 2026-11-27 — vérifications préalables

Session intervenante : 01a21cff-20e5-7403-aba2-ff58f164e5e7. Base locale
`develop` : `53ef9d662fa0bce1a9b7a604721b3956036678a0`. Le guide autorise
toujours l’omission des blocs inutiles ; le vérificateur exige les douze numéros
et maintient l’exception DEM-007. Son sélecteur couvre composants, pages et layouts
des frontends reconnus, indépendamment de GD_TARGET. Il analyse aussi un script
ordinaire à défaut de script setup et ne vérifie ni le libellé ni le contenu des
sections. Les 18 entrées de l’exception restent déclarées.

La commande directe du vérificateur n’a pas pu démarrer : `bun` est absent du PATH.
Les nombres et écarts de l’analyse de 2026-11-14 ne sont donc pas actualisés ;
la couverture et les résultats effectifs restent à vérifier avant découpage.
Aucune décision nouvelle ni carte créée.

## Arbitrage humain du 2026-11-28

Choix interactif explicite : « B : sections utiles (Recommended) ». Les sections
inutiles sont facultatives ; chaque script non vide comporte au moins un marqueur,
et les marqueurs présents sont contrôlés dans l’ordre. Le classement pertinent du
code reste soumis à la revue humaine. Le périmètre présenté couvre composants,
pages et layouts reconnus ; il exclut app.vue, error.vue et les composables.
L’exception temporaire DEM-007 doit être retirée après vérification de conformité.
Session intervenante : 01a21cff-20e5-7403-aba2-ff58f164e5e7.

Sur `53ef9d662fa0bce1a9b7a604721b3956036678a0`, inventaire Git selon les
préfixes du sélecteur : 142 fichiers Vue (16 catalogue, 20 dashboard, 106 sites).
Ce décompte ne vérifie pas les scripts ni leur conformité. Bun est absent du PATH
et l’accès au daemon Docker est refusé ; le vérificateur effectif et l’usage des
exceptions ne sont pas actualisés. Les résultats de 2026-11-14 restent historiques.

## Contrôle communiqué le 2026-11-28

Depuis le worktree DEM-010 au SHA `53ef9d662fa0bce1a9b7a604721b3956036678a0`,
l’humain a exécuté `make conventions-tests-script-setup` : réussite, code 0.
Le journal détaillé indique six exceptions DEM-007 utilisées : AccessForm.vue,
Articles.vue, [access].vue, administration.vue, articles.vue et index.vue.
La réussite inclut ces exceptions ; elle ne prouve pas leur conformité brute.

## Découpage du 2026-11-28

- État courant : analyse et découpage préparés ; implémentation en attente.
- Branche : `demands/DEM-010-sections-script-setup-dashboard` ; worktree : `worktree/DEM-010-sections-script-setup-dashboard`.
- Base : `53ef9d662fa0bce1a9b7a604721b3956036678a0`. Les mentions précédentes d’attente d’arbitrage, de couches et de reconstitution sont historiques.

| Carte | Couche | Résultat | Dépendance de réalisation |
| --- | --- | --- | --- |
| [OPS-111](../tasks/OPS-111-aligner-sections-script-setup.md) | devops | Règle, contrôle, exceptions et preuves alignés sur l’arbitrage | Aucune |

Une seule carte regroupe les changements du contrôle et le retrait de l’exception :
leur cohérence doit être vérifiée ensemble. Les éventuelles corrections de fichiers
Vue strictement nécessaires sont incluses ; le classement sémantique reste humain.
Les résultats et verdicts sont à renseigner lors des étapes ultérieures.

## Déclaration de contribution prévisionnelle

La déclaration est préparée pour les changements identifiés ; la carte la réconcilie
avec les chemins effectivement modifiés avant présentation humaine. Les éventuelles
corrections de Vue et l’actualisation de TEST.md seront ajoutées seulement si nécessaires.

```contribution-json
{
  "version": 1,
  "corrections": [
    {
      "chemins": [
        "webapp/base/README.md",
        "codebase-integrity/conventions.json",
        "codebase-integrity/domaines/qualite-code/regles.yaml",
        "codebase-integrity/domaines/qualite-code/scripts/verify-script-setup-standard.ts",
        "codebase-integrity/domaines/qualite-code/tests/verify-script-setup-standard.test.ts",
        "codebase-integrity/commun/check_presentation.py",
        "codebase-integrity/commun/run_check_output.py",
        "webapp/scripts/quality/run.ts"
      ],
      "convention": "webapp/base/README.md#organisation-du-script-setup",
      "controles": [
        "codebase-integrity/domaines/qualite-code/scripts/verify-script-setup-standard.ts",
        "codebase-integrity/domaines/qualite-code/tests/verify-script-setup-standard.test.ts"
      ]
    }
  ],
  "accompagnements": [
    {
      "chemins": [
        "docs/2.architecture/6.script-setup-standard.md",
        "webapp/dashboard/README.md",
        "TEST.md"
      ],
      "motif": "Aligner les explications et la recette de tests sur la règle et le retrait de l’exception temporaire."
    }
  ],
  "sans_correction": ""
}
```

## Verdict global du 28 novembre 2026

L’humain valide DEM-010 complète, incluant [OPS-111](../tasks/OPS-111-aligner-sections-script-setup.md),
sur le contenu du commit `bc072395a548bb36dd15ed8fc1633c8361df4a3d` et ses deux
commits de tâche et correctif `51867b2b5278c0b33e7bea8414ce05f2de283461` et
`bc072395a548bb36dd15ed8fc1633c8361df4a3d`. Les tests et leurs limites sont tracés
dans la carte. La livraison reste une étape distincte.
